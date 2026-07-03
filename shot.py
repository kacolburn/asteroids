import pygame
from circleshape import *
from constants import *
from player import *

# Inherited class for Asteroid objects
class Shot(CircleShape):

    def __init__(self, x: float, y: float, radius=SHOT_RADIUS) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)