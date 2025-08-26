# Tetris Game in PyGame

import pygame
import random

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 30
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)

# Tetromino shapes
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1, 1], [0, 1, 0]],  # T
    [[1, 1, 1], [1, 0, 0]],  # L
    [[1, 1, 1], [0, 0, 1]],  # J
    [[1, 1], [1, 1]],  # O
    [[0, 1, 1], [1, 1, 0]],  # S
    [[1, 1, 0], [0, 1, 1]]  # Z
]

# Tetromino colors
COLORS = [CYAN, MAGENTA, ORANGE, BLUE, YELLOW, GREEN, RED]

class Tetromino:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.shape_idx = random.randint(0, len(SHAPES) - 1)
        self.shape = SHAPES[self.shape_idx]
        self.color = COLORS[self.shape_idx]
        self.rotation = 0

    def rotate(self):
        # Transpose the shape matrix and reverse each row for clockwise rotation
        rows = len(self.shape)
        cols = len(self.shape[0])
        rotated = [[0 for _ in range(rows)] for _ in range(cols)]
        for r in range(rows):
            for c in range(cols):
                rotated[c][rows - 1 - r] = self.shape[r][c]
        return rotated

class TetrisGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('Tetris')
        self.clock = pygame.time.Clock()
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.game_over = False
        self.score = 0

    def new_piece(self):
        return Tetromino(GRID_WIDTH // 2, 0)

    def valid_position(self, piece, x, y, shape=None):
        shape_to_check = shape if shape else piece.shape
        for r, row in enumerate(shape_to_check):
            for c, cell in enumerate(row):
                if cell:
                    if (x + c < 0 or x + c >= GRID_WIDTH or
                        y + r >= GRID_HEIGHT or
                        (y + r >= 0 and self.grid[y + r][x + c])):
                        return False
        return True

    def merge_piece(self):
        for r, row in enumerate(self.current_piece.shape):
            for c, cell in enumerate(row):
                if cell:
                    if 0 <= self.current_piece.y + r < GRID_HEIGHT and 0 <= self.current_piece.x + c < GRID_WIDTH:
                        self.grid[self.current_piece.y + r][self.current_piece.x + c] = self.current_piece.color

    def clear_lines(self):
        lines_to_clear = []
        for r in range(GRID_HEIGHT):
            if all(self.grid[r]):
                lines_to_clear.append(r)

        for line in lines_to_clear:
            del self.grid[line]
            self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
            self.score += 100

    def draw_grid(self):
        for r in range(GRID_HEIGHT):
            for c in range(GRID_WIDTH):
                color = self.grid[r][c]
                if color:
                    pygame.draw.rect(self.screen, color, (c * GRID_SIZE, r * GRID_SIZE, GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(self.screen, WHITE, (c * GRID_SIZE, r * GRID_SIZE, GRID_SIZE, GRID_SIZE), 1)

    def draw_piece(self, piece):
        for r, row in enumerate(piece.shape):
            for c, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, piece.color,
                                     (int((piece.x + c) * GRID_SIZE), int((piece.y + r) * GRID_SIZE), GRID_SIZE, GRID_SIZE))
                    pygame.draw.rect(self.screen, WHITE,
                                     (int((piece.x + c) * GRID_SIZE), int((piece.y + r) * GRID_SIZE), GRID_SIZE, GRID_SIZE), 1)

    def run(self):
        fall_time = 0
        fall_speed = 500  # milliseconds

        while not self.game_over:
            fall_time += self.clock.get_rawtime()
            self.clock.tick()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.game_over = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        if self.valid_position(self.current_piece, self.current_piece.x - 1, self.current_piece.y):
                            self.current_piece.x -= 1
                    elif event.key == pygame.K_RIGHT:
                        if self.valid_position(self.current_piece, self.current_piece.x + 1, self.current_piece.y):
                            self.current_piece.x += 1
                    elif event.key == pygame.K_DOWN:
                        if self.valid_position(self.current_piece, self.current_piece.x, self.current_piece.y + 1):
                            self.current_piece.y += 1
                    elif event.key == pygame.K_UP:
                        rotated_shape = self.current_piece.rotate()
                        if self.valid_position(self.current_piece, self.current_piece.x, self.current_piece.y, rotated_shape):
                            self.current_piece.shape = rotated_shape

            if fall_time > fall_speed:
                fall_time = 0
                if self.valid_position(self.current_piece, self.current_piece.x, self.current_piece.y + 1):
                    self.current_piece.y += 1
                else:
                    self.merge_piece()
                    self.clear_lines()
                    self.current_piece = self.next_piece
                    self.next_piece = self.new_piece()
                    if not self.valid_position(self.current_piece, self.current_piece.x, self.current_piece.y):
                        self.game_over = True

            self.screen.fill(BLACK)
            self.draw_grid()
            self.draw_piece(self.current_piece)
            self.draw_piece(self.next_piece) # Draw next piece for preview
            pygame.display.flip()

        pygame.quit()

if __name__ == "__main__":
    game = TetrisGame()
    game.run()