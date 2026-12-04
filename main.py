"""Write the one-line apology entry to /output/entry.txt (or MAKEFUN_OUTPUT_DIR)."""
import os
import pathlib

line = "I'm sorry — I was 100% certain the checkout bug was the button's color, so I changed it twice; your customers still can't pay, but they fail in a much nicer shade of blue."
output_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
