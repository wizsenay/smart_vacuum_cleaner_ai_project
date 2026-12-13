
import pygame
from environment import Environment, EMPTY, WALL, DIRT
from agent import VacuumAgent
from pathfinding import bfs

pygame.init()

CELL_SIZE = 30

environment = Environment()

WIDTH = environment.cols * CELL_SIZE
HEIGHT = environment.rows * CELL_SIZE

robot = VacuumAgent(environment.robot_start)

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

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    current_time = pygame.time.get_ticks()

 
    if current_time - last_move_time >= MOVE_INTERVAL:

        # 1. Check battery while cleaning
        if robot.state == robot.CLEANING:

            if robot.is_battery_low():

                saved_target = target_position

                robot.state = robot.RETURNING
                target_position = environment.charging_station

                path = bfs(
                    robot.get_position(),
                    target_position,
                    environment.rows,
                    environment.cols,
                    environment.obstacles
                )

                path_index = 1

                print("Battery low! Returning to charging station.")
            if not path and target_position is None and environment.dirt_locations:

                target_position, path = find_nearest_dirt()
                path_index = 1

                if target_position:
                    print("New target:", target_position)

        # 2. Move toward the current target
        if robot.state == robot.CLEANING or robot.state == robot.RETURNING:
            # Follow the calculated path
            if path and path_index < len(path):

                next_position = path[path_index]

                robot.move_to(next_position)
                path_index += 1

            elif robot.state == robot.RETURNING:

                robot.state = robot.CHARGING
                path = []

                print("Reached charging station!")

            elif robot.state == robot.CLEANING and target_position is not None:

                robot.clean(environment)

                print("Remaining dirt:", len(environment.dirt_locations))

                target_position = None
                path = []

        # 3. Charge the battery
        elif robot.state == robot.CHARGING:

            robot.charge()

            if robot.battery >= 100:

                robot.state = robot.CLEANING

                print("Battery fully charged!")

                # Resume the previous target if it is still dirty
                if saved_target in environment.dirt_locations:

                    target_position = saved_target

                    path = bfs(
                        robot.get_position(),
                        target_position,
                        environment.rows,
                        environment.cols,
                        environment.obstacles
                    )

                    path_index = 1

                else:
                    target_position = None
                    path = []

                saved_target = None

        if not environment.dirt_locations and robot.state == robot.CLEANING:
            robot.state = robot.COMPLETED
            print("Cleaning completed!")

        last_move_time = current_time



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

    screen.blit(battery_text, (10, 5))
    screen.blit(state_text, (200, 5))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
