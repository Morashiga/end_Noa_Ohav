from consts import *
class Guard:
    def __init__(self):
        self.row = ROWS / 2
        self.col = 0

    def move_guard(self):
        make_a_turn = False
        if 0 <= self.col and self.col <= (COLS - SOLDIERWIDTH) and not make_a_turn:
            self.col = self.col + 1
            if self.col == 0:
                make_a_turn = True

        if 0 <= self.col and self.col <= (COLS - SOLDIERWIDTH) and make_a_turn:
            self.col = self.col - 1
            if self.col == COLS - SOLDIERWIDTH:
                make_a_turn = False


