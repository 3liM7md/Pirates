import pygame
### Currently not in use in the games ###
### However, if you want to add a player object to the game, you can use this class ###
### The player object is a red circle with a white line indicating the direction of the player ###
### The player can move using the WASD and ARROW keys ###
class Player:
    def __init__(self, screen_width, screen_height):
        self.radius = 40
        self.position = pygame.Vector2(screen_width / 2, screen_height / 2)
        self.direction = pygame.Vector2(0,0)

    def draw(self, screen):        
        pygame.draw.circle(screen, "red", (int(self.position.x), int(self.position.y)), self.radius)
        if self.direction.length_squared() > 0:
            endPoint = self.position + self.direction.normalize() * self.radius
            pygame.draw.line(screen,"white",self.position,endPoint,5)

    def rect(self):        
        return pygame.Rect(self.position.x - self.radius, self.position.y - self.radius, self.radius * 2, self.radius * 2)
    
    # WASD and ARROW keys movement for the player
    def move(self, dt, keys, screen_width, screen_height):
        self.direction = pygame.Vector2(0,0)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.position.y -= 350 * dt
            self.direction.y = -1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.position.y += 350 * dt
            self.direction.y = 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.position.x -= 350 * dt
            self.direction.x = -1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.position.x += 350 * dt
            self.direction.x = 1

        # Keeps the player within the screen boundaries
        self.position.x = max(self.radius, min(self.position.x, screen_width - self.radius))
        self.position.y = max(self.radius, min(self.position.y, screen_height - self.radius))