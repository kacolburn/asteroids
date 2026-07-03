import pygame
from constants import *
from logger import log_state
from circleshape import *
from player import *

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    asteroids_clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    player1 = Player(x = SCREEN_WIDTH/2, y= SCREEN_HEIGHT/2)

    while True:
        log_state()
        for event in pygame.event.get():
            pass
        screen.fill("black")
        updatable.update(dt)
        for thing in drawable:
            thing.draw(screen)
        pygame.display.update()
        dt = asteroids_clock.tick(60)/1000
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

    
if __name__ == "__main__":
    main()
