import pygame
from scoreTracker import ScoreTracker

class PauseMenu:
    def __init__(self, screen):
        self.screen = screen
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        self.font = pygame.font.Font(None, 60)
        self.menu_options = ["Resume", "Return", "Quit"]
        self.selected_option = 0
        self.running = True
        # Background image by MIH83 from Pixabay / Image by <a href="https://pixabay.com/users/mih83-464187/?utm_source=link-attribution&utm_medium=referral&utm_campaign=image&utm_content=1675212">M. H.</a> from <a href="https://pixabay.com//?utm_source=link-attribution&utm_medium=referral&utm_campaign=image&utm_content=1675212">Pixabay</a>
        self.background = pygame.image.load("assets/backgrounds/instructions_background.jpeg")

    def display(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    pygame.quit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        self.selected_option = (self.selected_option + 1) % len(self.menu_options)
                    elif event.key == pygame.K_UP:
                        self.selected_option = (self.selected_option - 1) % len(self.menu_options)
                    elif event.key == pygame.K_RETURN:
                        return self.handle_selection()
            self.update_display()

    def update_display(self):
        self.background = pygame.transform.scale(self.background, (self.screen_width, self.screen_height))
        self.screen.blit(self.background, (0, 0))
        text_x_pos, text_y_pos = self.screen_width // 2, self.screen_height // 3
        for i, option in enumerate(self.menu_options):
            colour = (255, 0, 0) if i == self.selected_option else (0, 0, 0)
            text_surface = self.font.render(option, True, colour)
            text_rect = text_surface.get_rect(center=(text_x_pos, text_y_pos))
            text_y_pos += 60
            self.screen.blit(text_surface, text_rect)
        pygame.display.flip()

    def handle_selection(self):
        if self.selected_option == 0:  # Resume
            return "Resume"
        elif self.selected_option == 1:  # Return to game selection menu
            self.running = False
            return "Return"
        elif self.selected_option == 2:  # Quit application
            self.running = False
            return "Quit"
