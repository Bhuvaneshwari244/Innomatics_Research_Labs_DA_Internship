# Manufacturing Production & Quality Analytics

End-to-end Data Engineering project on Databricks: Auto Loader ingestion into a Bronze/Silver/Gold
Delta Lake medallion architecture via a Lakeflow Spark Declarative Pipeline, validated and aggregated
into four Gold analytics tables, and visualized in a published 3-page AI/BI Dashboard covering
production output, machine performance, product quality and downtime.

**Stack:** Databricks - PySpark - Auto Loader - Delta Lake - Lakeflow Spark Declarative Pipelines -
Lakeflow Jobs - Databricks SQL - AI/BI Dashboards

## 1. Project Overview
Manufacturing data from 3 factories (Pune, Nashik, Aurangabad), 6 production lines and 12 machines
(Jan-Mar 2026) is ingested from CSV files, validated, aggregated and visualized.

## 2. Business Objectives
- Track production output vs ideal capacity (units, runs, run minutes).
- Compare machine and production-line performance.
- Monitor product quality (defect rate by product, category and defect type).
- Analyze downtime by reason, machine and line, including maintenance flags.

## 3. Architecture

    Landing Volume (CSV)  ->  Bronze (raw, incremental Auto Loader)
                           ->  Silver (typed, validated, valid/rejected)
                           ->  Gold (4 aggregated materialized views)
                           ->  AI/BI Dashboard (3 pages, published)

Unity Catalog: manufacturing.manufacturing_schema

## 4. Source Datasets

| File | Grain | Primary key | Rows |
| --- | --- | --- | --- |
| machines.csv | 1 row = 1 machine | machine_id | 12 |
| production.csv | 1 row = 1 production run | production_id | 1000 |
| quality_inspections.csv | 1 row = 1 inspection (1 per run) | inspection_id | 1000 |
| machine_downtime.csv | 1 row = 1 downtime event (0-2 per run) | downtime_id | 1266 |

Relationships: production -> machines (machine_id); quality inspections and downtime ->
production (production_id).

## 5. Data Ingestion (Bronze)
Four streaming tables (bronze_machines, bronze_production, bronze_quality_inspections,
bronze_machine_downtime) built with Auto Loader (cloudFiles, CSV with header), schema evolution
enabled. Every row carries ingestion_timestamp, source_file_name and _rescued_data for audit.
Incremental ingestion - refreshes never re-ingest processed files. Counts reconcile 100% with
source: 12 / 1000 / 1000 / 1266.

## 6. Cleaning and Validation (Silver)
Per entity: trim/standardize text, cast dates/timestamps/integers, normalize maintenance_required
Yes/No to BOOLEAN, and tag every row with duplicate_count, validation_reason and record_status
(VALID/REJECTED). Rejected records are preserved in separate _rejected tables - nothing is silently
deleted. Rules enforced: unique non-null keys, run_minutes + downtime_minutes = planned_minutes,
inspected = defective + good, end > start timestamps, referential integrity, non-negative quantities.
Result: 1,264 valid downtime events, 2 rejected zero-duration events (DT00054, DT00766); all other
layers fully valid.

## 7. Gold Analytics Tables

| Table | Grain | Key measures |
| --- | --- | --- |
| gold_daily_production | date x factory x product | units, ideal units, run/downtime/planned minutes, runs, output_vs_ideal_percentage |
| gold_machine_performance | machine | units, ideal units, run/downtime minutes, runs, machine_performance_percentage |
| gold_quality_analysis | product x defect type x result | inspected/defective/good units, inspections, defect_rate_percentage |
| gold_downtime_analysis | machine x reason x maintenance | downtime minutes, downtime events |

All percentages are SUM/SUM at query grain (safe division, zero denominators handled);
pre-calculated percentages are never averaged.

## 8. Pipeline Execution
Lakeflow Spark Declarative Pipeline "Manufacturing Medallion Analytics (SDP) (2)" on serverless
compute, publishing to catalog manufacturing, schema manufacturing_schema. One update run
builds all Silver tables and the 4 Gold materialized views.

## 9. Dashboard (AI/BI)
Three pages, published and shareable:
- Production Overview - KPIs (Total Units Produced, Total Ideal Units, Output vs Ideal %, Total
  Production Runs) + daily trend, factory/product/category breakdowns, output-vs-ideal trend,
  factory performance; filters: production date, factory, product category.
- Machine Performance - KPIs (Total Machines, units, run/downtime minutes) + machine/line/type
  production and performance, downtime by machine and reason; filters: factory, machine, line.
- Quality & Downtime - KPIs (inspected, defective, good units, defect rate %) + defect mix, product
  and category quality, downtime by reason/machine/line, maintenance analysis; filters: defect
  type, downtime reason, machine, factory.

Verified KPIs: 629,925 units produced - 716,027 ideal units - 87.98% output vs ideal - 2.95% defect
rate (18,574 defective of 629,925 inspected) - 18,097 downtime minutes - 431,933 run minutes -
1,000 production runs.

## 10. Data Quality Checks
12 end-to-end checks, all PASS: source-bronze row reconciliation, valid/rejected reconciliation,
duplicate keys, nulls, invalid dates/timestamps/numerics, referential integrity (machines,
production, quality, downtime), gold row counts, production/ideal totals, inspected = defective +
good, downtime aggregation consistency, percentage recomputation.

## 11. Project Folder Structure

    /Volumes/manufacturing/manufacturing_schema/landing/        # source CSVs
    /Volumes/manufacturing/manufacturing_schema/exports/       # this package zip
    Manufacturing Medallion Analytics (SDP) (2)/transformations/  # bronze/silver/gold .py
    Manufacturing Production & Quality Analytics (Rebuild).lvdash.json  # dashboard (in the pipeline Space)

## 12. Setup and Execution
1. Upload the four CSVs to the landing volume.
2. Open the pipeline, confirm serverless channel and target catalog/schema, click Start.
3. Verify tables in Catalog Explorer; run the DQ query suite.
4. Open the dashboard and publish (run-as-credential mode plus a refresh schedule recommended).

## 13. Screenshots
(Add: pipeline run success, the 3 dashboard pages, a job run history, catalog table list.)

## 14. Key Learnings
- Medallion design keeps raw data immutable and lets validation evolve without re-ingestion.
- Preserving rejected rows with reasons is essential for trustworthy manufacturing analytics.
- SUM/SUM ratio measures (not averaged percentages) are the correct way to roll up KPIs.
- Auto Loader plus schema evolution makes incremental CSV ingestion idempotent across refreshes.
