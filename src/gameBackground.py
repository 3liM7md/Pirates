import pygame

class GameBackground:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = pygame.display.set_mode((screen_width, screen_height))

    # Background image for the main game screen
    def show_background(self):
        background = pygame.transform.scale(pygame.image.load("assets/backgrounds/game_background.png"), (self.screen_width,self.screen_height))
        background_rect = background.get_rect()
        background_rect.center = self.screen.get_rect().center
        self.screen.blit(background,background_rect)