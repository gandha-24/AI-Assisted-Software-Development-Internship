import json
import os

def add_tag(db_path, note_id, tag):
    try:
        if not os.path.exists(db_path):
            return False
        with open(db_path, "r") as f:
            notes = json.load(f)
        for n in notes:
            if n["note_id"] == note_id:
                tags = n.setdefault("tags", [])
                if tag not in tags:
                    tags.append(tag)
                with open(db_path, "w") as out:
                    json.dump(notes, out, indent=2)
                print("Tagged note", note_id)
                return True
        return False
    except:
        print("Failed to tag note")
        return False
