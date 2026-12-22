import os

ENTRY = (
    "At 3 a.m. in my bedroom, a mosquito chose my left ankle "
    "like it had reserved it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
