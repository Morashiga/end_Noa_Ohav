import pandas as pd
from consts import DBFILENAME
# importing the name of the file, it is saved in a consts's object DBFILENAME

class Database:
    def __init__(self):
        self.filename = DBFILENAME

        file = open(self.filename, "a")
        file.close()
        file = open(self.filename, "r")
        content = file.read()
        file.close()

        if len(content) == 0:
            frames = pd.DataFrame(columns=["key", "soldier_row", "soldier_col", "landmines", "bushes"])
            frames.to_csv(self.filename, index=False)


    def save(self, key, soldier_row, soldier_col, landmines, bushes):
        mines = ""
        for mine in landmines:
            if mines != "":
                mines += "."
            mines += str(mine[0]) + "," + str(mine[1])
        bushes_str = ""
        for bush in bushes:
            if bushes_str != "":
                bushes_str += "."
            bushes_str += str(bush[0]) + "," + str(bush[1])

        frames = pd.read_csv(self.filename)
        existing_rows = frames[frames["key"] == key]

        if not existing_rows.empty:
            frames.loc[frames["key"] == key, "soldier_row"] = soldier_row
            frames.loc[frames["key"] == key, "soldier_col"] = soldier_col
            frames.loc[frames["key"] == key, "landmines"] = mines
            frames.loc[frames["key"] == key, "bushes"] = bushes_str
        else:
            new_row = pd.DataFrame([{"key": key, "soldier_row": soldier_row, "soldier_col": soldier_col, "landmines": mines, "bushes": bushes_str}])
            frames = pd.concat([frames, new_row])
        frames.to_csv(self.filename, index=False)
    # saving the necessary information in the csv file to be able to load it back

    def load(self, key):
        frames = pd.read_csv(self.filename)
        row_data = frames[frames["key"] == key]

        if not row_data.empty:
            soldier_row = int(row_data["soldier_row"].values[0])
            soldier_col = int(row_data["soldier_col"].values[0])

            mines = str(row_data["landmines"].values[0])
            landmines = []
            if mines != "" and mines != "nan":
                for item in mines.split("."):
                    parts = item.split(",")
                    landmines.append((int(parts[0]), int(parts[1])))
            bushes_str = str(row_data["bushes"].values[0])
            bushes = []
            if bushes_str != "" and bushes_str != "nan":
                for item in bushes_str.split("."):
                    parts = item.split(",")
                    bushes.append((int(parts[0]), int(parts[1])))

            return soldier_row, soldier_col, landmines, bushes

        return None
    # interpreting the saved information in the csv file and loading it