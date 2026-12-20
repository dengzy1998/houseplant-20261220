#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

The plant watched its owner measure the drought, say it out loud,
and choose tea instead. That was April. It has made its peace.
Stdlib only; writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os
import pathlib

# 120 characters: the measurement, the tea, and the months since April
# are the whole grievance; the last sentence is the plant giving up.
LINE = (
    "You bought a moisture meter, stuck it in, read 'dry' out loud, "
    "and went to make tea. That was April. I've made my peace."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
