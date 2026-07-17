# Purchase-to-Pay Event Log Analysis

This project analyzes a real purchase-to-pay event log from the BPI Challenge 2019 dataset hosted by 4TU Research Data.

The analysis uses Python, PM4Py, PostgreSQL, SQLAlchemy, pandas, and SQL.

## Project Goals

The project answers three questions:

1. What is the average cycle time per vendor?
2. Which process step is reworked most often?
3. How many cases breach a 30-day SLA?

## Dataset

Dataset: BPI Challenge 2019  
Source: 4TU Research Data

The original XES event log contains:

- 1,595,923 events
- 251,734 purchase-order-item cases
- 42 activity types

The case identifier was created by combining:

```text
Purchasing Document + Item