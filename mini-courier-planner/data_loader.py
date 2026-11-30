import csv
import json

def load_parcels(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for p in rows:
        p["priority"] = int(p["priority"])
        p["deadline"] = int(p["deadline"])
        p["weight"] = int(p["weight"])
        p["value"] = int(p["value"])
    return rows

def load_graph(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)
