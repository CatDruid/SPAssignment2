"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import choose, new_game, roll


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info

def test_a_roll_scored_as_pair_and_choose_lowest(play):
    # The game currently has a bug where it chooses the lowest scoring pair when you have two pairs.
    screen = play([1, 1, 2, 2, 5], roll() + choose("One pair"))
    assert screen.scores["One pair"] == "2"
    assert screen.scores["Total"] == "2"
    assert screen.status == "One pair: 2 points."
    assert "Round 2 of 15" in screen.info

def test_a_roll_scored_as_two_pairs(play):
    screen = play([1, 1, 2, 2, 5], roll() + choose("Two pairs"))
    assert screen.scores["Two pairs"] == "6"
    assert screen.scores["Total"] == "6"
    assert screen.status == "Two pairs: 6 points."
    assert "Round 2 of 15" in screen.info

def test_a_roll_scored_as_three_of_a_kind(play):
    screen = play([1, 1, 1, 2, 5], roll() + choose("Three of a kind"))
    assert screen.scores["Three of a kind"] == "3"
    assert screen.scores["Total"] == "3"
    assert screen.status == "Three of a kind: 3 points."
    assert "Round 2 of 15" in screen.info
    
def test_a_roll_scored_as_four_of_a_kind(play):
    screen = play([1, 1, 1, 1, 5], roll() + choose("Four of a kind"))
    assert screen.scores["Four of a kind"] == "4"
    assert screen.scores["Total"] == "4"
    assert screen.status == "Four of a kind: 4 points."
    assert "Round 2 of 15" in screen.info

def test_new_game(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance") + new_game())
    assert screen.scores["Sum"] == "0"
    assert screen.scores["Total"] == "0"
    assert screen.status == "A new game. Press space to roll the dice."
    assert "Round 1 of 15" in screen.info
