import sqlite3

conn = sqlite3.connect("pokemon.db")
cur = conn.cursor()

cur.executescript("""
CREATE TABLE IF NOT EXISTS pokedex (
    id TEXT PRIMARY KEY,
    name TEXT,
    types TEXT,
    hp INTEGER,
    atk INTEGER,
    def INTEGER,
    spa INTEGER,
    spd INTEGER,
    spe INTEGER,
    abilities TEXT,
    heightm REAL,
    weightkg REAL
);

CREATE TABLE IF NOT EXISTS moves (
    id TEXT PRIMARY KEY,
    name TEXT,
    type TEXT,
    category TEXT,
    basePower INTEGER,
    accuracy INTEGER,
    pp INTEGER,
    priority INTEGER,
    target TEXT,
    flags TEXT,
    shortDesc TEXT,
    desc TEXT
);

CREATE TABLE IF NOT EXISTS abilities (
    id TEXT PRIMARY KEY,
    name TEXT,
    shortDesc TEXT,
    desc TEXT
);

CREATE TABLE IF NOT EXISTS items (
    id TEXT PRIMARY KEY,
    name TEXT,
    shortDesc TEXT,
    desc TEXT
);

CREATE TABLE IF NOT EXISTS types (
    id TEXT PRIMARY KEY,
    name TEXT
);

CREATE TABLE IF NOT EXISTS learnsets (
    species_id TEXT,
    move_id TEXT,
    FOREIGN KEY (species_id) REFERENCES pokedex(id),
    FOREIGN KEY (move_id) REFERENCES moves(id)
);
""")

conn.commit()
conn.close()
