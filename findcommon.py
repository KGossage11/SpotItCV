import json
import csv
from pathlib import Path
from collections import defaultdict

output_filename = "Gossage_Gonzalez_Sanchez.csv"

results = Path("test/results")

with open(output_filename, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["ID", "Class"])

    for entry in results.glob("*.json"):
        name = entry.stem
        preds = json.load(open(entry))["predictions"]

        classconfidence = defaultdict(list)
        for p in preds:
            classconfidence[p["class"]].append(p["confidence"])

        scores = {}
        for cls, confidences in classconfidence.items():
            top2 = sorted(confidences, reverse=True)[:2]
            scores[cls] = sum(top2)

        if scores:
            currentprediction = max(scores, key=scores.get)
        else:
            currentprediction = max(preds, key=lambda p: p["confidence"])["class"]

        writer.writerow([f"{name}.jpg", currentprediction])

