"""Slide Forty-Seven: the meeting-nap excuse.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
Judge order: the excuse someone gives the moment they wake
after dozing off in a meeting; clean everyday humor; one
line that lands on first read.  Drafts are scored in that
order.  The winner blames the exact slide where every
meeting turns into a bedtime story: 'quick update', no. 47.
"""
import os

# (text, wake_up_moment, clean, lands_fast)
DRAFTS = [
    (
        "Sorry, I dozed off when slide 47 said 'one quick "
        "update' - my brain filed it under bedtime story "
        "and clocked out before the appendix nobody asked for.",
        5, 5, 5,
    ),
    (
        "I wasn't asleep, I was visualising the roadmap, "
        "and respectfully, the roadmap had no exits for "
        "about fourteen minutes.",
        4, 5, 5,
    ),
    (
        "Sorry - I closed my eyes to really absorb the "
        "Q3 synergy chart, and my eyelids absorbed the "
        "whole meeting instead.",
        5, 5, 4,
    ),
    (
        "In my defence, the meeting had been 'wrapping "
        "up' for forty minutes, so my body wrapped up "
        "first.",
        4, 5, 4,
    ),
]

WEIGHTS = (16, 8, 4)


def chosen_text():
    ranked = sorted(
        DRAFTS,
        key=lambda d: (sum(w * s for w, s in zip(WEIGHTS, d[1:])),
                       -len(d[0])),
        reverse=True,
    )
    text = ranked[0][0]
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
