
import pygame
from environment import Environment, EMPTY, WALL, DIRT
from agent import VacuumAgent

pygame.init()

CELL_SIZE = 30

environment = Environment()

WIDTH = environment.cols * CELL_SIZE
HEIGHT = environment.rows * CELL_SIZE

robot = VacuumAgent(environment.robot_start)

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
