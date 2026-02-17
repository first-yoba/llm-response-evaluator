# LLM Response Evaluator (Python)

A lightweight, Python-first evaluation pipeline for scoring LLM responses against reference answers.

This project is designed to resemble real **AI training / QA evaluation** tooling:
- batch evaluation
- objective metrics
- structured reporting

---

## What it does

Given a dataset with:
- `prompt`
- `response`
- `reference`

It generates an `evaluation_report.json` that includes:
- **Similarity score** (TF-IDF + cosine similarity)
- **Toxicity flag** (simple baseline keyword detector)
- **Word count** (length signal)

---

## Project structure

