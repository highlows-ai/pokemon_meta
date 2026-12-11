import sqlite3
import re
from pathlib import Path

DB_PATH = "db/pokemon.db"

POKEDEX_PATH = "pokemon-showdown/data/pokedex.ts"
MOVES_PATH = "pokemon-showdown/data/moves.ts"


def get_connection():
    return sqlite3.connect(DB_PATH)

def extract_bulbasaur():
    lines = Path(POKEDEX_PATH).read_text().splitlines()

    inside = False

    for line in lines:
        if "bulbasaur:" in line:
            inside = True

        if inside and "num:" in line:
            print(line.strip())
            break

def main():
    print("Building reference tables...")

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS pokemon_v3 (
            pokemon_id INTEGER PRIMARY KEY,
            pokemon_name TEXT UNIQUE
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS moves_v3 (
            move_id INTEGER PRIMARY KEY,
            move_name TEXT UNIQUE
        )
    """)

    conn.commit()
    conn.close()

    print("Reference tables verified.")

    extract_bulbasaur()


if __name__ == "__main__":
    main()
