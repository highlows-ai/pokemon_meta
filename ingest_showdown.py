import json
import csv
import subprocess
import os

def load_js_object(path, export_name):
    # Use Node to require the JS module and print ONLY the named export
    node_script = (
        f"const m=require('{path}'); "
        f"console.log(JSON.stringify(m.{export_name}));"
    )

    result = subprocess.run(
        ["node", "-e", node_script],
        capture_output=True,
        text=True
    )

    if result.stderr:
        print("Node stderr:", result.stderr)

    return json.loads(result.stdout)

def write_moves(data):
    with open("moves.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id","name","type","category","power","accuracy","pp","priority"])

        for move_id, move in data.items():
            writer.writerow([
                move_id,
                move.get("name"),
                move.get("type"),
                move.get("category"),
                move.get("basePower"),
                move.get("accuracy"),
                move.get("pp"),
                move.get("priority"),
            ])

def write_learnsets(data):
    with open("learnsets.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["pokemon","move","method","level"])

        for mon, entry in data.items():
            learnset = entry.get("learnset", {})
            for move, methods in learnset.items():
                for code in methods:
                    method = code[1]
                    level = code[2:] if method == "L" else None
                    writer.writerow([mon, move, method, level])

def main():
    print("Loading moves.js...")
    moves = load_js_object("showdown/moves.js", "Moves")
    print("Loaded moves:", len(moves))

    print("Loading learnsets.js...")
    learnsets = load_js_object("showdown/learnsets.js", "Learnsets")
    print("Loaded learnsets:", len(learnsets))

    print("Writing CSVs...")
    write_moves(moves)
    write_learnsets(learnsets)
    print("Done.")

if __name__ == "__main__":
    main()
