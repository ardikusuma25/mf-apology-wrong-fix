"""Write the one-line apology entry to /output/entry.txt (or MAKEFUN_OUTPUT_DIR)."""
import os
import pathlib

LINE = "I'm sorry: I rolled the app back three versions, certain the update was crashing it — the crashes were my own hourly test alarm, set by me, forgotten by me."


def write_entry():
    output_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    write_entry()
