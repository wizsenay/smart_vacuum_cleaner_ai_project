from environment import EMPTY

class VacuumAgent:

    CLEANING = "cleaning"
    RETURNING = "returning"
    CHARGING = "charging"
    COMPLETED = "completed"

    def __init__(self, start_position):

        self.row, self.col = start_position

        self.battery = 100

        self.state = self.CLEANING

        self.cleaned_cells = set()

        self.movement_count = 0

        self.total_dirt = 0

        self.charging_count = 0
        self.total_battery_used = 0
        self.start_time = 0
        self.completion_time = 0

    def get_position(self):
        return self.row, self.col

    def move_to(self, position):

        new_row, new_col = position

        self.row = new_row
        self.col = new_col

        self.battery -= 1
        
        self.movement_count += 1
        self.total_battery_used += 1

    def clean(self, environment):

        position = self.get_position()

        if position in environment.dirt_locations:

            environment.dirt_locations.remove(position)

            environment.grid[self.row][self.col] = EMPTY #environment.EMPTY if hasattr(environment, "EMPTY") else 0

            self.cleaned_cells.add(position)

            print("Cleaned:", position)

    def charge(self):

        if self.battery < 100:
            self.battery += 2
            self.charging_count += 1

        if self.battery > 100:
            self.battery = 100
    def is_battery_low(self):
        return self.battery <= 30
