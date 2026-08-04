import json
import sqlite3
import os

# Paths
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "db", "pokemon.db")
JSON_PATH = os.path.join(os.path.dirname(__file__), "..", "data_json", "learnsets.json")

def parse_source(code: str) -> str:
    if code == "M":
        return "tm"
    if code == "T":
        return "tutor"
    if code == "S":
        return "event"
    if code == "E":
        return "egg"
    if code == "L":
        return "level"
    if code == "D":
        return "dreamworld"
    if code == "V":
        return "vc"
    if code == "R":  # TRs use "TR", tag[1] = "R"
        return "tr"
    return "special"

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Load JSON
with open(JSON_PATH, "r", encoding="utf-8") as f:
    learnsets = json.load(f)

# Insert data
for mon_id, data in learnsets.items():
    # Insert Pokémon
    cur.execute(
        "INSERT OR IGNORE INTO pokemon (id, name) VALUES (?, ?)",
        (mon_id, mon_id)
    )

    learnset = data.get("learnset", {})

    for move_name, entries in learnset.items():
        # Insert move
        cur.execute(
            "INSERT OR IGNORE INTO moves (id, name) VALUES (?, ?)",
            (move_name, move_name)
        )

        for entry in entries:
            tag = entry              # e.g. "8M", "7T", "3S1"
            generation = int(tag[0]) # extract generation

            source_code = tag[1]     # M, T, S, E, etc.
            source = parse_source(source_code)

            cur.execute(
                "INSERT INTO learnsets (pokemon_id, move_id, source, generation) VALUES (?, ?, ?, ?)",
                (mon_id, move_name, source, generation)
            )

# Commit + close
conn.commit()
conn.close()

print("✓ learnsets ingested into SQLite.")
