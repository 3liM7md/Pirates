import pygame
from pirate import Pirate
from scoreTracker import ScoreTracker
from gameBackground import GameBackground
from instructionsMenu import InstructionsMenu
from pauseMenu import PauseMenu

class GameDemo:
    def __init__(self, screen_width, screen_height, screen, clock):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = screen
        self.clock = clock
        self.running = True

    def display_instructions(self):
        # Initialize instructions menu
        instructions = InstructionsMenu(self.screen_width, self.screen_height)

        # Set instructions text and display the instructions screen
        instructionsText = ["In this experiment we are looking for neural markers of attention",
                            "You will see 6 locations on the screen, arranged in a circle",
                            "At the start of each trial, you will see one location highlighted with a purple square",
                            "Keep your attention focused there, until the images disappear, and you see a + symbol.",
                            "After that, you will see a purple square at a new location, and you should focus your attention there.",
                            "At the end, there will be a short survey about your experience."]
        instructions.set_text(instructionsText)
        instructions.display()

    def start_game(self):
        pygame.display.set_caption('Game 1')    

        # Initialize pirate, score tracker, and game background
        pirate = Pirate(self.screen)
        score_tracker = ScoreTracker()
        game_background = GameBackground(self.screen_width, self.screen_height)
        pause_menu = PauseMenu(self.screen)

        game_started = False
        self.running = True
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE: # Pause timer and open pause menu
                        score_tracker.pause_timer()
                        chosenOption = pause_menu.display()
                        if chosenOption == "Resume": # Resume game
                            score_tracker.resume_timer()
                        elif chosenOption == "Return": # Return to game selection menu
                            self.running = False
                            return "Return"
                        elif chosenOption == "Quit": # Quit the application
                            self.running = False
                            return "Quit"
                    elif not game_started and event.key == pygame.K_k:
                        # Start the game when 'K' is pressed
                        score_tracker.start_timer()
                        game_started = True
                    elif game_started and score_tracker.get_score_count() < score_tracker.get_max_score_count() and score_tracker.update_timer() != 0:
                        # If the event key pressed matches those within pirate_selection(), then add/calculate points
                        if event.key == pirate.pirate_selection(event):
                            score_tracker.add_points(score_tracker.calculate_points())  
                            score_tracker.start_timer()
        
            self.screen.fill((0,0,0))

            game_background.show_background()
            pirate.draw()
            pirate.display_selection_message()

            if not game_started:
                score_tracker.prompt_start_message(self.screen)
            else:
                score_tracker.display_score(self.screen)    
                score_tracker.display_timer(self.screen)
            
            pygame.display.flip()
            self.clock.tick(60) / 1000

pygame.quit()

        