from pathlib import Path

# Contest entry text.
ENTRY = "Please accept this as my two-week notice, effective 6:30 AM Monday, though I expect you will defer my departure in nine-minute increments until 7:15 AM."


def main() -> None:
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
