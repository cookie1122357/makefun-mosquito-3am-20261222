import os

# v2 final: specific blackout curtain + room-service punchline beats v1's
# generic signature; names time (3:17 a.m.), room place (curtain) and bite
# spot (left ankle) within 100 chars.
LINE = "3:17 a.m., behind your blackout curtain: that itch on your left ankle is my room service."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
