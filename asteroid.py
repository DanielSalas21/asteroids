import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()

        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            vel_asteroid_1  = self.velocity.rotate(angle)
            vel_asteroid_2 = self.velocity.rotate(-angle)

            new_radius = self.radius - ASTEROID_MIN_RADIUS

            pos_x, pos_y = self.position[0], self.position[1]

            asteroid_1 = Asteroid(pos_x, pos_y, new_radius)
            asteroid_1.velocity = vel_asteroid_1 * 1.2

            asteroid_2 = Asteroid(pos_x, pos_y, new_radius)
            asteroid_2.velocity = vel_asteroid_2 * 1.2