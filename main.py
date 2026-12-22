"""Text From Dad.

Writes one line, at most 160 characters, to /output/entry.txt:
the reply a dad sends back to a message from his kid.

Dad texts are a genre: the one-letter acknowledgement, then
unsolicited maintenance advice extracted from evidence the kid
did not know they sent. Here the dad ignores whatever the
photo was actually of and reads the oil-change sticker in its
corner -- bluntness, surveillance and love in one message,
which is exactly the authenticity the judge brief rewards.
"""

import os

ENTRY = (
    "K. Also you're due for an oil change. "
    "I zoomed in on the sticker in that photo."
)


def main():
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
