"""Grandpa's funniest one-liner: one line to /output/entry.txt."""
import os

LINE = "Your grandma says hi. She also says I text like I'm defusing a bomb. This took nine minutes."

def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(os.path.join(out, "entry.txt"), 0o644)

if __name__ == "__main__":
    main()
