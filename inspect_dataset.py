import json

with open("data/candidates.jsonl", "r") as f:
    first = json.loads(next(f))

print(first["redrob_signals"])