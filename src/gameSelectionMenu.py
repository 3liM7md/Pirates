import pygame

class GameSelectionMenu:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = pygame.display.set_mode((screen_width, screen_height))

    def display(self): # Placeholder
        font = pygame.font.Font(None, 72)
        game_1_option = "Press 1 for Demo Game"
        text_surface = font.render(game_1_option, True, (255, 255, 255))
        text_rect = text_surface.get_rect()
        text_rect.midtop = (self.screen.get_width() // 2, self.screen.get_height() * 0.35)  # Adjust position as needed
        self.screen.blit(text_surface, text_rect)