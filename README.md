# 📊 Data Analytics & Data Engineering Portfolio | Innomatics Research Labs

<p align="center">

![Python](https://img.shields.io/badge/Python-Programming-blue?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Database-orange?logo=mysql&logoColor=white)
![Data Analytics](https://img.shields.io/badge/Data-Analytics-purple)
![Power BI](https://img.shields.io/badge/Power%20BI-Business%20Intelligence-yellow?logo=powerbi&logoColor=black)
![Databricks](https://img.shields.io/badge/Databricks-Data%20Engineering-red?logo=databricks&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-Apache%20Spark-orange?logo=apachespark&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Version%20Control-black?logo=github)

</p>
 
## 🟦 1. About This Repository 

Welcome to my **Data Analytics & Data Engineering Portfolio**, a collection of programming assignments, analytical exercises, technical implementations, and practical projects completed during my training at **Innomatics Research Labs**.

This repository documents my learning journey across:

- Python Programming and Problem-Solving
- Data Analytics and Exploratory Data Analysis
- Data Cleaning and Preprocessing
- Statistical Analysis
- SQL and Database Operations
- Data Visualization and Business Intelligence 
- Data Engineering and ETL Pipelines
- PySpark and Apache Spark
- Databricks and Delta Lake
- Medallion Architecture
- Interactive Dashboard Development

The objective of this repository is to demonstrate my understanding of data-related concepts and their practical applications through hands-on assignments and projects.

## 🎯 2. Learning Objectives

- Develop strong Python programming and problem-solving skills.
- Understand the complete data analytics lifecycle.
- Explore datasets and identify meaningful patterns.
- Perform data cleaning and preprocessing.
- Apply statistical techniques to analyze data.
- Write SQL queries for data retrieval and manipulation.
- Create visualizations to communicate analytical findings.
- Understand business intelligence and dashboard development.
- Build data ingestion and transformation pipelines.
- Work with Databricks, PySpark, and Delta Lake.
- Understand Bronze, Silver, and Gold data architecture.
- Transform raw data into analytics-ready datasets.

## 🧠 3. Introduction to Data Analytics

### What is Data Analytics?

**Data Analytics** is the process of collecting, organizing, cleaning, transforming, and analyzing data to discover useful information, identify patterns, answer business questions, and support decision-making.

Organizations generate large amounts of data through transactions, customers, products, operations, and other business activities. Data Analytics helps convert this raw data into meaningful insights.

**Example:**

Consider an e-commerce business.

- Raw Data: Customer orders, products, prices, quantities, and payment details.
- Data Processing: Remove duplicates, handle missing values, and standardize records.
- Data Analysis: Calculate revenue, identify popular products, and compare sales.
- Business Insights: Understand customer purchasing patterns and product performance.
- Decision-Making: Improve inventory planning and business strategies.

### Data Analytics Lifecycle

1. Define the business problem.
2. Collect relevant data.
3. Understand the dataset.
4. Clean and preprocess the data.
5. Explore and analyze the data.
6. Perform statistical analysis.
7. Visualize the findings.
8. Generate business insights.
9. Communicate results through reports and dashboards.

### Types of Data Analytics

| Type | Explanation | Example |
|---|---|---|
| Descriptive Analytics | Explains what happened in the past. | Monthly sales report |
| Diagnostic Analytics | Explains why something happened. | Investigating a sales decline |
| Predictive Analytics | Estimates what may happen in the future. | Sales forecasting |
| Prescriptive Analytics | Suggests possible actions to achieve a desired outcome. | Inventory optimization |

## 🟣 4. Important Data Analytics Concepts

### 🔹 4.1 Data and Dataset

**Data** refers to raw facts, observations, or measurements collected from different sources.

A **Dataset** is an organized collection of data, commonly represented in rows and columns.

Example:

| Order ID | Product | Quantity | Price |
|---|---|---:|---:|
| 101 | Laptop | 2 | 50000 |
| 102 | Mouse | 3 | 500 |
| 103 | Keyboard | 1 | 1200 |

Important dataset terminology:

- **Rows:** Individual records or observations.
- **Columns:** Variables or attributes.
- **Features:** Input variables used for analysis.
- **Records:** Individual entries in a dataset.
- **Data Types:** The formats of stored values, such as integer, float, string, and date.

### 🔹 4.2 Data Collection

Data Collection is the process of gathering information from different sources for analysis.

Common data sources:

- CSV files
- Excel files
- Databases
- APIs
- Websites
- Business applications
- Transaction systems

Example:

```python
import pandas as pd

df = pd.read_csv("sales.csv")
```

### 🔹 4.3 Data Cleaning

**Data Cleaning** is the process of identifying and correcting inaccurate, incomplete, duplicated, or inconsistent data.

Important techniques:

| Technique | Purpose |
|---|---|
| Missing Value Treatment | Handles empty or unavailable values. |
| Duplicate Removal | Removes repeated records. |
| Data Type Conversion | Changes columns into appropriate formats. |
| Standardization | Makes inconsistent values uniform. |
| Outlier Detection | Identifies unusually high or low values. |
| Data Validation | Checks whether records follow expected rules. |

Example:

```python
# Check missing values
df.isnull().sum()

# Remove duplicates
df = df.drop_duplicates()

# Fill missing numerical values
df['Sales'] = df['Sales'].fillna(df['Sales'].median())

# Check dataset information
df.info()
```

### 🔹 4.4 Exploratory Data Analysis (EDA)

**Exploratory Data Analysis (EDA)** is the process of examining and understanding a dataset using statistical summaries and visualizations before performing deeper analysis.

EDA helps identify:

- Data distributions
- Missing values
- Duplicate records
- Outliers
- Relationships between variables
- Trends and patterns
- Unusual observations

**Common EDA techniques:**

| Technique | Explanation |
|---|---|
| Univariate Analysis | Studies one variable at a time. |
| Bivariate Analysis | Studies the relationship between two variables. |
| Multivariate Analysis | Examines relationships among multiple variables. |
| Correlation Analysis | Measures the strength and direction of relationships. |
| Outlier Analysis | Identifies unusual observations. |

Example:

```python
# First five rows
df.head()

# Dataset dimensions
df.shape

# Column information
df.info()

# Statistical summary
df.describe()

# Missing values
df.isnull().sum()

# Correlation
df.corr(numeric_only=True)
```

### 🔹 4.5 Statistical Analysis

Statistics is the study of collecting, organizing, analyzing, interpreting, and presenting data.

Statistical analysis helps summarize datasets and understand patterns.

**A. Measures of Central Tendency**

| Measure | Explanation |
|---|---|
| Mean | Average value of a dataset. |
| Median | Middle value after sorting the data. |
| Mode | Most frequently occurring value. |

Formulas:

Mean:

\[
Mean = \frac{\sum x_i}{n}
\]

**B. Measures of Dispersion**

| Measure | Explanation |
|---|---|
| Range | Difference between maximum and minimum values. |
| Variance | Measures how far values spread around the mean. |
| Standard Deviation | Measures the typical spread around the mean. |
| Interquartile Range | Difference between the third and first quartiles. |

Formulas:

\[
Range = Maximum - Minimum
\]

\[
IQR = Q3 - Q1
\]

**C. Correlation**

Correlation measures the strength and direction of the relationship between two variables.

- Positive Correlation: Both variables tend to increase together.
- Negative Correlation: One variable tends to decrease when the other increases.
- Zero Correlation: No linear relationship is indicated.

The Pearson correlation coefficient ranges from -1 to +1.

### 🔹 4.6 Data Aggregation

Data Aggregation is the process of combining individual records into summarized results.

Common aggregation functions:

- `sum()` – Calculates the total.
- `mean()` – Calculates the average.
- `count()` – Counts records.
- `min()` – Finds the minimum.
- `max()` – Finds the maximum.
- `median()` – Finds the median.

Example:

```python
# Total sales
df['Sales'].sum()

# Average sales
df['Sales'].mean()

# Category-wise sales
df.groupby('Category')['Sales'].sum()
```

### 🔹 4.7 Data Visualization

Data Visualization represents information using graphical elements such as charts, graphs, and plots.

It helps communicate patterns, comparisons, distributions, and trends.

| Visualization | Purpose |
|---|---|
| Bar Chart | Compares categories. |
| Line Chart | Shows changes over time. |
| Pie Chart | Displays proportions. |
| Histogram | Shows numerical distributions. |
| Scatter Plot | Displays relationships between two numerical variables. |
| Box Plot | Identifies distributions and potential outliers. |
| Heatmap | Displays values using color intensity. |

Example:

```python
import matplotlib.pyplot as plt
import seaborn as sns

sns.barplot(data=df, x='Category', y='Sales')

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()
```

## 🟢 5. Python for Data Analytics

### What is Python?

Python is a high-level, general-purpose programming language widely used for data analysis, automation, data science, and data engineering.

Its simple syntax and extensive library ecosystem make it useful for working with structured and unstructured data.

### Important Python Concepts

- Variables and Data Types
- Conditional Statements
- Loops and Iterations
- Functions
- Lists, Tuples, Sets, and Dictionaries
- String Manipulation
- List Comprehensions
- Exception Handling
- File Handling
- Object-Oriented Programming
- Logical and Analytical Problem-Solving

### Important Python Libraries

| Library | Explanation | Common Uses |
|---|---|---|
| Pandas | Data manipulation library. | DataFrames, filtering, grouping |
| NumPy | Numerical computing library. | Arrays and mathematical operations |
| Matplotlib | Data visualization library. | Charts and plots |
| Seaborn | Statistical visualization library. | Statistical charts and heatmaps |

### 🔹 5.1 Pandas

**Pandas** is a Python library used for data manipulation and analysis. It provides two important data structures:

- Series – One-dimensional labeled data.
- DataFrame – Two-dimensional tabular data.

Example:

```python
import pandas as pd

df = pd.read_csv("data.csv")

print(df.head())
print(df.shape)
print(df.columns)
print(df.describe())
```

Important Pandas methods:

| Method | Purpose |
|---|---|
| `head()` | Displays first records. |
| `tail()` | Displays last records. |
| `info()` | Displays column and data type information. |
| `describe()` | Generates statistical summaries. |
| `isnull()` | Identifies missing values. |
| `dropna()` | Removes missing values. |
| `fillna()` | Fills missing values. |
| `drop_duplicates()` | Removes duplicate records. |
| `groupby()` | Groups records for aggregation. |
| `sort_values()` | Sorts records. |
| `value_counts()` | Counts unique values. |
| `merge()` | Combines DataFrames. |

### 🔹 5.2 NumPy

**NumPy (Numerical Python)** is a library used for numerical computing and efficient array operations.

Example:

```python
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(np.mean(numbers))
print(np.median(numbers))
print(np.std(numbers))
print(np.sum(numbers))
```

### 🔹 5.3 Matplotlib and Seaborn

**Matplotlib** is a Python library used to create charts and visualizations.

**Seaborn** is built on Matplotlib and provides convenient functions for statistical visualization.

Example:

```python
import matplotlib.pyplot as plt
import seaborn as sns

sns.histplot(df['Sales'], kde=True)

plt.title("Sales Distribution")
plt.show()
```

## 🟠 6. SQL and Database Management

### What is SQL?

**SQL (Structured Query Language)** is a standard language used to communicate with relational databases.

It allows users to create tables, retrieve information, insert records, update data, and perform database operations.

### What is a Database?

A database is an organized collection of data that can be stored, accessed, and managed efficiently.

A relational database stores information in tables containing rows and columns.

### Important SQL Categories

| Category | Full Form | Purpose |
|---|---|---|
| DDL | Data Definition Language | Defines database structures. |
| DML | Data Manipulation Language | Modifies records. |
| DQL | Data Query Language | Retrieves records. |
| DCL | Data Control Language | Manages permissions. |
| TCL | Transaction Control Language | Manages transactions. |

### 🔹 6.1 SQL Commands

**DDL Commands:**

```sql
CREATE TABLE Employees (
    Employee_ID INT,
    Employee_Name VARCHAR(100),
    Salary DECIMAL(10,2)
);

ALTER TABLE Employees
ADD Department VARCHAR(50);

DROP TABLE Employees;
```

**DML Commands:**

```sql
INSERT INTO Employees
VALUES (101, 'John', 45000, 'IT');

UPDATE Employees
SET Salary = 50000
WHERE Employee_ID = 101;

DELETE FROM Employees
WHERE Employee_ID = 101;
```

**DQL Command:**

```sql
SELECT *
FROM Employees;
```

### 🔹 6.2 Filtering and Sorting

```sql
SELECT *
FROM Employees
WHERE Salary > 30000
ORDER BY Salary DESC;
```

Important clauses:

- `WHERE` – Filters records.
- `ORDER BY` – Sorts records.
- `GROUP BY` – Groups similar values.
- `HAVING` – Filters grouped results.
- `DISTINCT` – Returns unique values.
- `LIMIT` – Restricts the number of returned records.

### 🔹 6.3 SQL Aggregate Functions

| Function | Purpose |
|---|---|
| `COUNT()` | Counts records. |
| `SUM()` | Calculates total. |
| `AVG()` | Calculates average. |
| `MIN()` | Finds minimum value. |
| `MAX()` | Finds maximum value. |

Example:

```sql
SELECT
    Department,
    COUNT(*) AS Employee_Count,
    AVG(Salary) AS Average_Salary,
    SUM(Salary) AS Total_Salary
FROM Employees
GROUP BY Department;
```

### 🔹 6.4 SQL Joins

A JOIN combines records from two or more tables based on a related column.

| Join | Explanation |
|---|---|
| INNER JOIN | Returns matching records from both tables. |
| LEFT JOIN | Returns all records from the left table and matching records from the right. |
| RIGHT JOIN | Returns all records from the right table and matching records from the left. |
| FULL OUTER JOIN | Returns matching and non-matching records from both tables. |

Example:

```sql
SELECT
    Customers.Customer_Name,
    Orders.Order_ID
FROM Customers
INNER JOIN Orders
ON Customers.Customer_ID = Orders.Customer_ID;
```

## 🔵 7. Business Intelligence & Power BI

### What is Business Intelligence?

**Business Intelligence (BI)** refers to the processes and technologies used to transform business data into meaningful reports, visualizations, and insights that support decision-making.

### What is Power BI?

**Microsoft Power BI** is a Business Intelligence and data visualization platform used to connect, transform, model, analyze, and visualize data through interactive reports and dashboards.

### Important Power BI Components

| Component | Explanation |
|---|---|
| Power BI Desktop | Application used to build data models and reports. |
| Power Query | Tool used to connect, clean, and transform data. |
| Data Model | Structure that connects related tables. |
| DAX | Formula language used for calculations and analysis. |
| Report | Collection of interactive report pages and visuals. |
| Dashboard | A single-page canvas of pinned visuals in Power BI Service. |

### 🔹 7.1 Power Query

**Power Query** is a data transformation and preparation tool used to connect to data sources and perform cleaning operations before loading data into a model.

Common operations:

- Remove columns
- Filter rows
- Replace values
- Change data types
- Remove duplicates
- Split columns
- Merge queries
- Append queries

### 🔹 7.2 Data Modeling

Data Modeling is the process of organizing tables and defining relationships between them.

Common relationship types:

- One-to-One
- One-to-Many
- Many-to-One
- Many-to-Many

A **Star Schema** is a commonly used data modeling design with a central fact table connected to dimension tables.

- Fact Table – Stores measurable business events, such as sales or transactions.
- Dimension Table – Stores descriptive information, such as customers, products, and dates.

### 🔹 7.3 DAX (Data Analysis Expressions)

**DAX** is a formula language used in Power BI to create calculations, measures, and calculated columns.

Example:

```dax
Total Sales = SUM(Sales[Sales_Amount])
```

```dax
Total Orders = DISTINCTCOUNT(Sales[Order_ID])
```

```dax
Average Sales = AVERAGE(Sales[Sales_Amount])
```

Important DAX functions:

| Function | Purpose |
|---|---|
| `SUM()` | Calculates the total. |
| `AVERAGE()` | Calculates the average. |
| `COUNT()` | Counts numerical values. |
| `COUNTROWS()` | Counts table rows. |
| `DISTINCTCOUNT()` | Counts unique values. |
| `CALCULATE()` | Evaluates an expression under modified filter context. |
| `FILTER()` | Returns rows matching a condition. |
| `DIVIDE()` | Performs division with safe handling of a zero denominator. |
| `RELATED()` | Retrieves a related value from another table. |

### 🔹 7.4 KPIs and Dashboard Design

**KPI (Key Performance Indicator)** is a measurable value used to evaluate progress toward a business objective.

Examples:

- Total Revenue
- Total Orders
- Average Order Value
- Profit Margin
- Customer Count
- Delivery Rate

A good dashboard should:

- Present important KPIs clearly.
- Use suitable visualizations.
- Maintain consistent formatting.
- Include useful filters and slicers.
- Avoid unnecessary visual clutter.
- Help users identify business trends and patterns.

## 🔴 8. Introduction to Data Engineering

### What is Data Engineering?

**Data Engineering** is the discipline of designing, building, and maintaining systems that collect, ingest, store, transform, and deliver data for analytics and other applications.

Data Engineers create reliable data pipelines that move data from different sources into structured, usable destinations.

### Data Analytics vs Data Engineering

| Data Analytics | Data Engineering |
|---|---|
| Focuses on analyzing data. | Focuses on building data systems and pipelines. |
| Generates insights and reports. | Prepares and delivers reliable datasets. |
| Uses Python, SQL, and BI tools. | Uses Spark, Databricks, and data pipeline technologies. |
| Supports business decisions. | Supports data availability and processing. |

### 🔹 8.1 ETL and ELT

**ETL** stands for Extract, Transform, Load.

1. Extract – Collect data from source systems.
2. Transform – Clean and convert data.
3. Load – Store the processed data in the destination.

**ELT** stands for Extract, Load, Transform.

1. Extract data from source systems.
2. Load raw data into the destination.
3. Transform data within the destination platform.

Both approaches help move data from source systems into useful analytical environments.

### 🔹 8.2 Data Pipeline

A Data Pipeline is a sequence of automated processes that moves and transforms data from one or more sources into a destination.

Typical pipeline:

```text
Data Sources
     |
     ▼
Data Ingestion
     |
     ▼
Raw Data Storage
     |
     ▼
Data Cleaning
     |
     ▼
Data Transformation
     |
     ▼
Data Aggregation
     |
     ▼
Analytics-Ready Tables
     |
     ▼
Reports & Dashboards
```

### 🔹 8.3 Apache Spark

**Apache Spark** is a distributed data processing engine designed to process large datasets across multiple computers.

It supports scalable data processing and provides APIs for Python, SQL, Scala, and Java.

### 🔹 8.4 PySpark

**PySpark** is the Python API for Apache Spark. It allows developers to work with distributed data processing using Python.

Example:

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("DataProcessing") \
    .getOrCreate()

df = spark.read.csv(
    "sales.csv",
    header=True,
    inferSchema=True
)

df.show()
```

Important PySpark operations:

```python
# Display data
df.show()

# View schema
df.printSchema()

# Select columns
df.select("Product", "Sales").show()

# Filter records
df.filter(df.Sales > 1000).show()

# Group and aggregate
df.groupBy("Category").sum("Sales").show()

# Remove duplicates
df.dropDuplicates()
```

### 🔹 8.5 Databricks

**Databricks** is a unified data and AI platform built around Apache Spark and the Lakehouse concept.

It provides an environment for data engineering, analytics, data science, and machine learning workflows.

Common uses:

- Data ingestion
- Data transformation
- Distributed processing
- Data pipeline development
- Delta Lake table management
- SQL analytics
- Dashboard development

### 🔹 8.6 Delta Lake

**Delta Lake** is an open-source storage framework that adds reliability features to data lakes.

Important capabilities include:

- ACID transactions
- Schema enforcement
- Schema evolution
- Version history and time travel
- Reliable batch and streaming data operations

Delta Lake helps maintain consistent and reliable data during processing.

### 🔹 8.7 Medallion Architecture

**Medallion Architecture** is a data organization approach that separates data into three layers: Bronze, Silver, and Gold.

<details>
<summary><strong>🥉 Bronze Layer – Raw Data</strong></summary>

The Bronze Layer stores data ingested from source systems with minimal transformation.

Purpose:

- Preserve original source data.
- Maintain raw records.
- Support traceability.
- Provide a starting point for processing.

</details>

<details>
<summary><strong>🥈 Silver Layer – Cleaned Data</strong></summary>

The Silver Layer contains cleaned, standardized, and validated data.

Common operations:

- Remove duplicate records.
- Handle missing values.
- Standardize column names.
- Apply data type conversions.
- Validate records.
- Perform transformations.

</details>

<details>
<summary><strong>🥇 Gold Layer – Business-Ready Data</strong></summary>

The Gold Layer contains curated datasets designed for reporting, analytics, and business intelligence.

Common operations:

- Business-level aggregations.
- Category-wise analysis.
- Product performance analysis.
- Customer analysis.
- KPI calculations.
- Dashboard-ready table preparation.

</details>

Architecture overview:

```text
          SOURCE DATA
               |
               ▼
        DATA INGESTION
               |
               ▼
       🥉 BRONZE LAYER
          Raw Data
               |
               ▼
       🥈 SILVER LAYER
     Cleaned & Validated
               |
               ▼
        🥇 GOLD LAYER
      Business-Ready Data
               |
               ▼
       REPORTS & DASHBOARDS
```

### 🔹 8.8 Databricks Auto Loader

**Auto Loader** is a Databricks feature used to incrementally and efficiently ingest new files from cloud storage into a data processing environment.

It is useful when new files arrive continuously and need to be processed without manually listing every file.

### 🔹 8.9 Lakeflow Spark Declarative Pipelines

**Lakeflow Spark Declarative Pipelines (SDP)** is a Databricks framework for defining and managing data pipelines declaratively.

It helps organize data transformations, manage dependencies, and implement data quality expectations within pipeline workflows.

## 📁 9. Practical Project Portfolio

### 🟢 Project 01: E-Commerce Sales Data Engineering Pipeline

**Project Area:** Data Engineering

**Platform:** Databricks

**Architecture:** Medallion Architecture

**Objective:**

Build an end-to-end data engineering pipeline that ingests, processes, cleans, transforms, and organizes e-commerce sales data into analytics-ready datasets.

**Technologies Used:**

- Databricks
- Apache Spark
- PySpark
- Delta Lake
- Databricks Auto Loader
- Lakeflow Spark Declarative Pipelines
- SQL

**Implementation Workflow:**

1. Ingest raw e-commerce data using Databricks Auto Loader.
2. Store ingested records in the Bronze Layer.
3. Clean and standardize records in the Silver Layer.
4. Apply data quality checks and validation.
5. Transform data into business-level analytical datasets.
6. Store curated outputs in the Gold Layer.
7. Use Gold tables for business analysis and dashboard development.

**Medallion Architecture Implementation:**

| Layer | Implementation |
|---|---|
| Bronze | Raw data ingestion and storage |
| Silver | Data cleaning, standardization, and validation |
| Gold | Business-ready analytical datasets |

**Gold Layer Analytics Outputs:**

| Gold Analytics Table | Purpose |
|---|---|
| `gold_delivered_orders` | Delivered orders analysis |
| `gold_city_sales` | City-wise sales analysis |
| `gold_category_sales` | Category-wise sales analysis |
| `gold_product_sales` | Product sales analysis |
| `gold_payment_analysis` | Payment analysis |

**Key Concepts Applied:**

- Data Ingestion
- ETL and ELT Concepts
- Distributed Data Processing
- PySpark Transformations
- Delta Lake
- Medallion Architecture
- Data Quality Checks
- Business-Level Aggregations
- Analytics-Ready Data Preparation

**Dashboard:** E-Commerce Sales Analytics Dashboard using Gold Layer analytical datasets.

### 🟢 Project 02: Data Analytics Assignments

**Project Area:** Data Analytics

This section contains practical assignments and exercises focused on understanding datasets, analyzing information, and developing analytical skills.

**Areas Covered:**

- Data exploration and understanding
- Data cleaning and preprocessing
- Missing value analysis
- Duplicate detection
- Exploratory Data Analysis
- Statistical analysis
- Data aggregation
- Data visualization
- Business-oriented analysis

**Technologies:** Python, Pandas, NumPy, Matplotlib, Seaborn, SQL, Power BI, and Jupyter Notebook.

### 🟢 Project 03: Python Programming & Problem-Solving

**Project Area:** Python Programming

This section contains Python programming exercises, coding assignments, and problem-solving activities.

**Topics Covered:**

- Python fundamentals
- Variables and data types
- Conditional statements
- Loops and iterations
- Functions
- Lists, tuples, sets, and dictionaries
- String manipulation
- List comprehensions
- Exception handling
- Logical problem-solving

**Objective:** Strengthen programming fundamentals and develop logical thinking through practical coding exercises.

## 🔄 10. End-to-End Data Workflow

The following workflow connects the major concepts covered in this repository.

```text
       BUSINESS PROBLEM
              |
              ▼
        DATA COLLECTION
              |
              ▼
         DATA INGESTION
              |
              ▼
       DATA UNDERSTANDING
              |
              ▼
        DATA CLEANING
              |
              ▼
       EXPLORATORY DATA
          ANALYSIS
              |
              ▼
      DATA TRANSFORMATION
              |
              ▼
       DATA PROCESSING
              |
              ▼
       DATA AGGREGATION
              |
              ▼
       ANALYTICAL TABLES
              |
              ▼
      REPORTS & DASHBOARDS
              |
              ▼
       BUSINESS INSIGHTS
```

## 🧰 11. Technologies & Tools

| Category | Tools & Technologies |
|---|---|
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | MySQL |
| Query Language | SQL |
| Business Intelligence | Power BI |
| Data Engineering | Databricks, PySpark, Apache Spark |
| Data Storage | Delta Lake |
| Data Ingestion | Databricks Auto Loader |
| Pipeline Development | Lakeflow Spark Declarative Pipelines |
| Data Architecture | Medallion Architecture |
| Development Environment | Jupyter Notebook, VS Code, MySQL Workbench |
| Version Control | Git, GitHub |

## 📂 12. Repository Structure

```text
Innomatics_Research_Labs_DA_Internship/
│
├── Data Analytics/
│
├── Data Engineering/
│   └── E-Commerce Sales Data Engineering Pipeline
│
├── Docs/
│
├── Python_Tasks/
│
├── Task3_Python/
│
├── Task4/
│
├── Task5/
│
├── Task6/
│
├── Task7/
│
├── Python Trap Bank Task - Predict and Execute.ipynb
│
├── Task_2_Python_Problem-Solving_Practice.ipynb
│
├── Task_3_Python_Coding_Problem-Solving.ipynb
│
├── Task3_Python.zip
├── Task4.zip
├── Task5.zip
├── Task6.zip
├── Task7.zip
│
└── README.md
```

## 🚀 13. How to Explore This Repository

**Step 1: Clone the repository**

```bash
git clone https://github.com/Bhuvaneshwari244/Innomatics_Research_Labs_DA_Internship.git
```

**Step 2: Navigate to the repository**

```bash
cd Innomatics_Research_Labs_DA_Internship
```

**Step 3: Install commonly used Python libraries**

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

**Step 4: Start Jupyter Notebook**

```bash
jupyter notebook
```

**Step 5:** Open the required assignment or notebook and execute the cells sequentially.

**For Data Engineering:** Explore the Databricks and PySpark project files in the `Data Engineering` folder. The pipeline is intended to be run in its corresponding Databricks environment.

*Note: Individual notebooks and projects may require additional libraries, datasets, database configurations, or platform access.*

## 🎓 14. Skills & Learning Outcomes

Through the assignments and project implementations in this repository, I have developed practical knowledge in:

**Programming & Data Analysis**
- Python Programming
- Pandas and NumPy
- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- Statistical Analysis
- Data Aggregation
- Data Visualization

**Database & Business Intelligence**
- SQL Queries
- Relational Database Concepts
- Power BI
- Power Query
- DAX Fundamentals
- Data Modeling
- KPI and Dashboard Concepts

**Data Engineering**
- ETL and ELT Concepts
- Data Ingestion
- Apache Spark
- PySpark
- Databricks
- Delta Lake
- Medallion Architecture
- Data Quality and Validation
- Data Pipeline Development

**Professional Skills**
- Logical Thinking
- Analytical Problem-Solving
- Technical Documentation
- Project Organization
- Git and GitHub

## 📈 15. My Learning Journey

This repository represents my continuous learning and practical implementation throughout the **Innomatics Research Labs Data Analytics and Data Engineering training program**.

Each assignment and project has helped me connect theoretical concepts with practical applications, strengthen my technical knowledge, and understand how data moves from raw sources to meaningful business insights.

I will continue updating this repository as I complete additional assignments and projects.

## 🙏 16. Acknowledgement

I sincerely thank **Innomatics Research Labs**, my trainers, mentors, and the program management team for providing this learning opportunity and supporting my technical development.

The hands-on assignments and project-based learning have helped me improve my programming, analytical, and data engineering skills.

## 👩‍💻 17. About Me

**Bhuvaneshwari Rebba**

Aspiring Data Analyst | Data Analytics | Data Engineering | Python | SQL | Power BI | Databricks

I am passionate about working with data, exploring analytical techniques, developing data pipelines, and creating solutions that transform raw information into meaningful insights.

🔗 **GitHub Profile:** [Bhuvaneshwari244](https://github.com/Bhuvaneshwari244)

🔗 **Data Analytics & Data Engineering Repository:** [Innomatics Research Labs Internship](https://github.com/Bhuvaneshwari244/Innomatics_Research_Labs_DA_Internship)

---

<p align="center">

⭐ If you find this repository useful, feel free to explore and star it!

**Learn | Analyze | Transform | Build | Improve** 🚀

#DataAnalytics #DataEngineering #Python #SQL #PowerBI #Databricks #PySpark #ApacheSpark #InnomaticsResearchLabs

</p>
