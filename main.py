import os

LINE = "3:17 a.m., bedroom curtain: I'm biting your left ankle. I accept tips in blood."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
