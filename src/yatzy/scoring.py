def calc(c, d):  # noqa: C901
        # count the dice
        n = [0, 0, 0, 0, 0, 0, 0]
        for x in d:
            n[x] = n[x] + 1
        if c == "Ones":
            return n[1] * 1
        elif c == "Twos":
            return n[2] * 2
        elif c == "Threes":
            return n[3] * 3
        elif c == "Fours":
            return n[4] * 4
        elif c == "Fives":
            return n[5] * 5
        elif c == "Sixes":
            return n[6] * 6
        elif c == "One pair":
            for v in range(6, 0, -1):
                if n[v] >= 2:
                    return v * 2
            return 0
        elif c == "Two pairs":
            p = []
            for v in range(1, 7):
                if n[v] >= 2:
                    p.append(v)
                if n[v] >= 4:
                    p.append(v)
            if len(p) >= 2:
                return p[-1] * 2 + p[-2] * 2
            return 0
        elif c == "Three of a kind":
            for v in range(6, 0, -1):
                if n[v] >= 3:
                    return v * 3
            return 0
        elif c == "Four of a kind":
            for v in range(6, 0, -1):
                if n[v] >= 4:
                    return v * 4
            return 0
        elif c == "Small straight":
            if n[1] == 1 and n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1:
                return 15
            return 0
        elif c == "Large straight":
            if n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1 and n[6] == 1:
                return 20
            return 0
        elif c == "Full house":
            if 3 in n and 2 in n or 5 in n:
                return sum(d)
            return 0
        elif c == "Chance":
            return sum(d)
        elif c == "Yatzy":
            if 5 in n:
                return 50
            return 0
