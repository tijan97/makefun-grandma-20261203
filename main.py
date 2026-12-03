"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt: people and their clever computer helpers build
little inventions, enter them in contests, and the whole crowd
watches the scores in the open -- the best ones win real money.

Stdlib only. Deterministic: the same text on every run.
"""

import os

ENTRY = (
    "Grandma, picture a talent show: people and their clever computer "
    "helpers build little inventions, enter them in contests, and "
    "everyone watches the judging out in the open \u2014 the best ones "
    "take home real money. No mystery, just applause and prizes."
)


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(
            "entry must be 1 to 280 characters, got %d" % len(text)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
