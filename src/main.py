import pygame
from gameSelectionMenu import GameSelectionMenu
from minigames.gameDemo import GameDemo

# Initialize setup
pygame.init()

# Set window properties
pygame.display.set_caption('Pirate PCI')
screen_width, screen_height = 1280, 720 # Declaring screen dimensions (width, height)
screen = pygame.display.set_mode((screen_width, screen_height))

clock = pygame.time.Clock()
running = True
dt = 0

# Initialize games
selection_menu = GameSelectionMenu(screen_width, screen_height)
demo = GameDemo(screen_width, screen_height, screen, clock)

# Game states
GAME_STATE_MENU = 0 # Game selection menu
GAME_STATE_DEMO = 1 # Demo Game

current_game_state = GAME_STATE_MENU

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
        elif event.type == pygame.KEYDOWN:
            if current_game_state == GAME_STATE_MENU:
                if event.key == pygame.K_1:
                    current_game_state = GAME_STATE_DEMO

    screen.fill((0,0,0))

    if current_game_state == GAME_STATE_MENU:
        selection_menu.display()
    elif current_game_state == GAME_STATE_DEMO:
        demo.display_instructions()
        status = demo.start_game()
        if status == "Return": # Return to game selection menu
            current_game_state = GAME_STATE_MENU
        elif status == "Quit": # Quit the application
            running = False
    
    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()
