import json
import sqlite3
import os

# Paths
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "db", "pokemon.db")
JSON_PATH = os.path.join(os.path.dirname(__file__), "..", "data_json", "learnsets.json")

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

	# Insert moves + learnset entries
	for move_id, sources in data.get("learnset", {}).items():
		cur.execute(
			"INSERT OR IGNORE INTO moves (id, name) VALUES (?, ?)",
			(move_id, move_id)
		)

		for source in sources:
			cur.execute(
				"INSERT INTO learnsets (pokemon_id, move_id, source) VALUES (?, ?, ?)",
				(mon_id, move_id, source)
			)

# Commit + close
conn.commit()
conn.close()

print("✓ learnsets ingested into SQLite.")
