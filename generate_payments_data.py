"""Part 2a - Generate a SIMULATED payments dataset (no real customer data).

30 days of transactions across four payment methods. A few suspicious patterns
(rapid bursts of small instant payments, very large amounts, slow instant payments
during a night maintenance window) are injected on purpose so the analysis has
something to find. Fixed random seed, so results are reproducible.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 20000
start = pd.Timestamp("2026-10-01")

methods = np.array(["CARD", "SEPA_CT", "SEPA_INSTANT", "SWIFT"])
probs = [0.50, 0.25, 0.20, 0.05]
method = rng.choice(methods, size=N, p=probs)

# timestamps: more activity in daytime hours
sec_in_day = rng.choice(86400, size=N, p=None)
hour_weights = np.array([1,1,1,1,1,2,3,5,7,8,8,8,8,8,8,8,8,8,7,6,5,3,2,1], dtype=float)
hours = rng.choice(24, size=N, p=hour_weights / hour_weights.sum())
day = rng.integers(0, 30, size=N)
ts = start + pd.to_timedelta(day, unit="D") + pd.to_timedelta(hours, unit="h") \
     + pd.to_timedelta(rng.integers(0, 3600, size=N), unit="s")

# amounts (EUR)
scale = {"CARD": (3.6, 0.9), "SEPA_CT": (5.3, 1.1), "SEPA_INSTANT": (4.2, 1.0), "SWIFT": (8.0, 1.2)}
amount = np.array([rng.lognormal(*scale[m]) for m in method]).round(2)

# processing time in seconds
proc = np.zeros(N)
for i, m in enumerate(method):
    if m == "CARD":
        proc[i] = rng.gamma(2.0, 0.8)
    elif m == "SEPA_INSTANT":
        proc[i] = rng.gamma(3.0, 1.1)                      # mostly 2-6 s
        if hours[i] in (2, 3) and rng.random() < 0.35:       # night maintenance window
            proc[i] += rng.uniform(8, 20)
    elif m == "SEPA_CT":
        proc[i] = rng.uniform(1800, 86400)                  # 30 min to 1 day
    else:  # SWIFT
        proc[i] = rng.uniform(3600, 172800)                 # 1 hour to 2 days
proc = proc.round(2)

# status and failure reason
fail_p = {"CARD": 0.025, "SEPA_CT": 0.010, "SEPA_INSTANT": 0.030, "SWIFT": 0.020}
failed = np.array([rng.random() < fail_p[m] for m in method])
reasons = np.array(["INSUFFICIENT_FUNDS", "TECHNICAL_ERROR", "SCA_FAILED", "ACCOUNT_CLOSED", "SANCTIONS_HIT"])
reason = np.where(failed, rng.choice(reasons, size=N, p=[0.35, 0.30, 0.20, 0.10, 0.05]), "")
status = np.where(failed, "FAILED", "SETTLED")

customer = rng.integers(1000, 3000, size=N)
country = rng.choice(["AT", "DE", "IT", "FR", "ES", "NL", "IN", "GB"], size=N,
                     p=[0.30, 0.20, 0.10, 0.10, 0.08, 0.08, 0.07, 0.07])

df = pd.DataFrame({
    "txn_id": [f"T{100000+i}" for i in range(N)],
    "timestamp": ts, "customer_id": customer, "method": method, "amount_eur": amount,
    "country": country, "status": status, "failure_reason": reason, "processing_seconds": proc,
})

# injected pattern 1: burst of small instant payments from 4 accounts
extra = []
for k, cust in enumerate([9001, 9002, 9003, 9004]):
    t0 = start + pd.Timedelta(days=int(rng.integers(5, 25)), hours=int(rng.integers(0, 24)))
    for j in range(14):
        extra.append({"txn_id": f"B{k}{j:02d}", "timestamp": t0 + pd.Timedelta(seconds=40 * j),
                      "customer_id": cust, "method": "SEPA_INSTANT", "amount_eur": round(float(rng.uniform(40, 95)), 2),
                      "country": "AT", "status": "SETTLED", "failure_reason": "",
                      "processing_seconds": round(float(rng.uniform(2, 6)), 2)})
# injected pattern 2: a few very large payments
for k in range(5):
    extra.append({"txn_id": f"L{k:03d}", "timestamp": start + pd.Timedelta(days=int(rng.integers(0, 30)), hours=int(rng.integers(8, 18))),
                  "customer_id": int(rng.integers(1000, 3000)), "method": "SEPA_INSTANT",
                  "amount_eur": round(float(rng.uniform(150000, 400000)), 2), "country": "AT",
                  "status": "SETTLED", "failure_reason": "", "processing_seconds": round(float(rng.uniform(2, 6)), 2)})

df = pd.concat([df, pd.DataFrame(extra)], ignore_index=True).sort_values("timestamp")
df.to_csv("data/payments_simulated.csv", index=False)
print(len(df), "rows written")
print(df["method"].value_counts())
