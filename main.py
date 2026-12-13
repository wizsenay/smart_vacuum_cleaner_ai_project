
import pygame
from environment import Environment, EMPTY, WALL, DIRT
from agent import VacuumAgent
from pathfinding import bfs
from perception import Perception
from dashboard import Dashboard
from decision_making import DecisionMaker
from evaluation import PerformanceEvaluator

pygame.init()

CELL_SIZE = 30

environment = Environment()

WIDTH = environment.cols * CELL_SIZE + 250
HEIGHT = environment.rows * CELL_SIZE

robot = VacuumAgent(environment.robot_start)
robot.total_dirt - len(environment.dirt_locations)
robot.start_time = pygame.time.get_ticks()


dashboard = Dashboard(250)

perception = Perception(environment)

evaluator = PerformanceEvaluator(robot, environment)

decision_maker = DecisionMaker(environment)

action, target, selected_path = decision_maker.choose_next_action(robot)

print("AI Decision:", action)
print("Selected target:", target)
print("Selected path:", selected_path)

# identify the dirty location with the shortest available path
def find_nearest_dirt():

    start = robot.get_position()

    nearest_dirt = None
    shortest_path = None

    for dirt in environment.dirt_locations:

        path = bfs(
            start,
            dirt,
            environment.rows,
            environment.cols,
            environment.obstacles
        )

        if path:
            if shortest_path is None or len(path) < len(shortest_path):
                shortest_path = path
                nearest_dirt = dirt

    return nearest_dirt, shortest_path

DECISION_INTERVAL = 500
last_decision_time = 0

current_action = None
target_position = None
path = []
path_index = 1

target_position = None
path = []
path_index = 1

MOVE_INTERVAL = 120
last_move_time = 0

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Autonomous Vacuum Cleaner")

WHITE = (255, 255, 255)
GRAY = (100, 100, 100)
BROWN = (139, 90, 43)
BLUE = (40, 120, 255)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()
running = True
saved_target = None # it remember the dirty location the robot was heading toward before its battery became low
report_printed = False


while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = pygame.mouse.get_pos()

            col = mouse_x // CELL_SIZE
            row = mouse_y // CELL_SIZE

            clicked_cell = (row, col)

            if (
                0 < row < environment.rows - 1
                and 0 < col < environment.cols - 1
                and clicked_cell not in environment.obstacles
                and clicked_cell not in environment.dirt_locations
                and clicked_cell != robot.get_position()
                and clicked_cell != environment.charging_station
            ):

                environment.add_wall(row, col)

                print("New obstacle added:", clicked_cell)

    
    current_time = pygame.time.get_ticks()

    if current_time - last_move_time >= MOVE_INTERVAL:

        # CHARGING
        if robot.state == robot.CHARGING:

            robot.charge()

            if robot.battery >= 100:
                robot.state = robot.CLEANING
                print("Battery fully charged!")

        # CLEANING OR RETURNING
        elif robot.state in (robot.CLEANING, robot.RETURNING):

            # Ask the decision-maker for a new decision
            if current_time - last_decision_time >= DECISION_INTERVAL:

                action, target, selected_path = (
                    decision_maker.choose_next_action(robot)
                )

                current_action = action
                target_position = target
                path = selected_path
                path_index = 1

                print("AI Decision:", action)

                if action == "RETURN":
                    robot.state = robot.RETURNING

                elif action == "CLEAN":
                    robot.state = robot.CLEANING

                elif action == "CHARGE":
                    robot.state = robot.CHARGING

                elif action == "COMPLETE":
                    robot.state = robot.COMPLETED
                    robot.completion_time = pygame.time.get_ticks()
                    print("Cleaning completed!")
                last_decision_time = current_time

            # Follow the selected path
            if robot.state in (robot.CLEANING, robot.RETURNING):

                if path and path_index < len(path):

                    next_position = path[path_index]

                    if next_position in environment.obstacles:

                        print("Path blocked! Replanning...")

                        path = decision_maker.get_path(
                            robot.get_position(),
                            target_position
                        )

                        path_index = 1

                    else:

                        robot.move_to(next_position)
                        path_index += 1

                # Target reached
                elif target_position is not None:

                    if current_action == "CLEAN":
                        robot.clean(environment)
                        print("Remaining dirt:", len(environment.dirt_locations))

                    elif current_action == "RETURN":
                        robot.state = robot.CHARGING
                        print("Reached charging station!")

                    target_position = None
                    path = []

        last_move_time = current_time

    if robot.state == robot.COMPLETED and not report_printed:

        print("\n===== AI PERFORMANCE REPORT =====")

        for metric, value in evaluator.get_report().items():
            print(f"{metric}: {value}")

        report_printed = True

    #drow environment
    screen.fill(WHITE)

    for row in range(environment.rows):
        for col in range(environment.cols):

            cell = environment.grid[row][col]

            rect = pygame.Rect(
                col * CELL_SIZE,
                row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            if cell == WALL:
                color = GRAY
            elif cell == DIRT:
                color = BROWN
            else:
                color = WHITE

            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, BLACK, rect, 1)

    # Draw charging station
    station_row, station_col = environment.charging_station
    
    pygame.draw.rect(
        screen,
        (0, 0, 0),
        (
            station_col * CELL_SIZE,
            station_row * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )
    )

    # Drow Robot
    robot_row, robot_col = robot.get_position()

    pygame.draw.circle(
        screen,
        (0, 100, 255),
        (
            robot_col * CELL_SIZE + CELL_SIZE // 2,
            robot_row * CELL_SIZE + CELL_SIZE // 2
        ),
        CELL_SIZE // 3
    )

    # Display batty and robot state
    font = pygame.font.SysFont(None, 25)

    battery_text = font.render(
        f"Battery: {robot.battery}%",
        True,
        (0, 0, 0)
    )

    state_text = font.render(
        f"State: {robot.state}",
        True,
        (0, 0, 0)
    )

    # Dashboard
    dashboard.draw(screen, robot, environment)
    screen.blit(battery_text, (10, 5))
    screen.blit(state_text, (200, 5))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
