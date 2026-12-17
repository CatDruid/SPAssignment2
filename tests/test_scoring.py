import pytest

from yatzy.scoring import calc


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


