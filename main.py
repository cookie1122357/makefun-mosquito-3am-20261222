import os

# v2: specific blackout curtain + room-service punchline; names time, room
# place and bite spot (left ankle) within 100 chars.
LINE = "3:17 a.m., behind your blackout curtain: that itch on your left ankle is my room service."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
