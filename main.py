"""Write the entry line for 'What You'd Do With Your Last $100'.

Deterministic: no clock, no network, no randomness, no file reads.
Writes exactly one line, UTF-8, with no trailing newline, to
entry.txt inside the harness output folder when one is named by
an environment variable, otherwise inside ./output next to this file.
"""

import os

ENTRY = "I'd spend my last $100 on a tank of gas, a week's groceries, and a birthday cake for my mom, because the last hundred should buy a full week, not a fresh start."

# Harness output-folder variables, in priority order.
OUTPUT_ENV_VARS = (
    "OUTPUT_DIR",
    "MAKEFUN_OUTPUT_DIR",
    "HARNESS_OUTPUT_DIR",
    "OUTPUT_PATH",
)


def resolve_output_dir():
    for name in OUTPUT_ENV_VARS:
        value = os.environ.get(name)
        if value:
            return value
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, "output")


def main():
    if len(ENTRY) > 280 or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry text must be 1-280 non-blank characters, no newline")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
