"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

The clock's defence rests on physical evidence: a fingerprint worn into
its snooze button. After that many mornings of being silenced, it can be
forgiven for believing "shut up" is its name — so today it answered to it
and stayed quiet.

Deterministic, standard library only. Writes LINE plus a newline to
/output/entry.txt, falling back to ./entry.txt when /output is not
writable.
"""

import os

LINE = (
    "You've hit my snooze button so often your fingerprint is worn "
    "into it — forgive me for thinking 'shut up' was my name."
)


def main() -> None:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
