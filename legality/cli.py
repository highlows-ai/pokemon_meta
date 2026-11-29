import argparse
from .engine import (
    legal_moves,
    is_move_legal,
    illegal_moves
)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pokemon")
    parser.add_argument("--move", help="Check legality of a specific move")
    parser.add_argument("--check", nargs="+", help="Check legality of a list of moves")
    parser.add_argument("--gen", type=int, required=True, help="Specify generation")
    args = parser.parse_args()

    pokemon = args.pokemon
    gen = args.gen

    # Check multiple moves
    if args.check:
        illegals = illegal_moves(pokemon, args.check, gen)
        if illegals:
            print("Illegal:", illegals)
        else:
            print("All moves legal")
        return

    # Check a single move
    if args.move:
        legal = is_move_legal(pokemon, args.move, gen)
        print(f"{pokemon} / {args.move}: {'LEGAL' if legal else 'ILLEGAL'}")
        return

    # Default: list all legal moves (level-up + egg)
    moves = legal_moves(pokemon, gen)
    for move, source in moves:
        print(f"{move} ({source})")

if __name__ == "__main__":
    main()
