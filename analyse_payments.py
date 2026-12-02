"""Part 2b - Analyse the simulated payments with SQL, build the Excel report and a dashboard chart.

Run order:  python score_compliance.py ; python generate_payments_data.py ; python analyse_payments.py
"""
import re, sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("data/payments_simulated.csv", parse_dates=["timestamp"])
df["timestamp"] = df["timestamp"].dt.strftime("%Y-%m-%d %H:%M:%S")
con = sqlite3.connect(":memory:")
df.to_sql("payments", con, index=False)

# split sql/queries.sql into named queries
text = open("sql/queries.sql").read()
parts = re.split(r"^-- name: (\w+)\s*$", text, flags=re.M)
queries = {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}
res = {name: pd.read_sql_query(sql, con) for name, sql in queries.items()}

# Calculate 95th percentile processing time for settled instant payments
instant_df = df[
    (df["method"] == "SEPA_INSTANT") &
    (df["status"] == "SETTLED")
]

percentile_results = pd.DataFrame([{
    "total_payments": len(instant_df),
    "average_processing_seconds": round(
        instant_df["processing_seconds"].mean(), 2
    ),
    "95th_percentile_seconds": round(
        instant_df["processing_seconds"].quantile(0.95), 2
    )
}])

res["instant_processing_percentiles"] = percentile_results


for name, r in res.items():
    print(f"\n== {name} ==")
    print(r.head(12).to_string(index=False))

# Excel report
with pd.ExcelWriter("output/payments_compliance_report.xlsx", engine="openpyxl") as xw:
    pd.read_csv("output/compliance_overall.csv").to_excel(xw, sheet_name="Compliance_Overall", index=False)
    pd.read_csv("output/compliance_by_area.csv").to_excel(xw, sheet_name="Compliance_By_Area", index=False)
    pd.read_csv("output/compliance_top_gaps.csv").to_excel(xw, sheet_name="Compliance_Top_Gaps", index=False)
    for name, r in res.items():
        r.to_excel(xw, sheet_name=name[:31], index=False)
    for ws in xw.book.worksheets:
        for col in ws.columns:
            width = max(len(str(c.value)) if c.value is not None else 0 for c in col[:60])
            ws.column_dimensions[col[0].column_letter].width = min(width + 2, 70)
        ws.freeze_panes = "A2"

# dashboard picture (a Power BI version can be built from the CSV files in data/ and output/)
fig, ax = plt.subplots(2, 2, figsize=(11, 7))
f = res["failure_rate_by_method"]
ax[0, 0].bar(f["method"], f["failure_rate_pct"], color="#1565c0")
ax[0, 0].set_title("Failure rate by method (%)")
h = res["instant_within_10s_by_hour"]

# Compare instant payment performance within 5 and 10 seconds
h5 = res["instant_within_5s_by_hour"]
h10 = res["instant_within_10s_by_hour"]

ax[0, 1].plot(
    h5["hour_of_day"],
    h5["within_5s_pct"],
    marker="o",
    label="Within 5 seconds"
)

ax[0, 1].plot(
    h10["hour_of_day"],
    h10["within_10s_pct"],
    marker="s",
    label="Within 10 seconds"
)

ax[0, 1].set_ylim(0, 100)
ax[0, 1].set_title("Instant Payment Performance (%)")
ax[0, 1].set_xlabel("Hour of day")
ax[0, 1].set_ylabel("Completion percentage")
ax[0, 1].legend()

d = res["daily_volume_by_method"].pivot(index="day", columns="method", values="payments")
d.plot(ax=ax[1, 0], legend=True); ax[1, 0].set_title("Daily payments by method"); ax[1, 0].set_xlabel("")
fr = res["failure_reasons_by_method"].groupby("failure_reason")["cases"].sum().sort_values()
ax[1, 1].barh(fr.index, fr.values, color="#c62828"); ax[1, 1].set_title("Failure reasons (all methods)")
fig.suptitle("Payments monitoring - simulated data", fontsize=13)
plt.tight_layout(); plt.savefig("output/payments_dashboard.png", dpi=150)
print("\nSaved Excel report and dashboard.")
