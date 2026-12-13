
class PerformanceEvaluator:

    def __init__(self, robot, environment):
        self.robot = robot
        self.environment = environment

    def get_cleaning_progress(self):

        total = self.robot.total_dirt
        cleaned = len(self.robot.cleaned_cells)

        if total == 0:
            return 100

        return (cleaned / total) * 100

    def get_remaining_dirt(self):

        return len(self.environment.dirt_locations)

    def get_movement_count(self):

        return self.robot.movement_count

    def get_battery_used(self):

        return self.robot.total_battery_used

    def get_elapsed_time(self):

        if self.robot.completion_time > 0:
            end_time = self.robot.completion_time
        else:
            import pygame
            end_time = pygame.time.get_ticks()

        return (end_time - self.robot.start_time) / 1000

    def get_report(self):

        return {
            "Cleaning progress": f"{self.get_cleaning_progress():.1f}%",
            "Remaining dirt": self.get_remaining_dirt(),
            "Movement count": self.get_movement_count(),
            "Battery consumed": self.get_battery_used(),
            "Elapsed time": f"{self.get_elapsed_time():.1f} seconds"
        }
