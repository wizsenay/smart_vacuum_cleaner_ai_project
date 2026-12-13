
import random

# Grid dimensions
ROWS = 20
COLS = 30

# Cell types
EMPTY = 0
WALL = 1
DIRT = 2

class Environment:

    def __init__(self):
        self.rows = ROWS
        self.cols = COLS

        self.grid = [
            [EMPTY for _ in range(COLS)]
            for _ in range(ROWS)
        ]

        self.obstacles = set()
        self.dirt_locations = set()

        self.robot_start = (2, 2)
        self.charging_station = (2, 2)

        self.create_house()
        self.place_random_dirt(25)

    def create_house(self):

        # Outer walls
        for row in range(self.rows):
            for col in range(self.cols):
                if (row == 0 or row == self.rows - 1
                    or col == 0 or col == self.cols - 1):

                    self.add_wall(row, col)

        # Vertical walls separating rooms
        for row in range(1, 19):
            if row not in [9, 10]:
                self.add_wall(row, 10)

            if row not in [9, 10]:
                self.add_wall(row, 20)

        # Charging station and robot starting position
        self.grid[2][2] = EMPTY

    def add_wall(self, row, col):
        self.grid[row][col] = WALL
        self.obstacles.add((row, col))

    def place_random_dirt(self, amount):

        available_cells = [
            (row, col)
            for row in range(1, self.rows - 1)
            for col in range(1, self.cols - 1)
            if self.grid[row][col] == EMPTY
            and (row, col) != self.charging_station
        ]

        selected_cells = random.sample(
            available_cells,
            amount
        )

        for row, col in selected_cells:
            self.grid[row][col] = DIRT
            self.dirt_locations.add((row, col))
