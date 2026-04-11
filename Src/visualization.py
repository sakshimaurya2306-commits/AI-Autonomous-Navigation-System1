import pygame
import time

CELL_SIZE = 30

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Load robot image
robot_img = pygame.image.load("images/robot.png")
robot_img = pygame.transform.scale(robot_img, (CELL_SIZE, CELL_SIZE))


# 🔹 Draw Grid
def draw_grid(screen, grid_obj):
    grid = grid_obj.grid

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)

            if grid[y][x] == 1:
                pygame.draw.rect(screen, BLACK, rect)
            else:
                pygame.draw.rect(screen, WHITE, rect)

            pygame.draw.rect(screen, (200, 200, 200), rect, 1)


# 🔹 Draw Path
# def draw_path(screen, path):
#     for (x, y) in path:
#         pygame.draw.rect(screen, GREEN,
#                          (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))


#  animate path
def animate_path(screen, grid_obj, path):
    visited_path = []

    start = path[0]
    end = path[-1]

    for (x, y) in path:
        visited_path.append((x, y))

        screen.fill(WHITE)

        # Draw grid
        draw_grid(screen, grid_obj)

        # 🟢 Draw growing path (GREEN)
        for (px, py) in visited_path:
            pygame.draw.rect(screen, GREEN,
                             (px*CELL_SIZE, py*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        # 🔵 Draw start
        pygame.draw.rect(screen, BLUE,
                         (start[0]*CELL_SIZE, start[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        # 🔴 Draw end
        pygame.draw.rect(screen, RED,
                         (end[0]*CELL_SIZE, end[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        pygame.display.update()

        # ✅ IMPORTANT: delay INSIDE loop
        pygame.time.delay(200)

# 🔹 Animate Robot (FINAL CORRECT VERSION)
def animate_robot(screen, grid_obj, path):
    start = path[0]
    end = path[-1]

    for (x, y) in path:
        screen.fill(WHITE)

        draw_grid(screen, grid_obj)

        # Draw full path
        for (px, py) in path:
            pygame.draw.rect(screen, GREEN,
                             (px*CELL_SIZE, py*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        pygame.draw.rect(screen, BLUE,
                         (start[0]*CELL_SIZE, start[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        pygame.draw.rect(screen, RED,
                         (end[0]*CELL_SIZE, end[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        screen.blit(robot_img, (x*CELL_SIZE, y*CELL_SIZE))

        pygame.display.update()
        time.sleep(0.15)


# 🔹 Run Visualization
def run_visualization(grid_obj, path):
    pygame.init()

    grid = grid_obj.grid
    rows = len(grid)
    cols = len(grid[0])

    width = cols * CELL_SIZE
    height = rows * CELL_SIZE

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Autonomous Navigation Simulation")

    # 🧱 Initial screen
    screen.fill(WHITE)
    draw_grid(screen, grid_obj)

    start = path[0]
    end = path[-1]

    pygame.draw.rect(screen, BLUE,
                     (start[0]*CELL_SIZE, start[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    pygame.draw.rect(screen, RED,
                     (end[0]*CELL_SIZE, end[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    pygame.display.update()
    pygame.time.delay(1000)   # better than time.sleep

    # 🟢 Phase 1: Path animation
    animate_path(screen, grid_obj, path)

    pygame.time.delay(500)

    # 🤖 Phase 2: Robot movement
    animate_robot(screen, grid_obj, path)

    # Keep window open
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()