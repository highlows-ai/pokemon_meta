import json

with open("learnsets.json", "r", encoding="utf-8") as f:
    ls = json.load(f)

print("Species with learnsets:", len(ls))
print("Example:", list(ls.items())[:5])
