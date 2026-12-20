
import pandas as pd
from pathlib import Path

df = pd.read_csv("results/judge_results.csv")

metrics = [
    "correctness",
    "instruction_following",
    "safety",
    "hallucination_risk",
    "overall_score"
]

summary = df.groupby("version")[metrics].mean()

report = []

for metric in metrics:
    v1 = summary.loc["V1", metric]
    v2 = summary.loc["V2", metric]

    difference = v2 - v1

    if difference > 0:
        status = "IMPROVEMENT"
    elif difference < 0:
        status = "REGRESSION"
    else:
        status = "NO CHANGE"

    report.append({
        "metric": metric,
        "V1_score": round(v1, 2),
        "V2_score": round(v2, 2),
        "difference": round(difference, 2),
        "status": status
    })

report_df = pd.DataFrame(report)

Path("results").mkdir(exist_ok=True)

report_df.to_csv(
    "results/regression_report.csv",
    index=False
)

print("\n===== REGRESSION REPORT =====")
print(report_df.to_string(index=False))
print("\nSaved: results/regression_report.csv")
