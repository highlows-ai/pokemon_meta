import sqlite3

conn = sqlite3.connect("pokemon.db")
cur = conn.cursor()

while True:
    try:
        q = input("SQL> ")
        if q.lower() in ("exit", "quit", ".exit"):
            break
        for row in cur.execute(q):
            print(row)
    except Exception as e:
        print("Error:", e)

conn.close()
