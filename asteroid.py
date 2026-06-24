from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH,  ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, surface: pygame.Surface) -> None:
        position = self.position
        color = "white"
        radius = self.radius
        width = LINE_WIDTH
        pygame.draw.circle(surface, color, position, radius, width)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand = random.uniform(20, 50)
        new_v1 = self.velocity.rotate(rand)
        new_v2 = self.velocity.rotate(-rand)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_ast_1 = Asteroid(self.position[0], self.position[1], new_radius)
        new_ast_2 = Asteroid(self.position[0], self.position[1], new_radius)
        new_ast_1.velocity = new_v1 * 1.2
        new_ast_2.velocity = new_v2 * 1.2

