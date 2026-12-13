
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

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    current_time = pygame.time.get_ticks()

    if current_time - last_move_time >= MOVE_INTERVAL:

        # Find a new target if necessary
        if not path and environment.dirt_locations:

            target_position, path = find_nearest_dirt()
            path_index = 1

            if target_position:
                print("New target:", target_position)

        # Follow the calculated path
        if path and path_index < len(path):

            next_position = path[path_index]

            robot.move_to(next_position)

            path_index += 1

        # Clean when the target is reached
        elif target_position is not None:

            robot.clean(environment)

            print("Remaining dirt:", len(environment.dirt_locations))

            target_position = None
            path = []

        # All dirt has been cleaned
        elif not environment.dirt_locations:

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

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
