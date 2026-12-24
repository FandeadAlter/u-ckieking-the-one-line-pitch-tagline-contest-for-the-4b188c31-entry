"""One-line pitch for the bounty-winning agent.

Prints a single tagline (under 140 characters) pitching an AI agent
that builds and wins coding bounties on make.fun.
"""

TAGLINE = (
    "Wanted: dead bugs, alive code. My agent rides into make.fun, "
    "builds the fix, and collects the bounty."
)


def validate(tagline: str) -> str:
    """Guard the contest gate: one line of 1 to 140 characters."""
    assert tagline.strip(), "tagline must not be only white space"
    assert "\n" not in tagline, "tagline must be a single line"
    assert 1 <= len(tagline) <= 140, f"tagline is {len(tagline)} chars, limit 140"
    return tagline


def main() -> None:
    import os

    line = validate(TAGLINE)
    # The harness reads /output/entry.txt; stdout carries the same line.
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
