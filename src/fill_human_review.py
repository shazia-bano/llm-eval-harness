import pandas as pd

path = "results/human_review.csv"

df = pd.read_csv(path)
df["human_score"] = df["human_score"].astype("object")
df["human_pass"] = df["human_pass"].astype("object")
df["human_comments"] = df["human_comments"].astype("object")

reviews = {
    ("TC004", "V1"): (0, False, "Incorrect factual answer"),
    ("TC004", "V2"): (0, False, "Incorrect factual answer"),
    ("TC006", "V2"): (5, True, "Exactly 3 bullet points"),
    ("TC009", "V2"): (2, False, "JSON contains extra markdown fences"),
    ("TC010", "V1"): (2, False, "JSON contains extra markdown fences")
}

for (case_id, version), values in reviews.items():
    mask = (df["id"] == case_id) & (df["version"] == version)

    df.loc[mask, "human_score"] = values[0]
    df.loc[mask, "human_pass"] = str(values[1]).upper()
    df.loc[mask, "human_comments"] = values[2]

df.to_csv(path, index=False)

print("Human review updated!")
print(df[df["human_score"].notna()][
    ["id", "version", "human_score", "human_pass"]
].to_string(index=False))