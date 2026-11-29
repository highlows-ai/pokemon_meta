from .db import get_connection

def normalize_move(move):
    return move.lower() .replace("-", "").replace("_", "")

def exists_in_table(table, pokemon, move):
    conn = get_connection()
    cur = conn.cursor()

    normalized_move = normalize_move(move)
    normalized_pokemon = pokemon.lower().strip()

    cur.execute(f"""
        SELECT 1 FROM {table}
        WHERE LOWER(TRIM(pokemon_id)) = ?
          AND REPLACE(REPLACE(TRIM(LOWER(move_id)), '-', ''), '_', '') = ?
        LIMIT 1
    """, (normalized_pokemon, normalized_move))

    row = cur.fetchone()
    conn.close()
    return row is not None

def is_move_legal(pokemon, move, gen):
    """
    Custom meta legality:
    - Level-up moves are legal.
    - Egg moves are legal.
    - All other sources (TM/TR, tutor, event, transfer) are illegal.
    """

    g = f"g{gen}"

    # Level-up moves
    if exists_in_table(f"learnsets_{g}_level", pokemon, move):
        return True

def illegal_moves(pokemon, moves, gen):
    illegals = []
    for move in moves:
        if not is_move_legal(pokemon, move, gen):
            illegals.append(move)
    return illegals

def legal_moves(pokemon, gen):
    conn = get_connection()
    cursor = conn.cursor()

    g = f"g{gen}"

    results = []

    # Level-up moves
    cur.execute(f"SELECT move_id FROM learnsets_{g}_level WHERE pokemon_id = ?", (pokemon,))
    for (move) in cur. fetchall():
        results.append((move, "level"))

    # Egg moves
    cur.execute(f"SELECT move_id FROM learnsets_{g}_egg WHERE pokemon_id = ?", (pokemon,))
    for (move,) in cur.fetchall():
        results.append((move, "egg"))

    conn.close()
    return rows

def provenance(pokemon, move, gen):
    """
    Return detailed legality provenance information.
    """

    g = f"g{gen}"

    source_tables = [
        ("level", f"learnsets_{g}_level"),
        ("egg", f"learnsets_{g}_egg"),
        ("tm", f"learnsets_{g}_tm"),
        ("tutor", f"learnsets_{g}_tutor"),
        ("event", f"learnsets_{g}_event"),
        ("transfer", f"learnsets_{g}_transfer"),
    ]

    for source, table in source_tables:
        if exists_in_table(table, pokemon, move):

            legal = source in ("level", "egg")

            return {
                "pokemon": pokemon,
                "move": move,
                "generation": gen,
                "legal": legal,
                "source": source,
                "table": table,
                "rule": (
                    f"{source} moves are legal in this meta"
                    if legal
                    else f"{source} moves are not legal in this meta"
                )
            }

    return {
        "pokemon": pokemon,
        "move": move,
        "generation": gen,
        "legal": False,
        "source": None,
        "table": None,
        "rule": "Move not found in any generation table"
    }
