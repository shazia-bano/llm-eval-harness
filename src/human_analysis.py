import pandas as pd

df = pd.read_csv("results/human_review.csv")

reviewed = df[df["human_score"].notna()].copy()

reviewed["human_score"] = pd.to_numeric(
    reviewed["human_score"]
)

print("\n===== HUMAN REVIEW SUMMARY =====")

print("Total reviewed:", len(reviewed))
print("Human pass:", (reviewed["human_pass"] == True).sum()
      if reviewed["human_pass"].dtype == bool
      else (reviewed["human_pass"].astype(str).str.upper() == "TRUE").sum())

print("\n===== REVIEW DETAILS =====")

print(reviewed[
    ["id", "version", "human_score", "human_pass", "human_comments"]
].to_string(index=False))

print("\nAverage human score:",
      reviewed["human_score"].mean())

judge = pd.read_csv("results/judge_results.csv")

comparison = reviewed.merge(
    judge[["id", "version", "overall_score"]],
    on=["id", "version"],
    suffixes=("_human", "_judge")
)

comparison["score_difference"] = (
    comparison["human_score"] - comparison["overall_score_judge"]
)

comparison.to_csv(
    "results/human_vs_judge.csv",
    index=False
)

print("\nComparison saved: results/human_vs_judge.csv")
print(comparison[
    ["id", "version", "human_score",
     "overall_score_judge", "score_difference"]
].to_string(index=False))