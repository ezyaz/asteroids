import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(surface=screen,
                            color='white',
                            center=self.position,
                            radius=self.radius,
                            width=LINE_WIDTH)
        
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        # Else spawn 2 smaller asteroids here
        log_event("asteroid_split")
        new_angle = random.uniform(20.00, 50.00)
        asteroid1_vector = self.velocity.rotate(new_angle)
        asteroid2_vector = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = asteroid1_vector * 1.2
        asteroid2.velocity = asteroid2_vector * 1.2