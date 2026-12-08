#!/usr/bin/env python3
"""Write the AI Shorts formula entry to /output/entry.txt.

Deterministic, no network, no reads outside this repo, no secrets.
"""

import os

ENTRY = (
    "HOOK 0-2s:06:00 alarm,$0\u2192$12.40;'AI farmed as I slept;3:30 broke it.'"
    "CAP:w/w,Anton,yel $/t,low3rd,\u22642w/ln."
    "RET:0-2 hook,3-8 alarm/bal,9-18 2:00 swap,3:30 fail,5:00 retry,"
    "19-24 loss,25-30 bal+Tmrw gas?"
    "TOOL:GPT,11Labs Adam.7,CapCut.2s,9:16,cut/bt."
    "SER:same alarm,yellow $/ep,Q\u2192next ep"
)


def main():
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
