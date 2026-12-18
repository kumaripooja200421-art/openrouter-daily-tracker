import csv
from datetime import datetime, timezone
import requests

url = "https://openrouter.ai/api/v1/models"
resp = requests.get(url, timeout=30)
resp.raise_for_status()
models = resp.json().get("data", [])

today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
out_path = "openrouter_models_history.csv"

# Read existing keys so re-runs on the same day don't duplicate
seen = set()
try:
    with open(out_path, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            seen.add((row["snapshot_date"], row["id"]))
except FileNotFoundError:
    pass

rows_to_add = []
for m in models:
    model_id = m.get("id", "")
    if (today, model_id) in seen:
        continue
    pricing = m.get("pricing") or {}
    rows_to_add.append({
        "snapshot_date": today,
        "id": model_id,
        "name": m.get("name", ""),
        "context_length": m.get("context_length", ""),
        "prompt_price": pricing.get("prompt", ""),
        "completion_price": pricing.get("completion", ""),
    })

file_exists = False
try:
    with open(out_path, "r", encoding="utf-8"):
        file_exists = True
except FileNotFoundError:
    pass

import os
os.makedirs("data", exist_ok=True)
with open(out_path, "a", newline="", encoding="utf-8") as f:
    fieldnames = ["snapshot_date", "id", "name", "context_length", "prompt_price", "completion_price"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    if not file_exists:
        writer.writeheader()
    writer.writerows(rows_to_add)

print(f"Added {len(rows_to_add)} rows for {today}")
