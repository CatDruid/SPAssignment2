def calc(category, dice):  # noqa: C901
        # count the dice
        side_count = [0, 0, 0, 0, 0, 0, 0]
        for roll in dice:
            side_count[roll] = side_count[roll] + 1
        if category == "Ones":
            return ones_to_sixes(side_count, 1)
        elif category == "Twos":
            return ones_to_sixes(side_count, 2)
        elif category == "Threes":
            return ones_to_sixes(side_count, 3)
        elif category == "Fours":
            return ones_to_sixes(side_count, 4)
        elif category == "Fives":
            return ones_to_sixes(side_count, 5)
        elif category == "Sixes":
            return ones_to_sixes(side_count, 6)
        elif category == "One pair":
            return one_pair(side_count)
        elif category == "Two pairs":
            return two_pairs(side_count)
        elif category == "Three of a kind":
            return three_of_a_kind(side_count)
        elif category == "Four of a kind":
            return four_of_a_kind(side_count)
        elif category == "Small straight":
            return small_straight(side_count)
        elif category == "Large straight":
            return large_straight(side_count)
        elif category == "Full house":
            return full_house(side_count)
        elif category == "Chance":
            return sum(dice)
        elif category == "Yatzy":
            return yatzy(side_count)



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
