import json

with open("showdown_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print("Moves:", len(data["moves"]))
print("Pokedex:", len(data["pokedex"]))
print("Abilities:", len(data["abilities"]))
print("Items:", len(data["items"]))
print("Types:", len(data["types"]))
