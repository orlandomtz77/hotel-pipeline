# Hotel Bookings Pipeline

## Overview

This project is an end-to-end Data Engineering pipeline designed to process hotel booking data and make it available for analytical reporting.

The pipeline extracts raw booking data from CSV files, transforms it using Python and Pandas, loads it into a PostgreSQL data warehouse, and models it using dbt for analytics.

The final output is a clean, structured dataset ready for dashboards and business insights such as revenue, reservations, and cancellations.

---

## Architecture

Raw CSV → Python (ETL) → PostgreSQL (Data Warehouse) → dbt (Transformations) → Reporting

---

## Tech Stack

* **Python** – Data extraction, transformation, and loading
* **Pandas** – Data cleaning and manipulation
* **PostgreSQL** – Data warehouse
* **psycopg2** – Database connection and bulk inserts
* **dbt (Data Build Tool)** – Data modeling and transformations
* **SQL** – Analytical queries
* **Power BI / Reporting Layer** – Data visualization

---

## Project Structure

```
project-root/
│
├── data/
│   ├── raw/
│   │   └── hotel_bookings.csv
│   └── processed/
│       └── hotel_booking_clean.csv
│
├── ingestion/
│   └── ingest.py
│
├── transformation/
│   └── transform.py
│
├── warehouse/
│   └── load.py
│
├── reporting/
│   └── dashboard.png
│
├── hotel_dbt/
│   ├── models/
│   │   └── hotel/
│   │       ├── stg_bookings.sql
│   │       ├── fct_bookings.sql
│   │       ├── rpt_bookings_summary.sql
│   │       └── schema.yml
│   │  
│   ├── logs/
│   ├── target/
│   └── dbt_project.yml
│
├── logs/
│   └── dbt.log
│
└── README.md
```

---

## Data Flow

### 1. Extract

* Raw booking data is loaded from:
  `data/raw/hotel_bookings.csv`

### 2. Transform

* Data is cleaned and enriched using Pandas
* Data types are standardized
* New fields are calculated (e.g., nights, revenue per guest)
* Output is saved in:
  `data/processed/hotel_booking_clean.csv`

### 3. Load

* Clean data is inserted into PostgreSQL
* Bulk inserts are performed using `execute_values` for performance

### 4. Model (dbt)

* Data is transformed into analytical layers:

  * Staging
  * Fact
  * Reporting

### 5. Report

* Final datasets are consumed by dashboards for business insights

---

## dbt Models

### stg_bookings

* Cleans raw data
* Standardizes column names and data types
* Prepares data for downstream models

### fct_bookings

* Core fact table at booking level
* Contains:

  * Revenue
  * Nights
  * Guest-level metrics
* Serves as the main source for analysis

### rpt_bookings_summary

* Aggregated reporting model
* Includes:

  * Total reservations
  * Total revenue
  * Average nights
  * Cancellation metrics

---

## Dashboard

The reporting layer provides insights such as:

* Total revenue
* Number of reservations
* Average stay duration
* Cancellation rate
* Revenue by hotel and room type

Dashboard file:
![Dashboard](reporting/dashboard.png)

---

## How to Run

### 1. Install dependencies

```bash
pip install pandas psycopg2-binary dbt-postgres
```

### 2. Run ingestion

```bash
python ingestion/ingest.py
```

### 3. Run transformation

```bash
python transformation/transform.py
```

### 4. Load data into PostgreSQL

```bash
python warehouse/load.py
```

### 5. Run dbt models

```bash
cd hotel_dbt
dbt run
```

### 6. Run tests (optional)

```bash
dbt test
```

---

## Future Improvements

* Implement incremental loading (avoid full reloads)
* Add data validation and quality checks
* Introduce orchestration (Airflow / Prefect)
* Containerize the pipeline using Docker
* Add CI/CD for automated execution
* Improve logging and monitoring
* Add data lineage documentation

---

## Key Concepts Demonstrated
* End-to-end ETL pipeline design
* Data cleaning and transformation with Pandas
* Bulk data loading into PostgreSQL
* Data modeling with dbt (staging → fact → reporting)
* Analytical data preparation for BI tools
* Modular and scalable project structure