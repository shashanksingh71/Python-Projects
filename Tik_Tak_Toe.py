#!/usr/bin/env python
# coding: utf-8

# Importing necessary libraries
import pygame
import math

# Initialize the pygame library
pygame.init()

# Screen settings
SCREEN_WIDTH = 300  # Width of the game window
GRID_SIZE = 3     # Number of rows and columns in the game grid
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_WIDTH))  # Create the game window
pygame.display.set_caption("TicTacToe")       # Set the window title

# Define color constants
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Load images for X and O
X_IMAGE = pygame.transform.scale(pygame.image.load("x.png"), (80, 80))
O_IMAGE = pygame.transform.scale(pygame.image.load("o.png"), (80, 80))

# Define the font for end game messages
END_FONT = pygame.font.SysFont('arial', 40)

# Function to draw the game grid
def draw_grid():
    gap = SCREEN_WIDTH // GRID_SIZE

    # Starting points
    x = 0
    y = 0

    for i in range(GRID_SIZE):
        x = i * gap

        pygame.draw.line(window, GRAY, (x, 0), (x, SCREEN_WIDTH), 3)
        pygame.draw.line(window, GRAY, (0, x), (SCREEN_WIDTH, x), 3)

# Function to initialize the game grid
def initialize_grid():
    distance_to_center = SCREEN_WIDTH // GRID_SIZE // 2

    # Initializing the array
    game_grid = [[None, None, None], [None, None, None], [None, None, None]]

    for i in range(len(game_grid)):
        for j in range(len(game_grid[i])):
            x = distance_to_center * (2 * j + 1)
            y = distance_to_center * (2 * i + 1)

            # Adding center coordinates
            game_grid[i][j] = (x, y, "", True)

    return game_grid

# Function to handle player clicks
def handle_click(game_grid):
    global x_turn, o_turn, images

    # Mouse position
    mouse_x, mouse_y = pygame.mouse.get_pos()

    for i in range(len(game_grid)):
        for j in range(len(game_grid[i])):
            x, y, char, can_play = game_grid[i][j]

            # Distance between mouse and the center of the square
            distance = math.sqrt((x - mouse_x) ** 2 + (y - mouse_y) ** 2)

            # If it's inside the square and the square is playable
            if distance < SCREEN_WIDTH // GRID_SIZE // 2 and can_play:
                if x_turn:  # If it's X's turn
                    images.append((x, y, X_IMAGE))
                    x_turn = False
                    o_turn = True
                    game_grid[i][j] = (x, y, 'x', False)

                elif o_turn:  # If it's O's turn
                    images.append((x, y, O_IMAGE))
                    x_turn = True
                    o_turn = False
                    game_grid[i][j] = (x, y, 'o', False)

# Function to check if someone has won
def has_won(game_grid):
    # Checking rows
    for row in range(len(game_grid)):
        if (game_grid[row][0][2] == game_grid[row][1][2] == game_grid[row][2][2]) and game_grid[row][0][2] != "":
            display_message(game_grid[row][0][2].upper() + " has won!")
            return True

    # Checking columns
    for col in range(len(game_grid)):
        if (game_grid[0][col][2] == game_grid[1][col][2] == game_grid[2][col][2]) and game_grid[0][col][2] != "":
            display_message(game_grid[0][col][2].upper() + " has won!")
            return True

    # Checking main diagonal
    if (game_grid[0][0][2] == game_grid[1][1][2] == game_grid[2][2][2]) and game_grid[0][0][2] != "":
        display_message(game_grid[0][0][2].upper() + " has won!")
        return True

    # Checking reverse diagonal
    if (game_grid[0][2][2] == game_grid[1][1][2] == game_grid[2][0][2]) and game_grid[0][2][2] != "":
        display_message(game_grid[0][2][2].upper() + " has won!")
        return True

    return False

# Function to check if the game has ended in a draw
def has_drawn(game_grid):
    for i in range(len(game_grid)):
        for j in range(len(game_grid[i])):
            if game_grid[i][j][2] == "":
                return False

    display_message("It's a draw!")
    return True

# Function to display end game messages
def display_message(content):
    pygame.time.delay(500)
    window.fill(WHITE)
    end_text = END_FONT.render(content, 1, BLACK)
    window.blit(end_text, ((SCREEN_WIDTH - end_text.get_width()) // 2, (SCREEN_WIDTH - end_text.get_height()) // 2))
    pygame.display.update()
    pygame.time.delay(3000)

# Function to render the game
def render_game():
    window.fill(WHITE)
    draw_grid()

    # Drawing X's and O's
    for image in images:
        x, y, IMAGE = image
        window.blit(IMAGE, (x - IMAGE.get_width() // 2, y - IMAGE.get_height() // 2))

    pygame.display.update()

# Main game loop
def main_game():
    global x_turn, o_turn, images, draw

    images = []
    draw = False

    run = True

    x_turn = True
    o_turn = False

    game_grid = initialize_grid()

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                handle_click(game_grid)

        render_game()

        if has_won(game_grid) or has_drawn(game_grid):
            run = False

# Start the game
while True:
    if __name__ == '__main__':
        main_game()
