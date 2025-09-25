import pygame
from circleshape import CircleShape
from constants import *

SHOT_RADIUS = 5  # Add this to constants.py if you prefer

class Shot(CircleShape):
    containers = ()

    def __init__(self, x, y, velocity):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = pygame.Vector2(velocity)
        for group in self.containers:
            group.add(self)

    def update(self, dt):
        self.position += self.velocity * dt

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 0, 0), self.position, self.radius)
