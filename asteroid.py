import pygame
import random
from circleshape import *
from constants import *
from logger import log_event

# Inherited class for Asteroid objects
class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            split_angle = random.uniform(20, 50)
            split_velocity1 = self.velocity.rotate(split_angle)
            split_velocity2 = self.velocity.rotate(-split_angle)
            split_radius = self.radius - ASTEROID_MIN_RADIUS
            split_asteroid1 = Asteroid(x = self.position[0], y = self.position[1], radius = split_radius)
            split_asteroid1.velocity = split_velocity1*1.2
            split_asteroid2 = Asteroid(x = self.position[0], y = self.position[1], radius = split_radius)
            split_asteroid2.velocity = split_velocity2*1.2
