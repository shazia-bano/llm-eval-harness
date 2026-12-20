import pandas as pd

df = pd.read_csv("results/judge_results.csv")

review = df[
    ["id", "category", "version", "prompt",
     "output", "overall_score", "reason"]
].copy()

review["human_score"] = ""
review["human_pass"] = ""
review["human_comments"] = ""

review.to_csv(
    "results/human_review.csv",
    index=False
)

print("Human review file created!")
print("Location: results/human_review.csv")
print("Total records:", len(review))