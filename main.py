# One-line resignation letter from an alarm clock.
import pathlib

LINE = (
    "Please accept this as my two-week notice, effective 6:30 AM Monday, "
    "though I expect you will defer my departure in nine-minute increments "
    "until 7:15 AM."
)

print(LINE)
pathlib.Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
