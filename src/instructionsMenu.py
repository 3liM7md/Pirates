import pygame

class InstructionsMenu:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        self.instructions_text = [""]
        self.running = True

    def show_background(self):
        # Background image by MIH83 from Pixabay / Image by <a href="https://pixabay.com/users/mih83-464187/?utm_source=link-attribution&utm_medium=referral&utm_campaign=image&utm_content=1675212">M. H.</a> from <a href="https://pixabay.com//?utm_source=link-attribution&utm_medium=referral&utm_campaign=image&utm_content=1675212">Pixabay</a>
        background = pygame.image.load("assets/backgrounds/instructions_background.jpeg") # Background image
        background = pygame.transform.scale(background,(1280,720))
        self.screen.blit(background,(0,0))
    
    def show_logo(self):
        logo = pygame.image.load("assets/NCiL_Logo.png") # Logo image
        logo = pygame.transform.scale(logo,(200,200)) # Logo scale
        x_pos, y_pos = self.screen_width // 2, self.screen_height // 6
        logo_rect = logo.get_rect(center=(x_pos, y_pos)) # Logo position
        self.screen.blit(logo, logo_rect)

    def set_text(self, text):
        self.instructions_text = text

    def get_text(self):
        return self.instructions_text

    def show_text(self):
        title_font = pygame.font.Font(None, 55)
        title_text = title_font.render("Game Instructions", True, (255, 0, 0))
        title_x_pos, title_y_pos = self.screen_width // 2, 255
        title_rect = title_text.get_rect(center=(title_x_pos, title_y_pos))
        self.screen.blit(title_text, title_rect)
    
        instructions_font = pygame.font.Font(None, 35) # Font style and size
        instructions_text = self.get_text() # Text in quotes, separated by commas
        text_x_pos, text_y_pos = self.screen_width // 2, 300 # Text position
        for line in instructions_text: # For each line of text, render it and set the distance between each line
            text_surface = instructions_font.render(line, True, (0, 0, 0)) # Text colour
            text_rect = text_surface.get_rect(center=(text_x_pos, text_y_pos))
            self.screen.blit(text_surface, text_rect)
            text_y_pos += 50 # Distance between each line of text

    # Button to start the game and go to the next screen
    def start_button(self):
        button_width, button_height = 200, 50
        x_pos = (self.screen_width - button_width) // 2 # x_pos calculates the center of the horizontal axis.
        y_pos = 600  # y_pos is the distance from the top of the screen.
        button_rect = pygame.Rect(x_pos, y_pos, button_width, button_height) 
        button_font = pygame.font.Font(None, 30)
        button_text = button_font.render("Start Game", True, (255,255,255))
        button_text_rect = button_text.get_rect(center=button_rect.center)
        return button_rect, button_text, button_text_rect

    # Display the instructions until application is closed or player presses the "Start Game" button.
    def run_status(self, button_rect, button_text, button_text_rect):
        self.running = True
        while self.running:
            mouse_pos = pygame.mouse.get_pos() # Get position of the mouse
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1): # If the button is clicked, close the instructions menu
                    if button_rect.collidepoint(mouse_pos):
                        self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN: # Pressing Enter/Return can be used to close the menu
                    self.running = False
            if button_rect.collidepoint(mouse_pos): # Change colour of button when hovered
                pygame.draw.rect(self.screen, (255, 0, 0), button_rect) 
                self.screen.blit(button_text, button_text_rect)
                pygame.display.flip()
            else: # Change colour of button when NOT hovered
                pygame.draw.rect(self.screen, (175, 0, 0), button_rect) 
                self.screen.blit(button_text, button_text_rect)
                pygame.display.flip()

    def display(self):
        self.show_background()
        self.show_logo()
        self.show_text()
        button_rect, button_text, button_text_rect = self.start_button()
        self.run_status(button_rect, button_text, button_text_rect)