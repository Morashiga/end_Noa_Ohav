import random
from consts import *
class GameField:
    def __init__(self):
        self.grid = []
        for i in range(ROWS):
            row = []
            for j in range(COLS):
                row.append(0)
            self.grid.append(row)
        self.landmines = []
        self.bushes = []
        self.flag_row = ROWS - FLAGHEIGHT
        self.flag_col = COLS - FLAGWIDTH
        self.generate_bushes()
        self.generate_landmines()
    # initializing the matrix's we need for the gameplay

    def generate_bushes(self):
        flag_cells = self.get_flag_cells()
        for run in range(NUMBUSHES):
            while True:
                i = random.randint(0, ROWS - 2)
                j = random.randint(0, COLS - 2)
                # the number 2 represents the size of the bushes (not saved in the consts because it is not defined in the task)
                if (i,j) not in flag_cells:
                    break
            self.bushes.append((i, j))
    # generating random places for the bushes

    def generate_landmines(self):
        count = 0
        while count < NUMLANDMINES:
            row = random.randint(0, ROWS - LANDMINEHEIGHT)
            col = random.randint(0, COLS - LANDMINEWIDTH)
            if not (row < 4 and col < 4) and not (row >= self.flag_row and col >= self.flag_col):
                has_mine = False
                for i in range(col, col + LANDMINEWIDTH):
                    if self.grid[row][i] == 1:
                        has_mine = True
                if has_mine == False:
                    for i in range(col, col + LANDMINEWIDTH):
                        self.grid[row][i] = 1
                    self.landmines.append((row, col))
                    count = count + 1
    # functions to generate random places of bushes and landmines

    def get_flag_cells(self):
        cells = []
        for i in range(self.flag_row, self.flag_row + FLAGHEIGHT):
            for j in range(self.flag_col, self.flag_col + FLAGWIDTH):
                cells.append((i, j))
        return cells
    # function to get the flag's place

    def check_mine(self, feet_list):
        for row, col in feet_list:
            if row >= 0 and row < ROWS and col >= 0 and col < COLS:
                if self.grid[row][col] == 1:
                    return True
        return False
    # checking if the soldier is on a mine (his legs)

    def check_flag(self, body_list):
        flag_list = self.get_flag_cells()
        for cell in body_list:
            if cell in flag_list:
                return True
        return False
    # checking if the soldier is on a flag (his body)

    def update_from_load(self):
        self.grid = []
        for row_index in range(ROWS):
            row = []
            for col_index in range(COLS):
                row.append(0)
            self.grid.append(row)
        for mine in self.landmines:
            mine_row = mine[0]
            mine_col = mine[1]
            self.grid[mine_row][mine_col] = 1
    # initializing back the saved information the player