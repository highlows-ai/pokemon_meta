import requests
import csv

BASE_URL = "https://pokeapi.co/api/v2"

def get_pokemon_ids():
    url = f"{BASE_URL}/pokemon?limit=2000"
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()
    ids = []
    for entry in data["results"]:
        id_str = entry["url"].rstrip("/").split("/")[-1]
        ids.append(int(id_str))
    return ids

def get_pokemon_data(poke_id):
    p_url = f"{BASE_URL}/pokemon/{poke_id}"
    s_url = f"{BASE_URL}/pokemon-species/{poke_id}"

    p_resp = requests.get(p_url)
    p_resp.raise_for_status()
    pokemon = p_resp.json()

    s_resp = requests.get(s_url)
    s_resp.raise_for_status()
    species = s_resp.json()

    types = [t["type"]["name"] for t in pokemon["types"]]
    type1 = types[0] if len(types) > 0 else None
    type2 = types[1] if len(types) > 1 else None

    abilities = [a["ability"]["name"] for a in pokemon["abilities"]]
    ability1 = abilities[0] if len(abilities) > 0 else None
    ability2 = abilities[1] if len(abilities) > 1 else None
    hidden_ability = None
    for a in pokemon["abilities"]:
        if a["is_hidden"]:
            hidden_ability = a["ability"]["name"]

    stats_map = {s["stat"]["name"]: s["base_stat"] for s in pokemon["stats"]}

    row = {
        "id": pokemon["id"],
        "name": pokemon["name"],
        "generation": species["generation"]["name"],
        "type1": type1,
        "type2": type2,
        "ability1": ability1,
        "ability2": ability2,
        "hidden_ability": hidden_ability,
        "hp": stats_map.get("hp"),
        "atk": stats_map.get("attack"),
        "def": stats_map.get("defense"),
        "spa": stats_map.get("special-attack"),
        "spd": stats_map.get("special-defense"),
        "spe": stats_map.get("speed"),
    }
    return row

def main():
    ids = get_pokemon_ids()
    with open("pokemon.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "id","name","generation","type1","type2",
            "ability1","ability2","hidden_ability",
            "hp","atk","def","spa","spd","spe"
        ])
        writer.writeheader()
        for poke_id in ids:
            try:
                print(f"Fetching {poke_id}...")
                row = get_pokemon_data(poke_id)
                writer.writerow(row)
            except requests.exceptions.HTTPError:
                print(f"Skipping {poke_id} (no species data)")
                continue

if __name__ == "__main__":
    main()
