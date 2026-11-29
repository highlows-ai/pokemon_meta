import argparse
from .engine import (
    legal_moves,
    is_move_legal,
    illegal_moves,
    provenance
)

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("pokemon")

    parser.add_argument(
        "--move",
        help="Check legality of a specific move"
    )

    parser.add_argument(
        "--provenance",
        help="Show legality provenance for a move"
    )

    parser.add_argument(
        "--check",
        nargs="+",
        help="Check legality of a list of moves"
    )

    parser.add_argument(
        "--gen",
        type=int,
        required=True,
        help="Specify generation"
    )

    args = parser.parse_args()

    pokemon = args.pokemon
    gen = args.gen

    # Provenance Inspector
    if args.provenance:
        info = provenance(
            pokemon,
            args.provenance,
            gen
        )

        print(f"Pokemon: {info['pokemon']}")
        print(f"Move: {info['move']}")
        print(f"Generation: {info['generation']}")
        print(f"Legal: {info['legal']}")
        print(f"Source: {info['source']}")
        print(f"Table: {info['table']}")
        print(f"Rule: {info['rule']}")
        return

    # Single move legality
    if args.move:
        legal = is_move_legal(
            pokemon,
            args.move,
            gen
        )

        print(
            f"{pokemon} / {args.move}: "
            f"{'LEGAL' if legal else 'ILLEGAL'}"
        )
        return

    # Multiple move legality
    if args.check:
        illegals = illegal_moves(
            pokemon,
            args.check,
            gen
        )

        if illegals:
            print("Illegal:", illegals)
        else:
            print("All moves legal")

        return

    # Default: list all legal moves
    moves = legal_moves(
        pokemon,
        gen
    )

    for move, source in moves:
        print(f"{move} ({source})")


if __name__ == "__main__":
    main()
