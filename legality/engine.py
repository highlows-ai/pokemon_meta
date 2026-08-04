import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "pokemon.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def get_pokemon_id(conn, name: str) -> int | None:
    cur = conn.cursor()
    cur.execute("SELECT id FROM pokemon WHERE name = ?", (name,))
    row = cur.fetchone()
    return row[0] if row else None

def get_move_id(conn, name: str) -> int | None:
    cur = conn.cursor()
    cur.execute("SELECT id FROM moves WHERE name = ?", (name,))
    row = cur.fetchone()
    return row[0] if row else None

def legal_moves(conn, pokemon_name: str, gen: int | None = None):
    pid = get_pokemon_id(conn, pokemon_name)
    if pid is None:
        return []

    cur = conn.cursor()

    if gen is None:
        cur.execute("""
            SELECT m.name, l.source, l.generation
            FROM learnsets l
            JOIN moves m ON l.move_id = m.id
            WHERE l.pokemon_id = ?
            ORDER BY m.name
        """, (pid,))
    else:
        cur.execute("""
            SELECT m.name, l.source, l.generation
            FROM learnsets l
            JOIN moves m ON l.move_id = m.id
            WHERE l.pokemon_id = ? AND l.generation = ?
            ORDER BY m.name
        """, (pid, gen))

    return cur.fetchall()

def is_move_legal(conn, pokemon_name: str, move_name: str, gen: int | None = None) -> bool:
    if gen is None:
        gen = 9

    if direct_move_legal(conn, pokemon_name, move_name, gen):
        return True

    return is_move_transfer_legal(conn, pokemon_name, move_name, gen)

def direct_move_legal(conn, pokemon_name: str, move_name: str, gen: int) -> bool:
    pid = get_pokemon_id(conn, pokemon_name)
    mid = get_move_id(conn, move_name)
    if pid is None or mid is None:
        return False

    cur = conn.cursor()
    cur.execute("""
        SELECT 1
        FROM learnsets
        WHERE pokemon_id = ? AND move_id = ? AND generation = ?
        LIMIT 1
    """, (pid, mid, gen))
    return cur.fetchone() is not None

def sources_for_move(conn, pokemon_name: str, move_name: str, gen: int | None = None):
    pid = get_pokemon_id(conn, pokemon_name)
    mid = get_move_id(conn, move_name)
    if pid is None or mid is None:
        return []

    cur = conn.cursor()

    if gen is None:
        cur.execute("""
            SELECT source, generation
            FROM learnsets
            WHERE pokemon_id = ? AND move_id = ?
            ORDER BY generation
        """, (pid, mid))
    else:
        cur.execute("""
            SELECT source, generation
            FROM learnsets
            WHERE pokemon_id = ? AND move_id = ? AND generation = ?
            ORDER BY generation
        """, (pid, mid, gen))

    return cur.fetchall()

def illegal_moves(conn, pokemon_name: str, moves: list[str], gen: int | None = None):
    return [
        move for move in moves
        if not is_move_legal(conn, pokemon_name, move, gen)
    ]

TRANSFERABLE_SOURCES = {
    "tm": True,
    "tutor": True,
    "egg": True,
    "event": True,
    "level": True,
    "dreamworld": True,
    "vc": True,
    "tr": False,
    "special": False,
}

def can_transfer(conn, from_gen: int, to_gen: int) -> bool:
    cur = conn.cursor()
    cur.execute("""
        SELECT allowed
        FROM transfers
        WHERE from_gen = ? AND to_gen = ?
    """, (from_gen, to_gen))
    row = cur.fetchone()
    return bool(row[0]) if row else False

def is_move_transfer_legal(conn, pokemon_name: str, move_name: str, target_gen: int) -> bool:
    pid = get_pokemon_id(conn, pokemon_name)
    mid = get_move_id(conn, move_name)
    if pid is None or mid is None:
        return False

    cur = conn.cursor()
    cur.execute("""
        SELECT source, generation
        FROM learnsets
        WHERE pokemon_id = ? AND move_id = ?
    """, (pid, mid))

    rows = cur.fetchall()

    for source, gen in rows:
        if not TRANSFERABLE_SOURCES.get(source, False):
            continue

        if can_transfer(conn, gen, target_gen):
            return True

    return False
