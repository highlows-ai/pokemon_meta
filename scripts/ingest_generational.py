import json
import sqlite3
import os
import sys

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "db", "pokemon.db")

def load_showdown_json(path):
    with open(path, "r") as f:
        return json.load(f)

def insert_move(conn, table, pokemon, move):
    conn.execute(f"INSERT INTO {table} (pokemon_id, move_id) VALUES (?, ?)", (pokemon, move))

def ingest_pokemon(pokemon, data):
    conn = sqlite3.connect(DB_PATH)

    for gen, gen_data in data.items():
        g = f"g{gen}"

        for move in gen_data.get("level", []):
            insert_move(conn, f"learnsets_{g}_level", pokemon, move)

        for move in gen_data.get("egg", []):
            insert_move(conn, f"learnsets_{g}_egg", pokemon, move)

        for move in gen_data.get("tm", []):
            insert_move(conn, f"learnsets_{g}_tm", pokemon, move)

        for move in gen_data.get("tutor", []):
            insert_move(conn, f"learnsets_{g}_tutor", pokemon, move)

        for move in gen_data.get("event", []):
            insert_move(conn, f"learnsets_{g}_event", pokemon, move)

        for move in gen_data.get("transfer", []):
            insert_move(conn, f"learnsets_{g}_transfer", pokemon, move)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    pokemon = sys.argv[1]
    json_path = sys.argv[2]
    data = load_showdown_json(json_path)
    ingest_pokemon(pokemon, data)
