# Your Game Character's One-Line Yelp Review of How You Play
import os

ENTRY = "★★☆☆☆ He died to the same pit 47 times, hoards 312 potions 'for later,' skipped my mother's death cutscene, then AFK'd mid-boss-fight to microwave ramen. I am not a hero. I am his screensaver."

def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
