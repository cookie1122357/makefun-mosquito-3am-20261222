import os

# v1 draft: pillow/autograph gag; names time, place and bite spot.
LINE = "3:04 a.m., by your pillow: that bite on your wrist is my autograph."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
