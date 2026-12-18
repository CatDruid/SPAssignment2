
categories = {
    "Ones": lambda side_count: ones_to_sixes(side_count, 1),
    "Twos": lambda side_count: ones_to_sixes(side_count, 2),
    "Threes": lambda side_count: ones_to_sixes(side_count, 3),
    "Fours": lambda side_count: ones_to_sixes(side_count, 4),
    "Fives": lambda side_count: ones_to_sixes(side_count, 5),
    "Sixes": lambda side_count: ones_to_sixes(side_count, 6),
    "One pair": lambda side_count: one_pair(side_count),
    "Two pairs": lambda side_count: two_pairs(side_count),
    "Three of a kind": lambda side_count: three_of_a_kind(side_count),
    "Four of a kind": lambda side_count: four_of_a_kind(side_count),
    "Small straight": lambda side_count: small_straight(side_count),
    "Large straight": lambda side_count: large_straight(side_count),
    "Full house": lambda side_count: full_house(side_count),
    "Chance": lambda side_count: sum_from_side_count(side_count),
    "Yatzy": lambda side_count: yatzy(side_count),
}


def calc(category, dice):  # noqa: C901
        # count the dice
        side_count = [0, 0, 0, 0, 0, 0, 0]
        for roll in dice:
            side_count[roll] = side_count[roll] + 1

        calculate_score = categories.get(category, lambda side_count: None)
        return calculate_score(side_count)


def ones_to_sixes(side_count, side) -> int:
    return side_count[side] * side


def one_pair(side_count) -> int:
    for side in range (6, 0, -1):
        if side_count[side] >= 2:
            return side * 2
    return 0


def two_pairs(side_count) -> int:
    pairs = []
    for side in range(6, 0, -1):
        if side_count[side] >= 2:
            pairs.append(side)
    if len(pairs) >= 2:
        return pairs[-1] * 2 + pairs[-2] * 2
    return 0


def three_of_a_kind(side_count) -> int:
    for side in range(6, 0, -1):
        if side_count[side] >= 3:
            return side * 3
    return 0


def four_of_a_kind(side_count) -> int:
    for side in range (6, 0, -1):
        if side_count[side] >= 4:
            return side * 4
    return 0


def small_straight(side_count) -> int:
    if (side_count[1] == 1 and side_count[2] == 1 and
        side_count[3] == 1 and side_count[4] == 1 and
        side_count[5] == 1):
        return 15
    return 0


def large_straight(side_count) -> int:
    if (side_count[2] == 1 and side_count[3] == 1 and
        side_count[4] == 1 and side_count[5] == 1 and
        side_count[6] == 1):
        return 20
    return 0


def full_house(side_count) -> int:
    if 3 in side_count and 2 in side_count:
        return sum((side * n for side, n in enumerate(side_count)))
    return 0


def yatzy(side_count) -> int:
    if 5 in side_count:
        return 50
    return 0


def sum_from_side_count(side_count) -> int:
    return sum((side * n for side, n in enumerate(side_count)))