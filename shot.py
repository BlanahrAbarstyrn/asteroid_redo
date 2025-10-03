# shot.py

import pygame
from circleshape import *
from constants import *


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.radius = SHOT_RADIUS
    

    def draw(self, screen):
        # sub-classes must override
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, width=5)


    def update(self, dt):
        # sub-classes must override
        self.position += (self.velocity * dt)