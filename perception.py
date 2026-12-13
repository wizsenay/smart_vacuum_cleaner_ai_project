
class Perception:

    DIRECTIONS = {
        "NORTH": (-1, 0),
        "SOUTH": (1, 0),
        "EAST": (0, 1),
        "WEST": (0, -1)
    }

    def __init__(self, environment):
        self.environment = environment

    def observe(self, position):

        row, col = position

        surroundings = {}

        for direction, (dr, dc) in self.DIRECTIONS.items():

            new_row = row + dr
            new_col = col + dc

            if not (
                0 <= new_row < self.environment.rows
                and 0 <= new_col < self.environment.cols
            ):
                surroundings[direction] = "BOUNDARY"

            elif (new_row, new_col) in self.environment.obstacles:
                surroundings[direction] = "WALL"

            elif (new_row, new_col) in self.environment.dirt_locations:
                surroundings[direction] = "DIRT"

            else:
                surroundings[direction] = "CLEAN"

        return surroundings
