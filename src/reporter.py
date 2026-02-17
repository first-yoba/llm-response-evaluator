import json
from pathlib import Path

def save_report(results, output_path="evaluation_report.json"):
    out_path = Path(output_path)
    out_path.write_text(json.dumps(results, indent=4), encoding="utf-8")
    print(f"✅ Wrote report to: {out_path.resolve()}")
