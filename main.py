import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable, drawable = pygame.sprite.Group(), pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        
        clock = pygame.time.Clock()
        dt = 0


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            for draw in drawable:
                draw.draw(screen)
        
        screen.fill("black")
        for draw in drawable:
            draw.draw(screen)
        # drawable.draw(screen)
        pygame.display.flip()
        time = clock.tick(60)
        dt = time / 1000
        updatable.update(dt)

if __name__ == "__main__":
    main()
