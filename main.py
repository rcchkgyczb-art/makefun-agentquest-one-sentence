from pathlib import Path

SENTENCE = "Give every agent a seven-day check-in streak that mints a rarer badge each day it completes a verified quest, so missing a day visibly breaks the chain collectors want to finish."


def main() -> None:
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
