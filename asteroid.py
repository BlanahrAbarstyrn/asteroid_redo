# asteroid.py

import pygame
import random
from circleshape import *
from constants import *


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    

    def draw(self, screen):
        # sub-classes must override
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, width=2)


    def update(self, dt):
        # sub-classes must override
        self.position += (self.velocity * dt)


    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        random_angle = random.uniform(20, 50)
        v1 = pygame.math.Vector2.rotate(self.velocity, random_angle)
        v2 = pygame.math.Vector2.rotate(self.velocity, -random_angle)
        new_r = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position.x, self.position.y, new_r)
        a2 = Asteroid(self.position.x, self.position.y, new_r)
        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2
        