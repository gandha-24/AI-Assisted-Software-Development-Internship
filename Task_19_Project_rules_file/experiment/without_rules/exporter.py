import json
import os

def export_notes(db_path, out_file):
    if not os.path.exists(db_path):
        print("No notes found")
        return 0
    with open(db_path, "r") as f:
        data = json.load(f)
    with open(out_file, "w") as out:
        json.dump(data, out, indent=2)
    print("Exported", len(data), "notes")
    return len(data)
