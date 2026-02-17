import json
from src.evaluator import evaluate_response
from src.reporter import save_report

def main():
    print("✅ Starting evaluator...")

    with open("data/sample_prompts.json", "r", encoding="utf-8") as f:
        dataset = json.load(f)

    print(f"✅ Loaded {len(dataset)} items")

    results = []
    for i, item in enumerate(dataset, start=1):
        result = evaluate_response(
            prompt=item["prompt"],
            response=item["response"],
            reference=item["reference"]
        )
        results.append(result)
        print(f"✅ Scored item {i}")

    save_report(results, "evaluation_report.json")
    print("✅ Done")

if __name__ == "__main__":
    main()
