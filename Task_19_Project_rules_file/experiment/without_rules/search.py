import json
import os

def search_notes(db_path, keyword):
    if not os.path.exists(db_path):
        return []
    with open(db_path, "r") as f:
        notes = json.load(f)
    results = []
    for n in notes:
        if keyword.lower() in n["title"].lower() or keyword.lower() in n["body"].lower():
            results.append(n)
    print("Found", len(results), "matches")
    return results
