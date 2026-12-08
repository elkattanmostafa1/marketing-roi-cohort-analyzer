import argparse
import sys
import pandas as pd

def main():
    parser = argparse.ArgumentParser(description="Marketing ROI & Cohort Retention Analyzer")
    parser.add_argument("--input", type=str, default="sample_marketing_data.csv", help="Path to input CSV")
    parser.add_argument("--output", type=str, default="cohort_report.csv", help="Path to save cohort matrix")
    args = parser.parse_args()

    try:
        df = pd.read_csv(args.input)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        sys.exit(1)

    df.columns = [c.strip().lower() for c in df.columns]
    required = {"customer_id", "order_date", "revenue", "channel", "acquisition_cost"}
    if not required.issubset(set(df.columns)):
        print(f"Error: Missing required columns. Needed: {required}")
        sys.exit(1)

    df["order_date"] = pd.to_datetime(df["order_date"])

    # 1. Channel Profitability Analysis (CAC, LTV, ROAS)
    first_touch = df.sort_values("order_date").groupby("customer_id").first().reset_index()
    customer_ltv = df.groupby("customer_id")["revenue"].sum().reset_index().rename(columns={"revenue": "ltv"})
    cust_summary = pd.merge(first_touch[["customer_id", "channel", "acquisition_cost"]], customer_ltv, on="customer_id")

    channel_perf = cust_summary.groupby("channel").agg(
        Customers=("customer_id", "count"),
        Total_Spend=("acquisition_cost", "sum"),
        Total_Revenue=("ltv", "sum"),
        CAC=("acquisition_cost", "mean"),
        Avg_LTV=("ltv", "mean")
    ).reset_index()

    channel_perf["LTV_to_CAC"] = (channel_perf["Avg_LTV"] / channel_perf["CAC"].replace(0, float("nan"))).round(2)
    channel_perf["ROAS"] = (channel_perf["Total_Revenue"] / channel_perf["Total_Spend"].replace(0, float("nan"))).round(2)
    channel_perf = channel_perf.round(2)

    print("=== CHANNEL PROFITABILITY (CAC, LTV, ROAS) ===")
    print(channel_perf.to_string(index=False))

    # 2. Monthly Cohort Retention Matrix
    df["order_month"] = df["order_date"].dt.to_period("M")
    df["cohort_month"] = df.groupby("customer_id")["order_date"].transform("min").dt.to_period("M")
    df["cohort_index"] = (df["order_month"] - df["cohort_month"]).apply(lambda x: x.n)

    cohort_data = df.groupby(["cohort_month", "cohort_index"])["customer_id"].nunique().reset_index()
    cohort_counts = cohort_data.pivot(index="cohort_month", columns="cohort_index", values="customer_id")
    cohort_sizes = cohort_counts.iloc[:, 0]
    retention_matrix = cohort_counts.divide(cohort_sizes, axis=0).mul(100).round(1)
    retention_matrix.columns = [f"Month_{col}" for col in retention_matrix.columns]

    retention_matrix.to_csv(args.output)
    print(f"\n=== MONTHLY COHORT RETENTION (%) ===")
    print(retention_matrix.fillna(0).to_string())
    print(f"\nCohort retention matrix saved to {args.output}")

if __name__ == "__main__":
    main()
