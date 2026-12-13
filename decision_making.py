
from pathfinding import bfs


class DecisionMaker:

    SAFETY_RESERVE = 5

    def __init__(self, environment):
        self.environment = environment

    def get_path(self, start, goal):

        return bfs(
            start,
            goal,
            self.environment.rows,
            self.environment.cols,
            self.environment.obstacles
        )

    def choose_next_action(self, robot):

        current_position = robot.get_position()
        charging_station = self.environment.charging_station

        # Decision 1: Is all cleaning completed?
        if not self.environment.dirt_locations:
            return "COMPLETE", None, []

        # Decision 2: Find reachable and affordable dirt locations
        best_target = None
        best_path = None
        lowest_cost = float("inf")
        #shortest_distance = float("inf")


        for dirt in self.environment.dirt_locations:

            path_to_dirt = self.get_path(
                current_position,
                dirt
            )

            if not path_to_dirt:
                continue

            path_to_dock = self.get_path(
                dirt,
                charging_station
            )

            if not path_to_dock:
                continue

            distance_to_dirt = len(path_to_dirt) - 1
            distance_to_dock = len(path_to_dock) - 1

            required_battery = (
                distance_to_dirt
                + distance_to_dock
                + self.SAFETY_RESERVE
            )

            # Check whether the robot can clean and return safely
            if robot.battery >= required_battery:
                total_cost = distance_to_dirt + distance_to_dock

                if total_cost < lowest_cost:

                    lowest_cost = total_cost
                    best_target = dirt
                    best_path = path_to_dirt
                #if distance_to_dirt < shortest_distance:

                #    shortest_distance = distance_to_dirt
                #    best_target = dirt
                #    best_path = path_to_dirt

        # Decision 3: A suitable cleaning target exists
        if best_target is not None:

            return "CLEAN", best_target, best_path

        # Decision 4: No affordable cleaning target exists
        if current_position == charging_station:

            return "CHARGE", charging_station, []

        return "RETURN", charging_station, self.get_path(
            current_position,
            charging_station
        )
