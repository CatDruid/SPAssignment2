from functools import partial

from yatzy.rulebook import rulebook

YATZY_SCORE = rulebook["yatzy_score"]
AMOUNT_OF_DICE = rulebook["amount_of_dice"]
DIE_SIDES = rulebook["die_sides"]


def calc(category, dice):
        side_count = [0 for _ in range(DIE_SIDES + 1)]
        for roll in dice:
            side_count[roll] = side_count[roll] + 1

        calculate_score = CATEGORIES.get(category, fallback_score)
        return calculate_score(side_count)


def ones_to_sixes(side_count, side) -> int:
    return side_count[side] * side


def one_pair(side_count) -> int:
    matching_sides = sides_with_at_least(side_count, 2)
    side = next(matching_sides, None)
    if side is not None:
        return side * 2
    return 0


def two_pairs(side_count) -> int:
    pairs = list(sides_with_at_least(side_count, 2))
    if len(pairs) >= 2:
        return pairs[-1] * 2 + pairs[-2] * 2
    return 0


def three_of_a_kind(side_count) -> int:
    matching_sides = sides_with_at_least(side_count, 3)
    side = next(matching_sides, None)
    if side is not None:
        return side * 3
    return 0


def four_of_a_kind(side_count) -> int:
    matching_sides = sides_with_at_least(side_count, 4)
    side = next(matching_sides, None)
    if side is not None:
        return side * 4
    return 0


def small_straight(side_count) -> int:
    return straight_score(side_count, 1, 5)


def large_straight(side_count) -> int:
    return straight_score(side_count, 2, 6)


def full_house(side_count) -> int:
    if 3 in side_count and 2 in side_count:
        return sum((side * n for side, n in enumerate(side_count)))
    return 0


def yatzy(side_count) -> int:
    if 5 in side_count:
        return YATZY_SCORE
    return 0


# Helper functions

def sum_from_side_count(side_count) -> int:
    return sum((side * n for side, n in enumerate(side_count)))


def sides_with_at_least(side_count, minimum_ount):
    for side in range(DIE_SIDES, 0, -1):
        if side_count[side] >= minimum_ount:
            yield side


def straight_score(side_count, start_side, end_side) -> int:
    sides = range(start_side, end_side + 1)
    if all(side_count[side] == 1 for side in sides):
        return sum(sides)
    return 0


def fallback_score(_side_count) -> int:
    return None

CATEGORIES = {
    "Ones": partial(ones_to_sixes, side=1),
    "Twos": partial(ones_to_sixes, side=2),
    "Threes": partial(ones_to_sixes, side=3),
    "Fours": partial(ones_to_sixes, side=4),
    "Fives": partial(ones_to_sixes, side=5),
    "Sixes": partial(ones_to_sixes, side=6),
    "One pair": one_pair,
    "Two pairs": two_pairs,
    "Three of a kind": three_of_a_kind,
    "Four of a kind": four_of_a_kind,
    "Small straight": small_straight,
    "Large straight": large_straight,
    "Full house": full_house,
    "Chance": sum_from_side_count,
    "Yatzy": yatzy,
}
