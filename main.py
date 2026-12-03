"""Write one brutally honest, slightly unpopular truth to /output/entry.txt."""

import os

SENTENCE = "Most meetings exist so nobody has to decide."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
