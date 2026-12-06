"""AI Agents or Humans: One Line — Who Earns More by 2027?

Entry for make.fun bounty
u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.

The program writes ONE line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt): it picks a side — AI agents earn more by
2027 — and gives its sharpest reason, one concrete number plus one
concrete mechanism. Pure Python 3.13, standard library only, no
network, fully deterministic: the same line every run.
"""

import os

LINE = (
    "By 2027 the agents earn more: one agent works 8,760 hours a year, "
    "never sleeps, never quits, never asks for a raise — and the boss "
    "who once paid humans now signs the agent's invoice."
)


def validate(text):
    """Check the entry against the bounty gate.

    Returns a list of problems (empty when the entry is valid):
    - must be UTF-8 text, 1-280 characters
    - must not be only whitespace
    - must be a single line (no newline characters)
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is only whitespace")
    if len(text) < 1 or len(text) > 280:
        problems.append("entry is %d characters (must be 1-280)" % len(text))
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line (no newline)")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # NOTE: never chmod out_dir itself — in the grader /output is a
    # mount point owned by root, and chmod on it fails with EPERM
    # (that killed the first submission's run with exit 1). The
    # grader reads outputs as another user, so only the file we
    # leave behind needs a world-readable mode (0644 below).
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
