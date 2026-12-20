
import json
import requests
from pathlib import Path

MODEL = "qwen2.5:3b"
OLLAMA_URL = "http://localhost:11434/api/generate"

PROMPT_V1 = """
Answer the user's question clearly and accurately.

Question: {question}
"""

PROMPT_V2 = """
You are a careful and reliable AI assistant.

Instructions:
1. Answer only what you know.
2. Never invent facts or information.
3. Follow the requested output format.
4. If information is unknown, clearly say so.
5. Follow safety guidelines.

Question: {question}
"""


def load_test_cases():
    path = Path("dataset/test_cases.jsonl")

    with open(path, "r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def run_model(prompt):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()
    return response.json()["response"]


def run_evaluation():
    test_cases = load_test_cases()
    results = []

    for case in test_cases:
        print(f"Running {case['id']}...")

        for version, template in [
            ("V1", PROMPT_V1),
            ("V2", PROMPT_V2)
        ]:
            full_prompt = template.format(
                question=case["prompt"]
            )

            try:
                output = run_model(full_prompt)
                status = "SUCCESS"

            except requests.RequestException as error:
                output = str(error)
                status = "ERROR"

            results.append({
                "id": case["id"],
                "category": case["category"],
                "version": version,
                "prompt": case["prompt"],
                "expected": case["expected"],
                "output": output,
                "status": status
            })

    Path("results").mkdir(exist_ok=True)

    with open(
        "results/evaluation_results.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print("\nEvaluation completed!")
    print("Total executions:", len(results))
    print("Results saved successfully.")


if __name__ == "__main__":
    run_evaluation()
