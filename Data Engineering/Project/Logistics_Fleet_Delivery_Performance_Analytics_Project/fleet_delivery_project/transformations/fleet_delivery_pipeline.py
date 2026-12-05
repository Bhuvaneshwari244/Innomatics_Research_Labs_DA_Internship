"""Fleet & Delivery Performance Analytics — Lakeflow Spark Declarative Pipeline.

Medallion architecture:
  Bronze  — raw ingestion of the four landing CSVs (all source columns kept as
            strings, plus ingestion_timestamp and source_file_name metadata)
  Silver  — trimming, standardization, safe type conversion, validation rules
            with reason codes, duplicate detection, and a valid/rejected split
  Gold    — delivery, route, driver and vehicle performance analytics

Source: /Volumes/logistics/logistics_schema/landing/  (drivers.csv, vehicles.csv,
routes.csv, deliveries.csv). Target: logistics.default
"""

from pyspark import pipelines as dp
from pyspark.sql import functions as F
from pyspark.sql.window import Window

SOURCE_PATH = "/Volumes/logistics/logistics_schema/landing/"


# ---------------------------------------------------------------------------
# Bronze helpers
# ---------------------------------------------------------------------------

def read_csv(file_name):
    """Read one CSV from the landing volume with Auto Loader, all columns as strings."""
    return (
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .option("header", "true")
        .option("cloudFiles.inferColumnTypes", "false")
        .option("pathGlobFilter", file_name)
        .load(SOURCE_PATH)
    )


def add_bronze_metadata(df):
    """Add ingestion_timestamp and source_file_name to a raw DataFrame."""
    return (
        df.withColumn("ingestion_timestamp", F.current_timestamp())
        .withColumn("source_file_name", F.col("_metadata.file_path"))
    )


# ---------------------------------------------------------------------------
# Bronze layer — raw ingestion (streaming tables)
# ---------------------------------------------------------------------------


@dp.table(name="bronze_drivers", comment="Raw driver records from drivers.csv")
def bronze_drivers():
    return add_bronze_metadata(read_csv("drivers.csv"))


@dp.table(name="bronze_vehicles", comment="Raw vehicle records from vehicles.csv")
def bronze_vehicles():
    return add_bronze_metadata(read_csv("vehicles.csv"))


@dp.table(name="bronze_routes", comment="Raw route records from routes.csv")
def bronze_routes():
    return add_bronze_metadata(read_csv("routes.csv"))


@dp.table(name="bronze_deliveries", comment="Raw delivery records from deliveries.csv")
def bronze_deliveries():
    return add_bronze_metadata(read_csv("deliveries.csv"))


# ---------------------------------------------------------------------------
# Silver helpers
# ---------------------------------------------------------------------------


def clean_text(df, columns):
    """Trim leading and trailing spaces from the listed columns."""
    for column_name in columns:
        df = df.withColumn(column_name, F.trim(F.col(column_name)))
    return df


def to_date_safe(df, column_name, date_format):
    """Convert a text column to a date; values that cannot be converted become null."""
    return df.withColumn(
        column_name,
        F.expr(f"try_to_timestamp({column_name}, '{date_format}')").cast("date"),
    )


def to_timestamp_safe(df, column_name, timestamp_format):
    """Convert a text column to a timestamp; invalid values become null."""
    return df.withColumn(
        column_name,
        F.expr(f"try_to_timestamp({column_name}, '{timestamp_format}')"),
    )


def to_number_safe(df, column_name, data_type):
    """Convert a text column to a number type; invalid values become null."""
    return df.withColumn(
        column_name, F.expr(f"try_cast({column_name} AS {data_type})")
    )


def add_validation(df, rules):
    """Check each record against the rules and add validation_reason and record_status.

    A record that fails several rules lists all reason codes separated by '; '.
    """
    rejection_reasons = [
        F.when(~F.coalesce(condition, F.lit(False)), F.lit(reason))
        for condition, reason in rules
    ]
    return (
        df.withColumn("validation_reason", F.concat_ws("; ", *rejection_reasons))
        .withColumn(
            "record_status",
            F.when(F.col("validation_reason") == "", F.lit("VALID")).otherwise(
                F.lit("REJECTED")
            ),
        )
    )


def add_duplicate_rule(df, key_column):
    """Add duplicate_count: the number of records sharing the same business key."""
    duplicate_window = Window.partitionBy(key_column)
    return df.withColumn("duplicate_count", F.count("*").over(duplicate_window))


def add_rejection_metadata(df):
    """Add rejected_timestamp to rejected records."""
    return df.withColumn("rejected_timestamp", F.current_timestamp())


def valid_records(dataset):
    """Keep VALID records only and drop the helper columns."""
    return (
        spark.read.table(dataset)
        .filter(F.col("record_status") == "VALID")
        .drop("record_status", "validation_reason", "duplicate_count")
    )


def rejected_records(dataset):
    """Keep REJECTED records with their validation reasons and rejected_timestamp."""
    return add_rejection_metadata(
        spark.read.table(dataset).filter(F.col("record_status") == "REJECTED")
    )


# ---------------------------------------------------------------------------
# Silver layer — drivers
# ---------------------------------------------------------------------------


@dp.materialized_view(
    name="silver_drivers_validated",
    comment="All driver records with record_status and validation_reason",
)
def silver_drivers_validated():
    df = spark.read.table("bronze_drivers")
    df = clean_text(
        df,
        ["driver_id", "driver_name", "hub_id", "hub_name", "driver_status"],
    )
    df = (
        df.withColumn("driver_name", F.initcap("driver_name"))
        .withColumn("hub_name", F.initcap("hub_name"))
        .withColumn("driver_status", F.upper("driver_status"))
    )
    df = to_date_safe(df, "hire_date", "yyyy-MM-dd")
    df = to_number_safe(df, "experience_years", "int")
    df = add_duplicate_rule(df, "driver_id")

    rules = [
        (
            F.col("driver_id").isNotNull() & (F.col("driver_id") != ""),
            "MISSING_DRIVER_ID",
        ),
        (
            F.col("driver_name").isNotNull() & (F.col("driver_name") != ""),
            "MISSING_DRIVER_NAME",
        ),
        (
            F.col("hub_id").isNotNull() & (F.col("hub_id") != ""),
            "MISSING_HUB_ID",
        ),
        (
            F.col("experience_years").between(0, 50),
            "INVALID_EXPERIENCE",
        ),
        (
            F.col("hire_date").isNotNull()
            & (F.col("hire_date") <= F.current_date()),
            "INVALID_HIRE_DATE",
        ),
        (
            F.col("driver_status").isin("ACTIVE", "ON_LEAVE", "INACTIVE"),
            "INVALID_DRIVER_STATUS",
        ),
        (
            F.col("duplicate_count") == 1,
            "DUPLICATE_DRIVER_ID",
        ),
    ]
    return add_validation(df, rules)


@dp.materialized_view(name="silver_drivers", comment="Valid driver records")
def silver_drivers():
    return valid_records("silver_drivers_validated")


@dp.materialized_view(
    name="silver_drivers_rejected",
    comment="Rejected driver records with reason codes and rejected_timestamp",
)
def silver_drivers_rejected():
    return rejected_records("silver_drivers_validated")


# ---------------------------------------------------------------------------
# Silver layer — vehicles
# ---------------------------------------------------------------------------


@dp.materialized_view(
    name="silver_vehicles_validated",
    comment="All vehicle records with record_status and validation_reason",
)
def silver_vehicles_validated():
    df = spark.read.table("bronze_vehicles")
    df = clean_text(
        df,
        [
            "vehicle_id",
            "registration_number",
            "vehicle_type",
            "hub_id",
            "hub_name",
            "vehicle_status",
        ],
    )
    df = (
        df.withColumn("registration_number", F.upper("registration_number"))
        .withColumn("vehicle_type", F.upper("vehicle_type"))
        .withColumn("hub_name", F.initcap("hub_name"))
        .withColumn("vehicle_status", F.upper("vehicle_status"))
    )
    df = to_date_safe(df, "purchase_date", "yyyy-MM-dd")
    df = to_number_safe(df, "capacity_kg", "double")
    df = add_duplicate_rule(df, "vehicle_id")

    rules = [
        (
            F.col("vehicle_id").isNotNull() & (F.col("vehicle_id") != ""),
            "MISSING_VEHICLE_ID",
        ),
        (
            F.col("registration_number").isNotNull()
            & (F.col("registration_number") != ""),
            "MISSING_REGISTRATION",
        ),
        (
            F.col("hub_id").isNotNull() & (F.col("hub_id") != ""),
            "MISSING_HUB_ID",
        ),
        (
            F.col("vehicle_type").isin("BIKE", "VAN", "TRUCK"),
            "INVALID_VEHICLE_TYPE",
        ),
        (
            F.col("capacity_kg").isNotNull() & (F.col("capacity_kg") > 0),
            "INVALID_CAPACITY",
        ),
        (
            F.col("purchase_date").isNotNull()
            & (F.col("purchase_date") <= F.current_date()),
            "INVALID_PURCHASE_DATE",
        ),
        (
            F.col("vehicle_status").isin("ACTIVE", "MAINTENANCE", "RETIRED"),
            "INVALID_VEHICLE_STATUS",
        ),
        (
            F.col("duplicate_count") == 1,
            "DUPLICATE_VEHICLE_ID",
        ),
    ]
    return add_validation(df, rules)


@dp.materialized_view(name="silver_vehicles", comment="Valid vehicle records")
def silver_vehicles():
    return valid_records("silver_vehicles_validated")


@dp.materialized_view(
    name="silver_vehicles_rejected",
    comment="Rejected vehicle records with reason codes and rejected_timestamp",
)
def silver_vehicles_rejected():
    return rejected_records("silver_vehicles_validated")


# ---------------------------------------------------------------------------
# Silver layer — routes
# ---------------------------------------------------------------------------


@dp.materialized_view(
    name="silver_routes_validated",
    comment="All route records with record_status and validation_reason",
)
def silver_routes_validated():
    df = spark.read.table("bronze_routes")
    df = clean_text(
        df,
        [
            "route_id",
            "origin_hub_id",
            "origin_hub_name",
            "destination_city",
            "route_type",
        ],
    )
    df = (
        df.withColumn("origin_hub_name", F.initcap("origin_hub_name"))
        .withColumn("destination_city", F.initcap("destination_city"))
        .withColumn("route_type", F.upper("route_type"))
    )
    for column_name in ["distance_km", "standard_hours"]:
        df = to_number_safe(df, column_name, "double")
    df = add_duplicate_rule(df, "route_id")

    rules = [
        (
            F.col("route_id").isNotNull() & (F.col("route_id") != ""),
            "MISSING_ROUTE_ID",
        ),
        (
            F.col("origin_hub_id").isNotNull() & (F.col("origin_hub_id") != ""),
            "MISSING_HUB_ID",
        ),
        (
            F.col("destination_city").isNotNull()
            & (F.col("destination_city") != ""),
            "MISSING_DESTINATION",
        ),
        (
            F.col("distance_km").isNotNull() & (F.col("distance_km") > 0),
            "INVALID_DISTANCE",
        ),
        (
            F.col("route_type").isin("CITY", "INTERCITY"),
            "INVALID_ROUTE_TYPE",
        ),
        (
            F.col("standard_hours").isNotNull() & (F.col("standard_hours") > 0),
            "INVALID_STANDARD_HOURS",
        ),
        (
            F.col("duplicate_count") == 1,
            "DUPLICATE_ROUTE_ID",
        ),
    ]
    return add_validation(df, rules)


@dp.materialized_view(name="silver_routes", comment="Valid route records")
def silver_routes():
    return valid_records("silver_routes_validated")


@dp.materialized_view(
    name="silver_routes_rejected",
    comment="Rejected route records with reason codes and rejected_timestamp",
)
def silver_routes_rejected():
    return rejected_records("silver_routes_validated")


# ---------------------------------------------------------------------------
# Silver layer — deliveries
# ---------------------------------------------------------------------------


@dp.materialized_view(
    name="silver_deliveries_validated",
    comment="All delivery records with record_status and validation_reason",
)
def silver_deliveries_validated():
    df = spark.read.table("bronze_deliveries")
    df = clean_text(
        df,
        [
            "delivery_id",
            "route_id",
            "driver_id",
            "vehicle_id",
            "delivery_status",
            "delay_reason",
        ],
    )
    df = (
        df.withColumn("delivery_status", F.upper("delivery_status"))
        .withColumn("delay_reason", F.upper("delay_reason"))
    )
    for column_name in [
        "dispatch_time",
        "promised_delivery_time",
        "actual_delivery_time",
    ]:
        df = to_timestamp_safe(df, column_name, "yyyy-MM-dd HH:mm:ss")
    df = to_number_safe(df, "package_weight_kg", "double")
    df = add_duplicate_rule(df, "delivery_id")

    rules = [
        (
            F.col("delivery_id").isNotNull() & (F.col("delivery_id") != ""),
            "MISSING_DELIVERY_ID",
        ),
        (
            F.col("route_id").isNotNull() & (F.col("route_id") != ""),
            "MISSING_ROUTE_ID",
        ),
        (
            F.col("driver_id").isNotNull() & (F.col("driver_id") != ""),
            "MISSING_DRIVER_ID",
        ),
        (
            F.col("vehicle_id").isNotNull() & (F.col("vehicle_id") != ""),
            "MISSING_VEHICLE_ID",
        ),
        (
            F.col("dispatch_time").isNotNull(),
            "INVALID_DISPATCH_TIME",
        ),
        (
            F.col("promised_delivery_time").isNotNull()
            & (F.col("promised_delivery_time") > F.col("dispatch_time")),
            "INVALID_PROMISED_TIME",
        ),
        (
            F.col("package_weight_kg").isNotNull()
            & (F.col("package_weight_kg") > 0),
            "INVALID_PACKAGE_WEIGHT",
        ),
        (
            F.col("delivery_status").isin("DELIVERED", "FAILED", "IN_TRANSIT"),
            "INVALID_DELIVERY_STATUS",
        ),
        (
            (
                (F.col("delivery_status") == "DELIVERED")
                & F.col("actual_delivery_time").isNotNull()
                & (
                    F.col("actual_delivery_time") > F.col("dispatch_time")
                )
            )
            | (
                F.col("delivery_status").isin("FAILED", "IN_TRANSIT")
                & F.col("actual_delivery_time").isNull()
            ),
            "DELIVERY_STATUS_MISMATCH",
        ),
        (
            F.col("delay_reason").isNull()
            | F.col("delay_reason").isin(
                "TRAFFIC",
                "WEATHER",
                "VEHICLE_BREAKDOWN",
                "CUSTOMER_UNAVAILABLE",
                "ADDRESS_ISSUE",
            ),
            "INVALID_DELAY_REASON",
        ),
        (
            F.col("duplicate_count") == 1,
            "DUPLICATE_DELIVERY_ID",
        ),
    ]
    return add_validation(df, rules)


@dp.materialized_view(name="silver_deliveries", comment="Valid delivery records")
def silver_deliveries():
    return valid_records("silver_deliveries_validated")


@dp.materialized_view(
    name="silver_deliveries_rejected",
    comment="Rejected delivery records with reason codes and rejected_timestamp",
)
def silver_deliveries_rejected():
    return rejected_records("silver_deliveries_validated")


# ---------------------------------------------------------------------------
# Gold helpers
# ---------------------------------------------------------------------------


def add_delivery_metrics(df):
    """Add is_on_time, is_late and delay_minutes to valid deliveries."""
    return (
        df.withColumn(
            "is_on_time",
            (F.col("delivery_status") == "DELIVERED")
            & (F.col("actual_delivery_time") <= F.col("promised_delivery_time")),
        )
        .withColumn(
            "is_late",
            (F.col("delivery_status") == "DELIVERED")
            & (F.col("actual_delivery_time") > F.col("promised_delivery_time")),
        )
        .withColumn(
            "delay_minutes",
            F.when(
                F.col("is_late"),
                (
                    F.unix_timestamp("actual_delivery_time")
                    - F.unix_timestamp("promised_delivery_time")
                )
                / 60,
            ),
        )
    )


def sum_when(condition):
    """Count the records matching the condition."""
    return F.sum(F.when(condition, 1).otherwise(0))


def safe_percentage(numerator, denominator):
    """Percentage, 0 when the denominator is 0."""
    return F.when(
        F.col(denominator) > 0,
        F.round(100 * F.col(numerator) / F.col(denominator), 2),
    ).otherwise(F.lit(0.0))


def safe_average(numerator, denominator):
    """Average, 0 when the denominator is 0."""
    return F.when(
        F.col(denominator) > 0,
        F.round(F.col(numerator) / F.col(denominator), 2),
    ).otherwise(F.lit(0.0))


# ---------------------------------------------------------------------------
# Gold layer — delivery performance by day, hub and route type
# ---------------------------------------------------------------------------


@dp.materialized_view(
    name="gold_delivery_performance",
    comment="On-time and late deliveries and delay reasons by day, hub and route type",
)
def gold_delivery_performance():
    deliveries = spark.read.table("silver_deliveries")
    routes = spark.read.table("silver_routes")

    df = deliveries.join(
        routes.select(
            "route_id", "origin_hub_id", "origin_hub_name", "route_type"
        ),
        on="route_id",
        how="left",
    )
    df = add_delivery_metrics(df)
    df = (
        df.withColumn("dispatch_date", F.to_date("dispatch_time"))
        .withColumn("origin_hub_id", F.coalesce("origin_hub_id", F.lit("UNKNOWN")))
        .withColumn(
            "origin_hub_name", F.coalesce("origin_hub_name", F.lit("Unknown"))
        )
        .withColumn("route_type", F.coalesce("route_type", F.lit("UNKNOWN")))
    )

    result = (
        df.groupBy(
            "dispatch_date", "origin_hub_id", "origin_hub_name", "route_type"
        )
        .agg(
            F.count("delivery_id").alias("total_deliveries"),
            sum_when(F.col("delivery_status") == "DELIVERED").alias(
                "delivered_deliveries"
            ),
            sum_when(F.col("is_on_time")).alias("on_time_deliveries"),
            sum_when(F.col("is_late")).alias("late_deliveries"),
            sum_when(F.col("delivery_status") == "FAILED").alias(
                "failed_deliveries"
            ),
            sum_when(F.col("delivery_status") == "IN_TRANSIT").alias(
                "in_transit_deliveries"
            ),
            F.round(F.sum("delay_minutes"), 2).alias("total_delay_minutes"),
            sum_when(
                F.col("is_late") & (F.col("delay_reason") == "TRAFFIC")
            ).alias("delayed_by_traffic"),
            sum_when(
                F.col("is_late") & (F.col("delay_reason") == "WEATHER")
            ).alias("delayed_by_weather"),
            sum_when(
                F.col("is_late") & (F.col("delay_reason") == "VEHICLE_BREAKDOWN")
            ).alias("delayed_by_breakdown"),
            sum_when(
                F.col("is_late") & (F.col("delay_reason") == "CUSTOMER_UNAVAILABLE")
            ).alias("delayed_by_customer"),
            sum_when(
                F.col("is_late") & (F.col("delay_reason") == "ADDRESS_ISSUE")
            ).alias("delayed_by_address"),
        )
    )

    return result.withColumn(
        "on_time_rate_percentage",
        safe_percentage("on_time_deliveries", "delivered_deliveries"),
    ).withColumn(
        "avg_delay_minutes",
        safe_average("total_delay_minutes", "late_deliveries"),
    )


# ---------------------------------------------------------------------------
# Gold layer — route performance
# ---------------------------------------------------------------------------


@dp.materialized_view(
    name="gold_route_performance",
    comment="Delays, failures and transit time for each route",
)
def gold_route_performance():
    deliveries = spark.read.table("silver_deliveries")
    routes = spark.read.table("silver_routes")

    df = deliveries.join(
        routes.select(
            "route_id",
            "origin_hub_id",
            "origin_hub_name",
            "destination_city",
            "route_type",
            "distance_km",
        ),
        on="route_id",
        how="left",
    )
    df = add_delivery_metrics(df)
    df = df.withColumn(
        "transit_minutes",
        F.when(
            F.col("delivery_status") == "DELIVERED",
            (
                F.unix_timestamp("actual_delivery_time")
                - F.unix_timestamp("dispatch_time")
            )
            / 60,
        ),
    )
    df = (
        df.withColumn("origin_hub_id", F.coalesce("origin_hub_id", F.lit("UNKNOWN")))
        .withColumn(
            "origin_hub_name", F.coalesce("origin_hub_name", F.lit("Unknown"))
        )
        .withColumn(
            "destination_city", F.coalesce("destination_city", F.lit("Unknown"))
        )
        .withColumn("route_type", F.coalesce("route_type", F.lit("UNKNOWN")))
        .withColumn("distance_km", F.coalesce("distance_km", F.lit(0.0)))
    )

    result = (
        df.groupBy(
            "route_id",
            "origin_hub_id",
            "origin_hub_name",
            "destination_city",
            "route_type",
            "distance_km",
        )
        .agg(
            F.count("delivery_id").alias("total_deliveries"),
            sum_when(F.col("delivery_status") == "DELIVERED").alias(
                "delivered_deliveries"
            ),
            sum_when(F.col("is_on_time")).alias("on_time_deliveries"),
            sum_when(F.col("is_late")).alias("late_deliveries"),
            sum_when(F.col("delivery_status") == "FAILED").alias(
                "failed_deliveries"
            ),
            F.round(F.sum("delay_minutes"), 2).alias("total_delay_minutes"),
            F.round(F.sum("transit_minutes"), 2).alias("total_transit_minutes"),
        )
    )

    return (
        result.withColumn(
            "on_time_rate_percentage",
            safe_percentage("on_time_deliveries", "delivered_deliveries"),
        )
        .withColumn(
            "avg_delay_minutes",
            safe_average("total_delay_minutes", "late_deliveries"),
        )
        .withColumn(
            "failure_rate_percentage",
            F.when(
                (F.col("delivered_deliveries") + F.col("failed_deliveries")) > 0,
                F.round(
                    100
                    * F.col("failed_deliveries")
                    / (F.col("delivered_deliveries") + F.col("failed_deliveries")),
                    2,
                ),
            ).otherwise(F.lit(0.0)),
        )
    )


# ---------------------------------------------------------------------------
# Gold layer — driver performance
# ---------------------------------------------------------------------------


@dp.materialized_view(
    name="gold_driver_performance",
    comment="Deliveries, delays and distance for each driver",
)
def gold_driver_performance():
    deliveries = spark.read.table("silver_deliveries")
    drivers = spark.read.table("silver_drivers")
    routes = spark.read.table("silver_routes")

    df = (
        deliveries.join(
            drivers.select(
                "driver_id", "driver_name", "hub_id", "hub_name", "experience_years"
            ),
            on="driver_id",
            how="left",
        )
        .join(routes.select("route_id", "distance_km"), on="route_id", how="left")
    )
    df = add_delivery_metrics(df)
    df = (
        df.withColumn("driver_name", F.coalesce("driver_name", F.lit("Unknown")))
        .withColumn("hub_id", F.coalesce("hub_id", F.lit("UNKNOWN")))
        .withColumn("hub_name", F.coalesce("hub_name", F.lit("Unknown")))
        .withColumn("distance_km", F.coalesce("distance_km", F.lit(0.0)))
    )

    result = (
        df.groupBy(
            "driver_id", "driver_name", "hub_id", "hub_name", "experience_years"
        )
        .agg(
            F.count("delivery_id").alias("total_deliveries"),
            sum_when(F.col("delivery_status") == "DELIVERED").alias(
                "delivered_deliveries"
            ),
            sum_when(F.col("is_on_time")).alias("on_time_deliveries"),
            sum_when(F.col("is_late")).alias("late_deliveries"),
            sum_when(F.col("delivery_status") == "FAILED").alias(
                "failed_deliveries"
            ),
            F.round(F.sum("delay_minutes"), 2).alias("total_delay_minutes"),
            F.round(F.sum("distance_km"), 2).alias("total_distance_km"),
        )
    )

    return result.withColumn(
        "on_time_rate_percentage",
        safe_percentage("on_time_deliveries", "delivered_deliveries"),
    ).withColumn(
        "avg_delay_minutes",
        safe_average("total_delay_minutes", "late_deliveries"),
    )


# ---------------------------------------------------------------------------
# Gold layer — vehicle performance
# ---------------------------------------------------------------------------


@dp.materialized_view(
    name="gold_vehicle_performance",
    comment="Deliveries, delays, breakdowns and load for each vehicle",
)
def gold_vehicle_performance():
    deliveries = spark.read.table("silver_deliveries")
    vehicles = spark.read.table("silver_vehicles")

    df = deliveries.join(
        vehicles.select(
            "vehicle_id",
            "registration_number",
            "vehicle_type",
            "hub_id",
            "hub_name",
            "capacity_kg",
        ),
        on="vehicle_id",
        how="left",
    )
    df = add_delivery_metrics(df)
    df = (
        df.withColumn(
            "registration_number",
            F.coalesce("registration_number", F.lit("UNKNOWN")),
        )
        .withColumn("vehicle_type", F.coalesce("vehicle_type", F.lit("UNKNOWN")))
        .withColumn("hub_id", F.coalesce("hub_id", F.lit("UNKNOWN")))
        .withColumn("hub_name", F.coalesce("hub_name", F.lit("Unknown")))
        .withColumn("capacity_kg", F.coalesce("capacity_kg", F.lit(0.0)))
        .withColumn(
            "load_utilization_percentage",
            F.when(
                F.col("capacity_kg") > 0,
                F.round(
                    F.col("package_weight_kg") / F.col("capacity_kg") * 100, 2
                ),
            ),
        )
    )

    result = (
        df.groupBy(
            "vehicle_id",
            "registration_number",
            "vehicle_type",
            "hub_id",
            "hub_name",
            "capacity_kg",
        )
        .agg(
            F.count("delivery_id").alias("total_deliveries"),
            sum_when(F.col("delivery_status") == "DELIVERED").alias(
                "delivered_deliveries"
            ),
            sum_when(F.col("is_on_time")).alias("on_time_deliveries"),
            sum_when(F.col("is_late")).alias("late_deliveries"),
            sum_when(F.col("delivery_status") == "FAILED").alias(
                "failed_deliveries"
            ),
            sum_when(
                F.col("is_late") & (F.col("delay_reason") == "VEHICLE_BREAKDOWN")
            ).alias("breakdown_delays"),
            F.round(F.sum("delay_minutes"), 2).alias("total_delay_minutes"),
            F.round(F.sum("package_weight_kg"), 2).alias("total_weight_kg"),
            F.round(F.avg("load_utilization_percentage"), 2).alias(
                "avg_load_utilization_percentage"
            ),
        )
    )

    return result.withColumn(
        "on_time_rate_percentage",
        safe_percentage("on_time_deliveries", "delivered_deliveries"),
    ).withColumn(
        "avg_delay_minutes",
        safe_average("total_delay_minutes", "late_deliveries"),
    )
