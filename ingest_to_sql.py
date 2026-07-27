import json
import sqlite3

# Connect to database
conn = sqlite3.connect("pokemon.db")
cur = conn.cursor()

# Load JSON files
with open("showdown_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open("learnsets.json", "r", encoding="utf-8") as f:
    learnsets = json.load(f)

# Insert pokedex
for pid, p in data["pokedex"].items():
    cur.execute("""
        INSERT INTO pokedex VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        pid,
        p.get("name"),
        ",".join(p.get("types", [])),
        p.get("baseStats", {}).get("hp"),
        p.get("baseStats", {}).get("atk"),
        p.get("baseStats", {}).get("def"),
        p.get("baseStats", {}).get("spa"),
        p.get("baseStats", {}).get("spd"),
        p.get("baseStats", {}).get("spe"),
        ",".join(p.get("abilities", {}).values()),
        p.get("heightm"),
        p.get("weightkg"),
    ))

# Insert moves
for mid, m in data["moves"].items():
    cur.execute("""
        INSERT INTO moves VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        mid,
        m.get("name"),
        m.get("type"),
        m.get("category"),
        m.get("basePower"),
        m.get("accuracy"),
        m.get("pp"),
        m.get("priority"),
        m.get("target"),
        ",".join(m.get("flags", {}).keys()),
        m.get("shortDesc"),
        m.get("desc"),
    ))

# Insert abilities
for aid, a in data["abilities"].items():
    cur.execute("""
        INSERT INTO abilities VALUES (?, ?, ?, ?)
    """, (
        aid,
        a.get("name"),
        a.get("shortDesc"),
        a.get("desc"),
    ))

# Insert items
for iid, it in data["items"].items():
    cur.execute("""
        INSERT INTO items VALUES (?, ?, ?, ?)
    """, (
        iid,
        it.get("name"),
        it.get("shortDesc"),
        it.get("desc"),
    ))

# Insert types
for tid, t in data["types"].items():
    cur.execute("""
        INSERT INTO types VALUES (?, ?)
    """, (
        tid,
        t.get("name"),
    ))

# Insert learnsets
for species_id, moves in learnsets.items():
    for move_id in moves:
        cur.execute("""
            INSERT INTO learnsets VALUES (?, ?)
        """, (species_id, move_id))

conn.commit()
conn.close()
