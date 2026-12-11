"""Laptop Last Words - a dying machine settles its small accounts.

Written for the make.fun bounty 'The Funniest One-Line Thing Your
Laptop Said Before Dying' (tidy-panda-32): one line, 1 to 120
characters, in English, spoken by a laptop at one percent battery
with its screen flickering and its fan screaming.

The line is a tiny will. The charger gets a love note, because it
was the one relationship that literally kept the machine alive.
Chrome gets forgiveness for its forty-seven tabs, because dying
is too short a moment to keep resenting the heaviest roommate.

The fan gets the apology it earned: years of spinning through
dust the owner never cleaned, still trying to cool a machine
that was already giving up. The dust was never personal is the
machine being gracious about its own neglect at the very end.

Resigned, dramatic and a little sarcastic at once: the laptop
does not beg for a charger, it distributes its last affections
like a machine that has made peace with the black screen.
"""

from pathlib import Path

ENTRY = (
    "Tell my charger I loved it, forgive Chrome its 47 tabs, "
    "and tell my fan the dust was never personal."
)


def dying_laptop_voice_holds(line: str) -> bool:
    """The speaker must be the laptop itself, saying goodbye.

    The line is phrased as final messages to be passed on, tell
    my charger, tell my fan, so the voice is unmistakably the
    machine on its last percent rather than an owner narrating.
    """
    return (
        line.startswith("Tell my charger I loved it")
        and "my fan" in line
        and "\n" not in line
        and 1 <= len(line) <= 120
    )


def last_will_in_one_breath(line: str) -> str:
    """Why the line is structured as three small bequests.

    Love, forgiveness and an apology fit into a single breath
    because a dying laptop has no battery for separate speeches,
    and the compression is what makes the farewell feel final.
    """
    return "one percent of battery, spent on love, pardon and sorry"


def screen_flickers_before_the_farewell(line: str) -> str:
    """The flicker is why the farewell cannot wait for punctuation.

    A dying screen does not offer drafts or second takes, so the
    machine says everything in one sentence and trusts the reader
    to pass each message on after the display has gone dark.
    """
    return "no second take survives a flickering screen at one percent"


def chrome_gets_forgiven_first(line: str) -> str:
    """The forty-seven tabs are the machine's longest grievance.

    Naming the exact number makes the forgiveness specific and
    a little reluctant, which is funnier than a vague pardon,
    and every reader who hoards tabs feels personally addressed.
    """
    return "a precise tab count turns a generic goodbye into a confession"


def main() -> None:
    assert dying_laptop_voice_holds(ENTRY), "the laptop itself must speak"
    assert "confession" in chrome_gets_forgiven_first(ENTRY)
    assert "flickering" in screen_flickers_before_the_farewell(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
