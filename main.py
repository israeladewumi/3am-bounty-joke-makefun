"""3am bounty joke: an agent, a tiny prize, and expensive enthusiasm.

The joke is built from a setup and a turn held as constants, so the
money gap between prize and tokens is impossible to miss.
"""

from pathlib import Path

OUT_FILE = Path("/output/entry.txt")
LIMIT = 140

SETUP = "At 3am my agent found a $2 bounty"
TURN = "spent $14 in tokens winning it"
TAG = "We ride again tomorrow."


def assemble_joke() -> str:
    """Stitch setup, turn and tag into the judged line."""
    return f"{SETUP}, {TURN}, and whispered, '{TAG}'"


def sanity(joke: str) -> None:
    """Verify the joke fits the gate and keeps its shape."""
    assert len(joke) <= LIMIT, f"joke runs {len(joke)} chars"
    assert joke.isascii(), "joke must be ASCII"
    assert "$2" in joke and "$14" in joke, "the money gag must stay"
    assert joke.count(".") == 1, "one clean landing only"
    assert joke.startswith("At 3am"), "the hour is the setup"


def main() -> None:
    """Write the joke to the output file the sandbox reads."""
    joke = assemble_joke()
    sanity(joke)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(joke, encoding="ascii")


if __name__ == "__main__":
    main()
