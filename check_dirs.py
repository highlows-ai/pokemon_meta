import os

base = os.getcwd()
print("Current working directory:", base)

print("\nContents of working directory:")
for item in os.listdir(base):
    print(" -", item)

showdown_path = os.path.join(base, "showdown")
print("\nChecking showdown folder:", showdown_path)

if os.path.exists(showdown_path):
    print("showdown folder exists. Contents:")
    for item in os.listdir(showdown_path):
        print("   -", item)
else:
    print("showdown folder DOES NOT exist.")
