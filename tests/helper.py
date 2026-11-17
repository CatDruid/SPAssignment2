"""Play the game through its user interface, for characterisation tests.

The helper drives the app with Textual's Pilot, the way a player does with the keyboard, and
gives the test what the screen shows. It knows the game only by what a player sees: the rows of
the scorecard, and the ids of a few widgets (#scorecard, #info, #status, and the end screen #end
with #final). Keep those when you refactor, and the tests that use the helper keep working.
"""

import asyncio
from dataclasses import dataclass

import pytest
from textual.widgets import DataTable, Static

from yatzy.app import YatzyApp

# The rows of the scorecard, top to bottom, as the player sees them.
ROWS = [
    "Ones",
    "Twos",
    "Threes",
    "Fours",
    "Fives",
    "Sixes",
    "Sum",
    "Bonus",
    "One pair",
    "Two pairs",
    "Three of a kind",
    "Four of a kind",
    "Small straight",
    "Large straight",
    "Full house",
    "Chance",
    "Yatzy",
    "Total",
]


@dataclass
class Screen:
    """What the screen shows when the keys have been pressed."""

    scores: dict[str, str]  # the Score column, by row: {"Chance": "15", "Yatzy": "", ...}
    possible: dict[str, str]  # the Possible column, by row
    info: str  # the line with the round and the rolls left
    status: str  # the message to the player
    final: str | None  # the final score on the end screen, or None while the game goes on


def roll() -> list[str]:
    """Return the key that rolls the dice."""
    return ["space"]


def hold(*dice: int) -> list[str]:
    """Return the keys that hold (or release) dice, numbered 1-5 from the left."""
    return [str(die) for die in dice]


def choose(category: str) -> list[str]:
    """Return the keys that score the dice in a category: move to its row, then enter.

    Moving the cursor key by key is slow in a test, so the helper moves it straight to the row,
    as the arrow keys would.
    """
    return [f"row:{category}", "enter"]


@pytest.fixture
def play(monkeypatch):
    """Return a function that plays with the given dice and keys, and returns the screen.

    The dice are the values random.randint returns, one per die rolled, in order: a roll with
    no dice held takes five values, a roll with two dice held takes three.
    """

    def run(dice: list[int], keys: list[str]) -> Screen:
        values = iter(dice)
        monkeypatch.setattr("random.randint", lambda low, high: next(values))
        return asyncio.run(_drive(keys))

    return run


async def _drive(keys: list[str]) -> Screen:
    """Start the app, press the keys, and read the screen before the app closes."""
    app = YatzyApp()
    async with app.run_test(size=(100, 30)) as pilot:
        table = app.query_one("#scorecard", DataTable)
        for key in keys:
            if key.startswith("row:"):
                table.move_cursor(row=ROWS.index(key.removeprefix("row:")), animate=False)
            else:
                await pilot.press(key)
        await pilot.pause()
        final = None
        if app.screen.id == "end":
            final = str(app.screen.query_one("#final", Static).content)
        return Screen(
            scores={row: str(table.get_cell(row, "score")) for row in ROWS},
            possible={row: str(table.get_cell(row, "possible")) for row in ROWS},
            info=str(app.query_one("#info", Static).content),
            status=str(app.query_one("#status", Static).content),
            final=final,
        )
