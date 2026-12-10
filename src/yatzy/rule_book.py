RULE_BOOK = {
    "max_turns": 15,
    "max_rolls": 3,
    "nbr_of_dice": 5,
    "die_sides": 6,
    "bonus_threshold": 63,
    "bonus_score": 50,
    "categories": [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]
}
# TODO: remove and add to report
# Thought about making categories a dictionary with the categories calculation
# function as the value so calculation is tied to its category thightly.
# Though, that would not be in spirit of the scoring.py file; And categories
# rarely change, so having a bit of hardcoded logic is fine.
