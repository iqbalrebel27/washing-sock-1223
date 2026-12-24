#!/usr/bin/env python3
"""A Tiny Black Veil — one-line washing machine excuse.

Writes exactly one first-person line (<=160 chars) to entry.txt.
Standard library only. The machine confesses to swallowing Grandma
Rosa's church sock in the towel boil; its twin now mourns at bingo.
"""
import os

LINE = (
    "I swallowed Grandma Rosa's church sock during the 90-degree towel "
    "boil; she has knitted its twin a tiny black veil and wears both "
    "to bingo."
)


def output_paths():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join("output", "entry.txt")
    yield "entry.txt"


def main():
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 160"
    last_error = None
    for path in output_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            print(f"wrote {path} ({len(LINE)} chars)")
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry.txt anywhere: {last_error}")


if __name__ == "__main__":
    main()
