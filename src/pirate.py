import pygame
import os
from scoreTracker import ScoreTracker

# This class is responsible for drawing pirates on the screen. Relative values are used to position the pirates on the screen
class Pirate:
    pirate_positions = [
        ("pirate1", 0, 0, 0.2, 0.2, "pirate1.png"),
        ("pirate2", 0.8, 0, 0.2, 0.2, "pirate2.png"),
        ("pirate3", 0, 0.8, 0.2, 0.2, "pirate3.png"),
        ("pirate4", 0.8, 0.8, 0.2, 0.2, "pirate4.png"),
        ("pirate5", 0.4, 0, 0.2, 0.2, "pirate5.png"),
        ("pirate6", 0.4, 0.8, 0.2, 0.2, "pirate6.png")
    ]

    def __init__(self, screen):
        self.screen = screen
        self.selected_pirate = None
        self.score_tracker = ScoreTracker()

    # This method draws a pirate on the screen
    def draw_pirate(self, rel_x, rel_y, rel_width, rel_height, image_path):
        screen_width, screen_height = self.screen.get_size()

        # Calculate the size and position of the pirate image
        pirate_width = int(screen_width * rel_width)
        pirate_height = int(screen_height * rel_height)
        pirate_x = int(screen_width * rel_x)
        pirate_y = int(screen_height * rel_y)

        # Load the pirate image
        pirate_image = pygame.image.load(os.path.join("assets/pirates", image_path))
        pirate_image = pygame.transform.scale(pirate_image, (pirate_width, pirate_height))

        # Draw the pirate image on the screen
        self.screen.blit(pirate_image, (pirate_x, pirate_y))

        return pygame.Rect(pirate_x, pirate_y, pirate_width, pirate_height)

    # This method creates and displays all pirates defined in the class attribute on the screen in a single line
    def draw(self):
        for pirate_info in self.pirate_positions:
            name, rel_x, rel_y, rel_width, rel_height, image_path = pirate_info
            self.draw_pirate(rel_x, rel_y, rel_width, rel_height, image_path)

    # Sets the currently selected pirate using the pirate's id (position in array)
    def set_selected_pirate(self, pirate_id):
        self.selected_pirate = self.pirate_positions[pirate_id]
    
    # Returns the pirate that is currently selected
    def get_selected_pirate(self):
        return self.selected_pirate

    # When a user presses a number key from 1-6, it sets the currently selected pirate and then returns the key pressed
    def pirate_selection(self, event):
        if event.key == pygame.K_1:
            self.set_selected_pirate(0)
            return pygame.K_1
        elif event.key == pygame.K_2:
            self.set_selected_pirate(1)
            return pygame.K_2
        elif event.key == pygame.K_3:
            self.set_selected_pirate(2)
            return pygame.K_3
        elif event.key == pygame.K_4:
            self.set_selected_pirate(3)
            return pygame.K_4
        elif event.key == pygame.K_5:
            self.set_selected_pirate(4)
            return pygame.K_5
        elif event.key == pygame.K_6:
            self.set_selected_pirate(5)
            return pygame.K_6

    # Creates a message to show the currently selected pirate
    def display_selection_message(self):
        if self.selected_pirate is not None:
            font = pygame.font.Font(None, 36)
            text = font.render(f"Selected {self.selected_pirate[0]}", True, (0,255,0))
            text_rect = text.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() // 3))
            self.screen.blit(text, text_rect)
