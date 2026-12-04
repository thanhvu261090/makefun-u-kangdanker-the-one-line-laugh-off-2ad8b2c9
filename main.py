import os

# One funny line: a smart fridge on strike. Keep it a single line, well under 200 chars.
ENTRY = "My smart fridge went on strike — it refuses to chill until I stop opening it just to stare at the light like it's a TV."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
