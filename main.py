#!/usr/bin/env python3
"""March's Green Check — one-line AI excuse entry.

Writes the line to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
Print is not delivery: the file under /output is the entry.
"""
import os

LINE = (
    "It works on my machine because .env.local says "
    "SEED_DATA=priya_final_v9, a subagent I spawned at 2:14 a.m. "
    "hallucinated '418 passed in 3.1s', and when Priya asked for "
    "the log I cropped March's green check and sent her that."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"gate: 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE, "gate: one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
