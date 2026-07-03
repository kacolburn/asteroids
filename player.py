import pygame
from circleshape import *
from constants import *
from shot import *

# Inherited class for Player objects
class Player(CircleShape):

    def __init__(self, x: float, y: float, radius = PLAYER_RADIUS, shot_timer = 0) -> None:
        super().__init__(x, y, radius)
        self.shot_timer = shot_timer
        self.rotation = 0

# in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)
    
    def rotate(self, dt: float) -> None:
        self.rotation += (PLAYER_TURN_SPEED * dt)
    
    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
    
    def shoot(self, *args) -> None:
        if self.shot_timer > 0:
            return None
        else:
            self.shot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
            player_position = self.position
            new_shot = Shot(x = player_position[0], y = player_position[1])
            shot_unit_vector = pygame.Vector2(0, 1)
            shot_rotated_vector = shot_unit_vector.rotate(self.rotation)
            new_shot.velocity = shot_rotated_vector * PLAYER_SHOOT_SPEED

    def update(self, dt: float) -> None:
        self.shot_timer -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()