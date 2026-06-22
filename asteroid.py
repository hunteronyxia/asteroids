import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self, asteroid):
        asteroid.kill()
        if asteroid.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        vector_1 = pygame.Vector2(asteroid.velocity).rotate(angle)
        vector_2 = pygame.Vector2(asteroid.velocity).rotate(-angle)
        radius = asteroid.radius / 2
        asteroid_1 = Asteroid(asteroid.position.x, asteroid.position.y, radius)
        asteroid_1.velocity = vector_1 * 1.2
        asteroid_2 = Asteroid(asteroid.position.x, asteroid.position.y, radius)
        asteroid_2.velocity = vector_2 * 1.2