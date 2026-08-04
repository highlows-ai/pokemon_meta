import argparse
from .engine import (
    get_connection,
    legal_moves,
    is_move_legal,
    sources_for_move,
    illegal_moves
)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pokemon")
    parser.add_argument("--move", help="Check legality of a specific move")
    parser.add_argument("--sources", action="store_true", help="Show sources for a move")
    parser.add_argument("--check", nargs="+", help="Check legality of a list of moves")
    parser.add_argument("--gen", type=int, help="Specify generation")
    args = parser.parse_args()

    conn = get_connection()

    if args.check:
        illegals = illegal_moves(conn, args.pokemon, args.check)
        print("Illegal:", illegals if illegals else "All moves legal")

    elif args.move and args.sources:
        print(sources_for_move(conn, args.pokemon, args.move, args.gen))

    elif args.move:
        legal = is_move_legal(conn, args.pokemon, args.move, args.gen)
        print(f"{args.pokemon} / {args.move}: {'LEGAL' if legal else 'ILLEGAL'}")

    else:
        for name, source, generation in legal_moves(conn, args.pokemon, args.gen):
            print(f"{name} ({source}, Gen {generation})")

    conn.close()

if __name__ == "__main__":
    main()
