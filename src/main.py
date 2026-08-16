import csv
import json
from pathlib import Path
from statistics import mean
DATA = Path(__file__).resolve().parents[1] / "data" / "sample.csv"
def analyze(path=DATA):
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    values = [float(row["value"]) for row in rows]
    avg = mean(values) if values else 0.0
    return {"project": 'warehouse-picking-analyzer', "workflow": 'compare records and explain the largest drivers for warehouse pick path and batch planning.', "rows": len(rows), "total": round(sum(values), 2), "average": round(avg, 2), "above_average": [r["label"] for r in rows if float(r["value"]) >= avg], "output": 'ranked analysis report'}
if __name__ == "__main__": print(json.dumps(analyze(), indent=2, ensure_ascii=False))
