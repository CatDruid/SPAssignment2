"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

import pytest

from helper import choose, hold, new_game, roll


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.possible["Sum"] == "0/63"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


@pytest.mark.parametrize(
    ("category", "value"),
    [
        ("Ones", 1),
        ("Twos", 2),
        ("Threes", 3),
        ("Fours", 4),
        ("Fives", 5),
        ("Sixes", 6),
    ]
)
def test_a_roll_scored_as_one_to_sixes(play, category, value):
    screen = play([value for _ in range(5)], roll() + choose(category))

    assert screen.scores[category] == str(value * 5)
    assert screen.scores["Total"] == str(value * 5)
    assert screen.status == f"{category}: {value * 5} points."
    assert screen.scores["Sum"] == str(value * 5)
    assert screen.possible["Sum"] == f"{value * 5}/63"
    assert "Round 2 of 15" in screen.info


@pytest.mark.parametrize(
    ("category", "rolls", "value"),
    [
        ("Large straight", [2, 3, 4, 5, 6], 20),
        ("Small straight", [1, 2, 3, 4, 5], 15)
    ]
)
def test_a_roll_scored_as_straight(play, category, rolls, value):
    screen = play(rolls, roll() + choose(category))

    assert screen.scores[category] == str(value)
    assert screen.scores["Total"] == str(value)
    assert screen.status == f"{category}: {value} points."
    assert "Round 2 of 15" in screen.info

@pytest.mark.parametrize(
    ("category", "rolls", "possible"),
    [
        ("Ones", [1, 1, 1, 1, 1], 5),
        ("Twos", [2, 2, 2, 2, 2], 10),
        ("Threes", [3, 3, 3, 3, 3], 15),
        ("Fours", [4, 4, 4, 4, 4], 20),
        ("Fives", [5, 5, 5, 5, 5], 25),
        ("Sixes", [6, 6, 6, 6, 6], 30),
        ("One pair", [1, 1, 2, 3, 4], 2),
        ("Two pairs", [2, 2, 3, 3, 5], 10),
        ("Three of a kind", [1, 1, 1, 3, 4], 3),
        ("Four of a kind", [1, 1, 1, 1, 4], 4),
        ("Small straight", [1, 2, 3, 4, 5], 15),
        ("Large straight", [2, 3, 4, 5, 6], 20),
        ("Full house",[1, 1, 2, 2, 2,], 8),
        ("Chance", [1, 2, 3, 4, 5], 15),
        ("Yatzy", [6, 6, 6, 6, 6], 50)
    ]
)
def test_possible_works_for_all(play, category, rolls, possible):
    screen = play(rolls, roll())

    assert screen.possible[category] == str(possible)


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


def test_a_roll_scored_as_yatzy(play):
    screen = play([6, 6, 6, 6, 6], roll() + choose("Yatzy"))

    assert screen.scores["Yatzy"] == "50"
    assert screen.scores["Total"] == "50"
    assert screen.status == "Yatzy: 50 points."
    assert "Round 2 of 15" in screen.info


def test_a_roll_scored_as_full_house(play):
    screen = play([2, 2, 2, 5, 5], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "16"
    assert screen.scores["Total"] == "16"
    assert screen.status == "Full house: 16 points."
    assert "Round 2 of 15" in screen.info


def test_for_only_three_rolls(play):
    screen = play([1,2,3,4,5,1,2,3,4,5,1,2,3,4,5],roll()+ roll()+ roll()+ roll())

    assert screen.info == "Round 1 of 15     Rolls ○ ○ ○ "
    assert screen.status == "No rolls left: choose a category and press enter."


def test_for_only_selecting_one_category(play):
    screen = play([1,2,3,4,5,1,2,3,4,5], roll() + choose("Chance") + roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance is already used. Choose another category."
    assert "Round 2 of 15" in screen.info


def test_game_ends_after_round_15(play):
    full_game_faked_dice = [
        1,2,3,4,5,  #Ones
        1,2,3,4,5,  #Twos
        1,2,3,4,5,  #Threes
        1,2,3,4,5,  #Fours
        1,2,3,4,5,  #Fives
        1,2,3,4,6,  #Sixes
        1,1,3,4,5,  #One Pair
        1,1,3,3,5,  #Two pair
        1,1,1,4,5,  #Three of a kind
        1,1,1,1,5,  #Four of a kind
        1,2,3,4,5,  #Small straight
        6,2,3,4,5,  #Large straight
        3,3,5,5,5,  #Full house
        1,2,3,4,5,  #Chance
        5,5,5,5,5  #Yatzy

    ]

    screen = play(
        full_game_faked_dice,
        roll() + choose("Ones") +
        roll() + choose("Twos") +
        roll() + choose("Threes") +
        roll() + choose("Fours") +
        roll() + choose("Fives") +
        roll() + choose("Sixes") +
        roll() + choose("One pair") +
        roll() + choose("Two pairs") +
        roll() + choose("Three of a kind") +
        roll() + choose("Four of a kind") +
        roll() + choose("Small straight") +
        roll() + choose("Large straight") +
        roll() + choose("Full house") +
        roll() + choose("Chance") +
        roll() + choose("Yatzy"))

    assert screen.scores["Ones"] == "1"
    assert screen.scores["Twos"] == "2"
    assert screen.scores["Threes"] == "3"
    assert screen.scores["Fours"] == "4"
    assert screen.scores["Fives"] == "5"
    assert screen.scores["Sixes"] == "6"
    assert screen.scores["One pair"] == "2"
    assert screen.scores["Two pairs"] == "8"
    assert screen.scores["Three of a kind"] == "3"
    assert screen.scores["Four of a kind"] == "4"
    assert screen.scores["Small straight"] == "15"
    assert screen.scores["Large straight"] == "20"
    assert screen.scores["Full house"] == "21"
    assert screen.scores["Chance"] == "15"
    assert screen.scores["Yatzy"] == "50"


    assert "Upper section: 21   Bonus: no" in screen.details
    assert screen.info == "Game over"
    assert screen.status == "Yatzy: 50 points." #Shows up as last entered category.
    assert screen.verdict == "Not bad. The dice were against you."


def test_sacrifice_message(play):
    screen= play([1,2,3,4,5], roll() + choose("Three of a kind"))
    assert screen.status == "Three of a kind: 0 points. A sacrifice."


def test_hold(play):
    screen = play([1, 1, 2, 2, 2, 5, 2, 3, 4, 5], roll() + hold(1, 2, 3, 4, 5) + roll())
    assert screen.dice == [1, 1, 2, 2, 2]
    assert screen.held == [True, True, True, True, True]


def test_hold_reset_in_new_round(play):
    screen = play(
        [1, 1, 2, 2, 2, 5, 2, 3, 4, 5],
        roll() + hold(1, 2, 3, 4, 5) + choose("Full house") + roll()
    )
    assert screen.dice == [5, 2, 3, 4, 5]
    assert screen.held == [False, False, False, False, False]


# Tests for bugs


# TODO: Full house should only accept two of a kind and another three of a kind
# Right now it can accept five of a kind
def test_bug_full_house_accepts_5_of_a_kind(play):
    screen = play([5, 5, 5, 5, 5], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "25"
    assert screen.scores["Total"] == "25"
    assert screen.status == "Full house: 25 points."
    assert "Round 2 of 15" in screen.info

def test_new_game_screen(play):
    screen = (play([1, 1, 2, 2, 2], new_game()))

    assert screen.status == "A new game. Press space to roll the dice."

def test_hold_in_new_game_screen(play):
    screen = (play([1, 1, 2, 2, 2], hold(1)))

    assert screen.status == "Roll the dice first."

def test_for_only_one_roll(play):
    screen = play([1, 1, 2, 2, 2], roll())

    assert screen.info == "Round 1 of 15     Rolls ● ● ○ "

def test_for_only_two_rolls(play):
    screen = play([1, 1, 2, 2, 2, 1, 1, 2, 2, 1], roll() + roll())

    assert screen.info == "Round 1 of 15     Rolls ● ○ ○ "

# TODO: Two pairs should accept two distinct pairs
# Right now it accepts four of a kind as two pairs
def test_bug_two_pairs_accepts_4_of_a_kind(play):
    screen = play([5, 5, 5, 5, 1], roll() + choose("Two pairs"))

    assert screen.scores["Two pairs"] == "20"
    assert screen.scores["Total"] == "20"
    assert screen.status == "Two pairs: 20 points."
    assert "Round 2 of 15" in screen.info


# TODO: Bonus should be granted for a score 63 or greater
# Right now it checks for only greater than 63
def test_bug_bonus_is_granted_if_greater_than_63(play):
    full_game_faked_dice = [
        1,2,3,4,5,  #Ones
        1,2,3,4,5,  #Twos
        1,2,3,4,5,  #Threes
        1,2,3,4,4,  #Fours
        5,5,5,5,5,  #Fives
        6,6,6,6,1,  #Sixes
        1,2,3,4,5,  #One Pair
        1,2,3,3,5,  #Two pair
        1,2,3,4,5,  #Three of a kind
        1,2,3,4,5,  #Four of a kind
        1,1,3,4,5,  #Small straight
        1,2,3,4,5,  #Large straight
        1,2,3,4,5,  #Full house
        1,2,3,4,5,  #Chance
        1,2,3,4,5  #Yatzy
    ]

    screen = play(
        full_game_faked_dice,
        roll() + choose("Ones") +
        roll() + choose("Twos") +
        roll() + choose("Threes") +
        roll() + choose("Fours") +
        roll() + choose("Fives") +
        roll() + choose("Sixes") +
        roll() + choose("One pair") +
        roll() + choose("Two pairs") +
        roll() + choose("Three of a kind") +
        roll() + choose("Four of a kind") +
        roll() + choose("Small straight") +
        roll() + choose("Large straight") +
        roll() + choose("Full house") +
        roll() + choose("Chance") +
        roll() + choose("Yatzy"))

    assert screen.scores["Total"] == str(63 + 15)


# TODO: The game currently has a bug where it
# chooses the lowest scoring pair when you have two pairs.
def test_bug_a_roll_scored_as_pair_and_choose_lowest(play):
    screen = play([1, 1, 2, 2, 5], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "2"
    assert screen.scores["Total"] == "2"
    assert screen.status == "One pair: 2 points."
    assert "Round 2 of 15" in screen.info
