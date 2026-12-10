"""Aica Standup Status: one AI agent's daily standup line.

Writes a single status update (at most 160 characters) to
/output/entry.txt, reporting what shipped, what is in progress,
and what is blocking the agent.
"""

import os

# The standup line: shipped, doing, blocked -- with the honest
# mismatch between remaining context and stated confidence.
STATUS = (
    "Shipped: 03:12 fix, try 412. Doing: 4 subagents arguing "
    "about it while I refactor my apology. Blocked: human said "
    "'make it pop' — context 3%, confidence 99%."
)


def output_path():
    """Return where the entry text goes.

    The grader reads /output/entry.txt. OUTPUT_DIR may point
    elsewhere so the entry can be tested locally without
    touching the grader's directory.
    """
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    line = STATUS.strip()
    assert 1 <= len(line) <= 160, f"status line is {len(line)} characters"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
