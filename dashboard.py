
import pygame


class Dashboard:

    def __init__(self, width):
        self.width = width
        self.font = pygame.font.SysFont("Arial", 20)
        self.small_font = pygame.font.SysFont("Arial", 16)

    def draw_text(self, screen, text, x, y, color=(255, 255, 255)):
        rendered = self.font.render(text, True, color)
        screen.blit(rendered, (x, y))

    def draw(self, screen, robot, environment):

        panel_x = environment.cols * 30

        # Dashboard background
        pygame.draw.rect(
            screen,
            (35, 35, 45),
            (panel_x, 0, self.width, screen.get_height())
        )

        total = robot.total_dirt
        remaining = len(environment.dirt_locations)
        cleaned = len(robot.cleaned_cells)

        progress = 0

        if total > 0:
            progress = (cleaned / total) * 100

        # Dashboard title
        self.draw_text(screen, "VACUUM MONITOR", panel_x + 15, 25)

        # Robot information
        self.draw_text(screen, "ROBOT STATUS", panel_x + 15, 75)

        self.draw_text(
            screen,
            f"State: {robot.state}",
            panel_x + 15,
            110
        )

        self.draw_text(
            screen,
            f"Position: {robot.get_position()}",
            panel_x + 15,
            145
        )

        self.draw_text(
            screen,
            f"Battery: {robot.battery}%",
            panel_x + 15,
            180
        )

        # Battery bar
        pygame.draw.rect(
            screen,
            (80, 80, 80),
            (panel_x + 15, 215, 200, 20)
        )

        battery_width = int(robot.battery * 2)

        battery_color = (40, 200, 80)

        if robot.battery <= 30:
            battery_color = (230, 70, 70)

        pygame.draw.rect(
            screen,
            battery_color,
            (panel_x + 15, 215, battery_width, 20)
        )

        # Cleaning statistics
        self.draw_text(screen, "CLEANING STATISTICS", panel_x + 15, 270)

        self.draw_text(
            screen,
            f"Total dirt: {total}",
            panel_x + 15,
            305
        )

        self.draw_text(
            screen,
            f"Cleaned: {cleaned}",
            panel_x + 15,
            340
        )

        self.draw_text(
            screen,
            f"Remaining: {remaining}",
            panel_x + 15,
            375
        )

        self.draw_text(
            screen,
            f"Movement count: {robot.movement_count}",
            panel_x + 15,
            410
        )

        # Progress bar
        self.draw_text(screen, "Cleaning Progress", panel_x + 15, 465)

        pygame.draw.rect(
            screen,
            (80, 80, 80),
            (panel_x + 15, 500, 200, 20)
        )

        progress_width = int(progress * 2)

        pygame.draw.rect(
            screen,
            (40, 150, 230),
            (panel_x + 15, 500, progress_width, 20)
        )

        self.draw_text(
            screen,
            f"{progress:.1f}%",
            panel_x + 15,
            535
        )
