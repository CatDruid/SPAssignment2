import pytest

from yatzy.rulebook import rulebook
from yatzy.scoring import CATEGORIES, calc


@pytest.mark.parametrize(
        ("category", "roll", "sum"),
        [
            ("Ones", 1, 6),
            ("Twos", 2, 12),
            ("Threes", 3, 18),
            ("Fours", 4, 24),
            ("Fives", 5, 30),
            ("Sixes", 6, 36),
        ]
)
def test_scoring_for_upper_categorie_sum_the_correct_dice(category, roll, sum):
    dice = [roll for _ in range(6)]

    assert calc(category, dice) == sum


@pytest.mark.parametrize(
        ("dice", "sum"),
        [
            ([1, 1, 3, 4, 5], 2),
            ([1, 2, 2, 3, 4], 4),
            ([1, 2, 3, 3, 4], 6),
            ([1, 2, 3, 4, 4], 8),
            ([1, 2, 3, 5, 5], 10),
            ([1, 2, 3, 6, 6], 12),
        ]
)
def test_one_pair_returns_sum_if_there_is_a_pair(dice, sum):
    assert calc("One pair", dice) == sum


def test_one_pair_accepts_three_of_a_kind():
    assert calc("One pair", [1, 1, 1, 3, 4]) == 2


def test_one_pair_uses_the_greater_pair_of_two():
    assert calc("One pair", [1, 2, 1, 3, 3]) == 6


def test_two_pairs_returns_sum_if_condition_met():
    assert calc("Two pairs", [1, 1, 2, 2, 5]) == 6


def test_two_pairs_scores_for_three_of_a_kind_and_a_pair():
    assert calc("Two pairs", [1, 1, 2, 2, 2]) == 6


def test_two_pairs_rejects_four_of_a_kind():
    assert calc("Two pairs", [2, 2, 3, 2, 2]) == 0


def test_three_of_a_kind_returns_the_sum():
    assert calc("Three of a kind", [5, 2, 1, 5, 5]) == 15


def test_four_of_a_kind_returns_the_sum():
    assert calc("Four of a kind", [4, 4, 4, 1, 4]) == 16


def test_small_straight_returns_sum():
    assert calc("Small straight", [1, 2, 3, 4, 5]) == 15


def test_small_straight_rejects_duplicate_numbers():
    assert calc("Small straight", [1, 2, 3, 4, 4]) == 0


def test_large_straight_returns_sum():
    assert calc("Large straight", [2, 3, 4, 5, 6]) == 20


def test_large_straight_rejects_other_layouts():
    assert calc("Large straight", [3, 3, 4, 5, 6]) == 0


def test_full_house_returns_the_sum():
    assert calc("Full house", [2, 2, 3, 2, 3]) == 12


def test_full_house_rejects_five_of_a_kind():
    assert calc("Full house", [5, 5, 5, 5, 5]) == 0


def test_chance_returns_the_sum():
    assert calc("Chance", [2, 3, 6, 4, 1]) == 16


@pytest.mark.parametrize(
        ("dice", "expected_result"),
        [
            ([5, 5, 5, 5, 5], rulebook["yatzy_score"]),
            ([1, 1, 1, 1, 2], 0),
            ([1, 1, 1, 1, 1], rulebook["yatzy_score"])
        ]
)
def test_yatzy_only_accepts_five_of_a_kind(dice, expected_result):
    assert calc("Yatzy", dice) == expected_result


@pytest.mark.parametrize(
        ("category", "expected_result"),
        [
            ("One pair", 12),
            ("Three of a kind", 18),
            ("Four of a kind", 24)
        ]
)
def test_five_of_a_kind_scores_for_n_of_a_kind(category, expected_result):
    assert calc(category, [6, 6, 6, 6, 6]) == expected_result


def test_calc_returns_none_for_invalid_category():
    assert calc("Invalid category", [1, 2, 3, 4, 5]) is None


def test_categories_match_rulebook():
    assert set(rulebook["categories"]) == set(CATEGORIES.keys())
