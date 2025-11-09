import sys
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 800
ROWS, COLS = 40, 40
CELL_SIZE = WIDTH // COLS

ALIVE_COLOR = (255, 0, 0)
DEAD_COLOR = (0, 0, 0)
GRID_COLOR = (40, 40, 40)


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Convoy's Game of Life")
clock = pygame.time.Clock()

def draw_grid():
    for row in range(ROWS):
        for col in range(COLS):
            rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, GRID_COLOR, rect, 1)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    draw_grid()
    pygame.display.update()


pygame.quit()
sys.exit()