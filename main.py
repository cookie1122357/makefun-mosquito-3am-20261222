import os

# v1 draft: names time (3:04 a.m.), room place (pillow) and bite spot
# (forearm) within 100 chars; signature gag is serviceable but generic.
LINE = "3:04 a.m. by your pillow: the welt on your forearm is my signature."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
