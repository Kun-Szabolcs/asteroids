from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        asteroid_vel1 = self.velocity.rotate(angle)
        asteroid_vel2 = self.velocity.rotate(-angle)
        new_radious = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radious)
        asteroid1.velocity = asteroid_vel1 * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radious)
        asteroid2.velocity = asteroid_vel2 * 1.2