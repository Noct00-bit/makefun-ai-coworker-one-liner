"""AI Coworker One-Liner Sprint entry.

Writes the entry's single funny line to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The line
stages an AI coworker doing what it does to every human moment:
turning it into a task list. A eulogy becomes action items, and
grief itself gets an assignee and a deadline, with the punchline
landing on the due date at the very end.
"""

import os

LINE = (
    "My AI coworker turned Dad's eulogy into action items "
    "and assigned me 'grieve by Friday.'"
)


def validate(line: str) -> str:
    """Return ``line`` if it passes the entry gate, else raise.

    The gate accepts UTF-8 text of 1 to 120 characters, not only
    white space, and the bounty asks for one line, so guard both
    invariants here: a future edit that breaks either one fails
    loudly at build time instead of producing an invalid entry.
    Leading or trailing white space is rejected too, so the line
    the judge reads is exactly the line written above.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} characters, gate is 1-120")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one line with no padding")
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(LINE) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
