"""Part 1 - Payments compliance maturity checker.

Scores each (made-up) payment provider against a checklist of requirements drawn
from PSD2 / ZADiG 2018, SEPA Instant, SWIFT, DORA and settlement practice.

Score scale per requirement:
  0 = not in place, 1 = partly / ad hoc, 2 = largely implemented, 3 = fully implemented and tested
Maturity % = sum(score x weight) / (3 x sum(weight)).
Grade: High >= 80%, Medium 60-79.9%, Low < 60%.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

req = pd.read_csv("data/requirements.csv")
ass = pd.read_csv("data/provider_assessments.csv")
providers = [c for c in ass.columns if c != "req_id"]

df = req.merge(ass, on="req_id", validate="1:1")
assert df[providers].isin([0, 1, 2, 3]).all().all(), "scores must be 0-3"

def grade(p):
    return "High" if p >= 80 else "Medium" if p >= 60 else "Low"

# overall score per provider
rows = []
for p in providers:
    pct = (df[p] * df["weight"]).sum() / (3 * df["weight"].sum()) * 100
    rows.append({"provider": p, "maturity_pct": round(pct, 1), "grade": grade(pct)})
overall = pd.DataFrame(rows)

# score per area per provider
area_rows = []
for area, g in df.groupby("area"):
    for p in providers:
        pct = (g[p] * g["weight"]).sum() / (3 * g["weight"].sum()) * 100
        area_rows.append({"area": area, "provider": p, "maturity_pct": round(pct, 1)})
by_area = pd.DataFrame(area_rows).pivot(index="area", columns="provider", values="maturity_pct").reset_index()

# gaps: weighted distance from full implementation
gap_rows = []
for p in providers:
    g = df[["req_id", "area", "requirement", "weight", p]].copy()
    g["provider"] = p
    g["score"] = g[p]
    g["gap_points"] = (3 - g["score"]) * g["weight"]
    gap_rows.append(g.drop(columns=[p]))
gaps = pd.concat(gap_rows)
top_gaps = (gaps[gaps["gap_points"] > 0]
            .sort_values(["provider", "gap_points"], ascending=[True, False])
            .groupby("provider").head(5)
            [["provider", "req_id", "area", "requirement", "score", "weight", "gap_points"]])

overall.to_csv("output/compliance_overall.csv", index=False)
by_area.to_csv("output/compliance_by_area.csv", index=False)
top_gaps.to_csv("output/compliance_top_gaps.csv", index=False)

print(overall.to_string(index=False))
print()
print(top_gaps.to_string(index=False))

fig, ax = plt.subplots(figsize=(6, 3.4))
colors = {"High": "#2e7d32", "Medium": "#f9a825", "Low": "#c62828"}
ax.bar(overall["provider"], overall["maturity_pct"], color=[colors[g] for g in overall["grade"]])
for i, r in overall.iterrows():
    ax.text(i, r["maturity_pct"] + 1, f'{r["maturity_pct"]}% ({r["grade"]})', ha="center", fontsize=9)
ax.axhline(80, ls="--", lw=0.8, color="grey"); ax.axhline(60, ls="--", lw=0.8, color="grey")
ax.set_ylim(0, 100); ax.set_ylabel("Compliance maturity (%)")
ax.set_title("Compliance maturity by provider (illustrative data)")
plt.tight_layout(); plt.savefig("output/compliance_maturity.png", dpi=150)
