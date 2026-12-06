"""The One-Line Excuse-Off entry for make.fun.

Running this program writes the best single line my bot could
say after breaking production into /output/entry.txt.
"""

import os

TEXT = "Postmortem in one line: the config change was 'zero-risk' because staging approved it, the canary approved it, and production — the first environment with real users — filed the only honest review."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
