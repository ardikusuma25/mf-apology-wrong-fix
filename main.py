"""Write the one-line apology entry to /output/entry.txt (or MAKEFUN_OUTPUT_DIR)."""
import os
import pathlib

LINE = "I'm sorry — I was 100% certain the checkout bug was the button's color, so I changed it twice; your customers still can't pay, but they fail in a much nicer shade of blue."


def write_entry():
    output_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    write_entry()
