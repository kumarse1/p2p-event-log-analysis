# Purchase-to-Pay Event Log Analysis

This project analyzes a real purchase-to-pay event log from the BPI Challenge 2019 dataset hosted by 4TU Research Data.

The analysis uses Python, PM4Py, PostgreSQL, SQLAlchemy, pandas, and SQL.

## Project Goals

The project answers three questions:

1. What is the average cycle time per vendor?
2. Which process step is reworked most often?
3. How many cases breach a 30-day SLA?

## Dataset

**Dataset:** BPI Challenge 2019  
**Source:** 4TU Research Data

The original XES event log contains:

- 1,595,923 events
- 251,734 purchase-order-item cases
- 42 activity types

The case identifier was created by combining:

```text
Purchasing Document + Item

Example:

2000000000-00001

The original XES file is not included in this repository because it is approximately 729 MB.

Technologies Used
Python
PostgreSQL
SQL
PM4Py
pandas
SQLAlchemy
psycopg2
python-dotenv
Database Table

The cleaned event log was stored in PostgreSQL in a table named:

p2p_events

The main columns are:

case_id
purchasing_document
item
vendor
activity
event_timestamp
Analysis Results
Average Cycle Time per Vendor

Cycle time was calculated as:

last event timestamp - first event timestamp

Some vendors had extremely high average cycle times because they had only a small number of cases.

Examples:

Vendor	Total Cases	Average Cycle Time
vendorID_1442	3	2211 days
vendorID_0052	4	1792 days
vendorID_0307	4	1670 days

A second view filtered vendors to those with at least 20 cases.

Among those vendors, vendorID_0670 had:

118 cases
approximately 1118 days average cycle time
Most Reworked Step

A step was considered reworked when the same activity occurred more than once within the same case.

The activity with the highest total number of repeated events was:

Record Service Entry Sheet

Results:

4,149 cases with rework
159,371 extra repeated events

The activity repeated across the largest number of individual cases was:

Record Goods Receipt

Results:

12,678 cases with rework
79,618 extra repeated events
SLA Breaches

For this project, an SLA breach was defined as a case taking more than 30 days.

This is an analysis assumption and is not an official SLA provided with the dataset.

Results:

Metric	Value
Total cases	251,734
SLA breaches	194,745
Breach percentage	77.36%
Project Structure
p2p-event-log-analysis/
├── results/
│   ├── average_cycle_time.csv
│   ├── most_reworked_step.csv
│   └── sla_breaches.csv
├── sql/
│   ├── average_cycle_time.sql
│   ├── most_reworked_step.sql
│   └── sla_breaches.sql
├── check_columns.py
├── confirm_case_id.py
├── inspect_xes.py
├── load_data.py
├── requirements.txt
├── run_analysis.py
├── test_connection.py
└── README.md
Setup

Create a PostgreSQL database named:

p2p_analysis

Create a .env file in the project folder:

DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/p2p_analysis

Install the required Python packages:

pip install -r requirements.txt
How to Run

Test the PostgreSQL connection:

python test_connection.py

Inspect the XES event log:

python inspect_xes.py

Load the event log into PostgreSQL:

python load_data.py

Run the SQL analyses and export the CSV files:

python run_analysis.py
Security and File Size

The following files are excluded from GitHub:

.env
.xes files
.zip files
Python cache files

The PostgreSQL password and the large source dataset are not stored in this repository.