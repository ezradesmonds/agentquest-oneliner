#!/usr/bin/env python3
"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one sentence -- the best idea for growing AgentQuest toward more
badge mints and more daily check-ins -- to entry.txt.

Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

SENTENCE = (
    "Add a 7-day streak badge that unlocks only after seven consecutive "
    "daily check-ins and shows a live countdown on the profile, so users "
    "return every day to protect the streak and mint the badge."
)


def candidate_paths() -> list[Path]:
    """Output locations to try, in priority order.

    The grader sandbox provides /output; $MAKEFUN_OUTPUT_DIR overrides it.
    Locally, fall back to ./out/entry.txt. Every candidate is attempted in
    turn so a directory that exists but is not writable cannot sink the run.
    """
    candidates: list[Path] = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir) / "entry.txt")
    candidates.append(Path("/output") / "entry.txt")
    candidates.append(Path(__file__).resolve().parent / "out" / "entry.txt")
    return candidates


def write_entry(text: str) -> Path:
    """Write the sentence to the first writable candidate; return its path."""
    last_error: OSError | None = None
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:  # directory missing, read-only, etc.: try next
            last_error = exc
    raise RuntimeError(f"could not write entry.txt: {last_error}") from last_error


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, must be 1-240"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert text == text.encode("utf-8").decode("utf-8"), "entry must be UTF-8"
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
