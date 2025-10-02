# main.py

# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import *



def main():
    "===== Test Environment====="
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    "=====Initialize Pyame====="
    pygame.init
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    "=====Begin Game Loop====="
    clock_object = pygame.time.Clock()
    dt = 0

    run = True

    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2
    player = Player(x, y)

    while run == True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        pygame.Surface.fill(screen, (0, 0, 0))

        dt = clock_object.tick(60) / 1000
        player.update(dt)
        player.draw(screen)
        pygame.display.flip()
        clock_object.tick(60)




if __name__ == "__main__":
    main()
