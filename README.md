# 📊 Marketing ROI & Cohort Retention Analyzer

[![Agensi.io Skill](https://shields.io)](https://agensi.io)
[![Python](https://shields.io)](https://python.org)
[![License: MIT](https://shields.io)](https://opensource.org)

An automated Python & AI Agent analytics tool designed to evaluate **marketing channel profitability** and **customer retention**. Built for data analysts, growth marketers, and e-commerce teams to make data-driven budget allocation decisions in seconds.

---

## 🚀 Key Features

* **Channel Profitability Metrics:** Automatically calculates **Customer Acquisition Cost (CAC)**, **Customer Lifetime Value (LTV)**, **LTV:CAC Ratio**, and **Return on Ad Spend (ROAS)** across acquisition channels (Google, Facebook, TikTok, Organic, etc.).
* **Monthly Cohort Retention Matrix:** Generates a month-over-month cohort retention table (`Month_0`, `Month_1`, `Month_2`, ...) to pinpoint customer churn drop-offs.
* **AI Agent Ready (`SKILL.md`):** Packaged as a commercial AI Agent Skill compatible with Claude, Cursor, and MCP workflows to analyze raw transaction CSV files on demand.

---

## 📂 Repository Structure

```text
marketing-roi-cohort-analyzer/
├── SKILL.md                   # AI Agent instructions and workflow definition
├── roi_cohort.py              # Core Python analytics script (CAC, LTV, ROAS, Cohorts)
├── requirements.txt           # Python dependencies (pandas, numpy)
├── sample_marketing_data.csv  # Sample multi-channel transaction dataset
└── README.md                  # Project documentation
```

---

## 🛠️ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com
cd marketing-roi-cohort-analyzer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the analyzer
```bash
python roi_cohort.py --input sample_marketing_data.csv --output cohort_report.csv
```

---

## 📥 Input Data Schema

Your input CSV file should include the following columns:

| Column | Description | Example |
| :--- | :--- | :--- |
| `customer_id` | Unique identifier for each buyer | `C101` |
| `order_date` | Transaction date (`YYYY-MM-DD`) | `2026-09-05` |
| `revenue` | Monetary revenue of the order | `120.00` |
| `channel` | First-touch acquisition channel | `Google` |
| `acquisition_cost` | Ad spend attributed to acquiring the customer (`0` for Organic) | `35.00` |

---

## 📈 Sample Output

### Channel Profitability Summary
```text
channel   Customers  Total_Spend  Total_Revenue    CAC  Avg_LTV  LTV_to_CAC  ROAS
Facebook          2        95.00         250.00  47.50   125.00        2.63  2.63
Google            3       113.00        1250.00  37.67   416.67       11.06 11.06
Organic           1         0.00         550.00   0.00   550.00         NaN   NaN
TikTok            2       130.00         155.00  65.00    77.50        1.19  1.19
```

---

## 👤 Author

**Mostafa Gamal** — Data Analyst & BI Developer (Python | SQL | Power BI)  
* GitHub: [@elkattanmostafa1](https://github.com)
