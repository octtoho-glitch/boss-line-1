#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — one-line entry.

Joke mechanics:
- A specific, recognisable moment instead of generic boss rage:
  your plan forwarded to the client with your name deleted.
- The boss's own euphemism, 'teamwork', is quoted back as evidence.
- The turn weaponises that word: if it was teamwork, the whole team
  can resign together — the punishment fits the stolen credit.
- 'Congratulations' keeps the tone icily polite, the way an unsent
  message would be savoured before it is deleted.
The line is 124 characters, inside the 200-character gate.
No profanity: restraint is what makes an unsent line feel dangerous.
"""

import os
from pathlib import Path

LINE = (
    "You forwarded my plan to the client with my name deleted and "
    "called it 'teamwork' \u2014 congratulations, the team just resigned."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
