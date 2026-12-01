
import random
from p13kemon import P13kemon


class Field:
    def __init__(self, player):
        self.player = player
        self.player_position = [2, 2]

        self.grid = []

        for i in range(5):
            row = []
            for j in range(5):
                row.append(None)
            self.grid.append(row)

        self.grid[2][2] = player

        opponent_names = ["Yilinchu", "Lilasaur", "Aaryander"]

        for name in opponent_names:
            attack = random.randint(50, 200)
            hp = random.randint(80, 129)

            x = random.randint(0, 4)
            y = random.randint(0, 4)

            while self.grid[x][y] is not None:
                x = random.randint(0, 4)
                y = random.randint(0, 4)

            opponent = P13kemon(name, attack, hp)
            self.grid[x][y] = opponent

    def move(self, direction):
        row = self.player_position[0]
        col = self.player_position[1]

        og_row = row
        og_col = col

        if direction == "up":
            row -= 1
        elif direction == "down":
            row += 1
        elif direction == "left":
            col -= 1
        elif direction == "right":
            col += 1
        else:
            raise ValueError("Invalid direction")

        if 0 <= row < 5 and 0 <= col < 5:
            if self.grid[row][col] is None:
                self.grid[og_row][og_col] = None
                self.grid[row][col] = self.player
                self.player_position = [row, col]
                return None
            else:
                return self.grid[row][col]
        else:
            raise ValueError("Cannot move outside the grid")

    def __str__(self):
        grid = ""

        for row in self.grid:
            for cell in row:
                if cell is None:
                    grid += "Empty\t"
                else:
                    grid += cell.name + "\t"

            grid += "\n"

        return grid
