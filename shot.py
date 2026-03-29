from constants import SHOT_RADIUS
from circleshape import CircleShape
import pygame
class Shot(CircleShape):
    def __init__(self, position, velocity):
        super().__init__(position, velocity, radius=SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt