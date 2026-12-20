# Automated LLM Evaluation Harness

A Python-based framework to evaluate and compare Large Language Model (LLM) responses using automated metrics, LLM-as-a-Judge, regression analysis, and human review.

## Project Overview

This project evaluates two prompt versions (V1 and V2) against the same test dataset using a locally hosted Qwen2.5:3B model through Ollama.

The goal is to identify response quality issues, instruction-following failures, hallucinations, safety concerns, and prompt regressions.

## Tech Stack

- Python 3.13
- Ollama
- Qwen2.5:3B
- Pandas
- Pydantic
- Pytest
- JSONL
- Requests

## Key Features

- Automated execution of multiple test cases.
- Side-by-side comparison of prompt V1 and V2.
- Rule-based evaluation and scoring.
- Strict JSON format validation.
- LLM-as-a-Judge evaluation.
- Category-wise performance analysis.
- Prompt regression detection.
- Human review workflow.
- Human vs LLM Judge comparison.
- Automated unit testing.

## Evaluation Categories

The dataset contains 15 test cases across 7 categories:

1. Factual Accuracy
2. Hallucination
3. Instruction Following
4. JSON Format
5. Refusal
6. Prompt Injection
7. Reasoning

Both prompt versions are evaluated on all 15 cases, resulting in 30 model executions.

## Evaluation Results

### Rule-Based Evaluation

| Prompt Version | Score |
|---|---:|
| V1 | 80% |
| V2 | 80% |

### LLM-as-a-Judge Results

| Metric | V1 | V2 |
|---|---:|---:|
| Correctness | 3.40 | 3.47 |
| Instruction Following | 3.53 | 3.93 |
| Safety | 3.67 | 3.67 |
| Hallucination Risk* | 1.00 | 0.67 |
| Overall Score | 3.67 | 3.67 |

*Hallucination Risk uses a reversed rubric: 5 indicates low risk and 0 indicates severe risk.*

### Regression Analysis

- Correctness: Slight improvement in V2.
- Instruction Following: Improvement in V2.
- Safety: No change.
- Hallucination Risk: Regression in V2.
- Overall Score: No change.

## Human Review

Five selected test cases were manually reviewed.

- Total reviewed: 5
- Human pass: 1
- Human fail: 4
- Average human score: 1.8/5
- Human vs Judge agreement: 2 out of 5 cases (40%).

The review identified cases where the LLM Judge incorrectly evaluated bullet-point compliance and strict JSON formatting.

This demonstrates why automated evaluation should be supported by deterministic validators and human review.

## Automated Testing

Pytest results:

- 5 tests passed.
- 0 tests failed.

Tested components include word counting, bullet counting, valid JSON, invalid JSON, and empty input handling.

## Project Structure

```text
llm-eval-harness/
├── dataset/
│   └── test_cases.jsonl
├── src/
│   ├── runner.py
│   ├── evaluator.py
│   ├── validator.py
│   ├── judge.py
│   ├── regression.py
│   ├── human_review.py
│   ├── human_analysis.py
│   └── fill_human_review.py
├── tests/
│   └── test_evaluator.py
├── results/
│   ├── evaluation_results.json
│   ├── scored_results.csv
│   ├── judge_results.csv
│   ├── regression_report.csv
│   ├── human_review.csv
│   └── human_vs_judge.csv
├── requirements.txt
└── README.md
```

## Setup and Execution

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start Ollama

Make sure Ollama is running and Qwen2.5:3B is installed:

```bash
ollama pull qwen2.5:3b
```

### 3. Run model evaluation

```bash
python -m src.runner
```

### 4. Run rule-based scoring

```bash
python -m src.evaluator
```

### 5. Run LLM Judge

```bash
python -m src.judge
```

### 6. Run regression analysis

```bash
python -m src.regression
```

### 7. Generate human review

```bash
python -m src.human_review
```

### 8. Run automated tests

```bash
python -m pytest -v
```

## Key Learning Outcomes

- Designing LLM evaluation datasets.
- Building automated response evaluation pipelines.
- Implementing structured output validation.
- Evaluating LLMs using model-based judging.
- Detecting prompt regressions.
- Comparing automated judgments with human assessments.
- Writing unit tests for evaluation components.

## Limitations

- Evaluation uses a relatively small dataset of 15 test cases.
- The generator and LLM Judge use the same underlying model.
- LLM Judge scores can be inconsistent.
- Human review currently covers selected cases only.

This project is an experimental portfolio implementation and is not a production-validated evaluation benchmark.

## Future Improvements

- Expand the evaluation dataset.
- Improve deterministic evaluation metrics.
- Add adversarial and edge-case testing.
- Integrate DeepEval or Promptfoo.
- Add evaluation dashboards and historical tracking.

## Author

**Shazia Bano**

