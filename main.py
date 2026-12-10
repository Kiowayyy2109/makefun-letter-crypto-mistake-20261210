#!/usr/bin/env python3
"""A short letter to a friend after their first crypto mistake.

Prints the letter (kept under the competition's 700-character cap).
"""

LETTER = """Hey,

I know that sick, quiet feeling after you hit send and realised it was
wrong — like everyone else got a manual you somehow missed. They didn't.
I made my version of that mistake too, then sat refreshing the balance as
if staring at it could undo it.

Here's the one thing I'd keep: never make a second decision just to fix
the shame of the first. That's how a small loss becomes a bigger one.
Sleep on it. Write down what happened while it's still honest. Next time,
send a tiny test first and wait, even if it feels silly.

You're not behind, and this doesn't make you careless forever. It makes
you someone who has started. I'm here — we'll go slower together.

— Me"""


def main() -> None:
    # Competition cap: the whole letter must stay within 700 characters.
    assert len(LETTER) <= 700, f"letter is {len(LETTER)} characters, over the 700 cap"
    print(LETTER)


if __name__ == "__main__":
    main()
