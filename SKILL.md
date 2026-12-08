---
name: marketing-roi-cohort-analyzer
description: Calculates CAC, LTV, LTV:CAC ratio, ROAS by acquisition channel, and builds a Monthly Cohort Retention Matrix from customer transaction and ad spend CSV data.
---

# Marketing ROI & Cohort Retention Analyzer

This skill evaluates marketing channel profitability and customer retention using Python. It computes **Customer Acquisition Cost (CAC)**, **Customer Lifetime Value (LTV)**, **LTV:CAC Ratio**, **ROAS**, and generates a **Monthly Cohort Retention Matrix**.

## Prerequisites
Install required dependencies:
```bash
pip install -r requirements.txt
```

## How to Run
Execute the analysis script on a CSV file containing customer transactions and acquisition channels (or run on the included benchmark dataset `sample_marketing_data.csv`):
```bash
python roi_cohort.py --input sample_marketing_data.csv --output cohort_report.csv
```

## Input Format
The CSV file should include the following columns:
- `customer_id`: Unique customer identifier
- `order_date`: Transaction date (`YYYY-MM-DD`)
- `revenue`: Order revenue amount
- `channel`: Acquisition channel (e.g., `Facebook`, `Google`, `TikTok`, `Organic`)
- `acquisition_cost`: Marketing spend attributed to acquiring that customer (0 for Organic)

## Output & Executive Summary
The script prints channel profitability metrics (`CAC`, `Avg LTV`, `LTV:CAC`, `ROAS`) and saves the Monthly Cohort Retention table to `cohort_report.csv`. After execution, summarize:
1. Which marketing channels are profitable (`LTV:CAC >= 3.0`) and should be scaled.
2. Which channels are burning budget (`ROAS < 1.0`) and should be paused.
3. Key customer retention drop-off trends across monthly cohorts.
