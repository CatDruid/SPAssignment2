import random

from yatzy.rulebook import rulebook
from yatzy.scoring import calc

cats = rulebook["categories"]

class Game:

    def __init__(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = ""


    def new_game(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = "A new game. Press space to roll the dice."


    def roll(self):
        if self.r == 0:
            self.msg = "No rolls left: choose a category and press enter."
            return
        if self.turn > 15:
            return
        for i in range(5):
            if not self.h[i]:
                self.d[i] = random.randint(1, 6)
        self.r = self.r - 1
        if self.r == 0:
            self.msg = "Choose a category and press enter."
        else:
            self.msg = "Hold dice with 1-5 and roll again, or score."


    def hold(self, i):
        # you can only hold after the first roll
        if self.r == 3:
            self.msg = "Roll the dice first."
        elif self.r == 0:
            self.msg = "No rolls left: choose a category."
        else:
            self.h[i] = not self.h[i]
            self.msg = ""


    def score(self, row):  # noqa: C901
        c = cats[0]
        # the rows Sum and Bonus are between the sections
        if row < 6:
            c = cats[row]
        elif row == 6 or row == 7 or row == 17:
            self.msg = "Choose a category, not a sum."
            return False
        else:
            c = cats[row - 2]
        if self.r == 3:
            self.msg = "Roll the dice first."
            return False
        if c in self.sc:
            self.msg = c + " is already used. Choose another category."
            return False
        p = calc(c, self.d)
        self.sc[c] = p
        if p == 0:
            self.msg = c + ": 0 points. A sacrifice."
        else:
            self.msg = c + ": " + str(p) + " points."
        return True


    def new_turn(self):
        self.turn = self.turn + 1
        self.r = 3
        self.h = [False, False, False, False, False]
        self.d = [0, 0, 0, 0, 0]
        if self.turn > 15:
            u = 0
            for x in cats[:6]:
                u = u + self.sc[x]
            tot = 0
            for x in self.sc:
                tot = tot + self.sc[x]
            # bonus if 63 or more
            if u > 63:
                tot = tot + 50
            return (True, tot, u, u > 63)
        else:
            return (False, 0, 0, False)
