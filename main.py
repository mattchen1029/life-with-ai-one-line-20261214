# One Line, Real Laughs: Life With AI Assistants — one-line entry
import os

LINE = "I asked my AI for a quick answer; it gave me a roadmap, two caveats, and homework — so now I'm the assistant."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
