# scoreTracker.py
import pygame

class ScoreTracker:
    def __init__(self):
        self.score = 0
        self.timer_duration = 10000  # 10 seconds in milliseconds
        self.timer_start_time = None
        self.timer_paused_time = None
        self.timer_running = False
        self.score_count = 0  # Counter to keep track of score attempts
        self.MAX_SCORE_COUNT = 6

    def add_points(self, points):
        if self.score_count <= self.MAX_SCORE_COUNT:  # Limit score attempts to 6 times
            self.score += points
            self.score_count += 1
            if self.score_count > self.MAX_SCORE_COUNT:
                self.stop_timer()

    def get_score(self):
        return self.score
    
    def get_score_count(self):
        return self.score_count
    
    def get_max_score_count(self):
        return self.MAX_SCORE_COUNT

    def display_score(self, screen):
        font = pygame.font.Font(None, 36)
        if self.score_count < self.MAX_SCORE_COUNT:
            score_text = f"Score: {self.score}"
        else:
            score_text = f"Final Score: {self.score}"

        text_surface = font.render(score_text, True, (0, 255, 0))
        text_rect = text_surface.get_rect()
        text_rect.midtop = (screen.get_width() // 2, screen.get_height() * 0.4)  # Adjust position as needed
        screen.blit(text_surface, text_rect)

    def prompt_start_message(self,screen):
        font = pygame.font.Font(None, 72)
        text = "Press 'K' to start the game"
        text_surface = font.render(text, True, (255, 0, 0))
        text_rect = text_surface.get_rect()
        text_rect.midtop = (screen.get_width() // 2, screen.get_height() * 0.35)  # Adjust position as needed
        screen.blit(text_surface, text_rect)

    ### Timer methods ###
    def start_timer(self):
        self.timer_start_time = pygame.time.get_ticks()
        self.timer_running = True

    def stop_timer(self):
        self.timer_running = False

    def pause_timer(self):
        if self.timer_running:
            # Stores the time when paused
            self.timer_paused_time = pygame.time.get_ticks()
            self.timer_running = False

    def resume_timer(self):
        if self.timer_paused_time is not None:
            # Resumes timerby adjusting start time based on duration paused
            pause_duration = pygame.time.get_ticks() - self.timer_paused_time
            self.timer_start_time += pause_duration
            self.timer_paused_time = None
            self.timer_running = True

    def update_timer(self):
        if self.timer_running:
            current_time = pygame.time.get_ticks()
            # Takes paused time into account when updating timer
            if self.timer_paused_time is not None:
                pause_duration = current_time - self.timer_paused_time
                self.timer_start_time += pause_duration
                self.timer_paused_time = None
            time_elapsed = pygame.time.get_ticks() - self.timer_start_time
            time_remaining = max(0, self.timer_duration - time_elapsed)  # Remaining time in milliseconds
            if time_remaining == 0:
                self.stop_timer() 
            return time_remaining  # Return remaining time in milliseconds
        return 0

    def calculate_points(self):
        if self.timer_running:
            time_elapsed = pygame.time.get_ticks() - self.timer_start_time
            time_remaining = max(0, self.timer_duration - time_elapsed)  # Remaining time in milliseconds
            points = int((time_remaining / self.timer_duration) * 100)  # Adjust the scoring formula as needed
            return points
        return 0
    
    def display_timer(self, screen):
        if self.score_count < self.MAX_SCORE_COUNT:  # Only display timer if attempts are not used up
            time_left = self.update_timer() / 1000  # Convert milliseconds to seconds
            seconds = int(time_left)
            milliseconds = int((time_left - seconds) * 10)  # Extract 1 decimal place
            font = pygame.font.Font(None, 36)
            time_text = f"Time Left: {seconds}.{milliseconds:01d} s"
            text_surface = font.render(time_text, True, (0, 255, 0))
            text_rect = text_surface.get_rect()
            text_rect.midtop = (screen.get_width() // 2, screen.get_height()* 0.45)  # Adjust position as needed
            screen.blit(text_surface, text_rect)
