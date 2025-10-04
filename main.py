# main.py

# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *


def main():
    #===== Test Environment=====
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    #=====Initialize Pygame=====
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock_object = pygame.time.Clock()
    dt = 0

    run = True

    #=====Group Variables=====
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()


    #=====Begin Game Loop====="

    while run == True:
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        pygame.Surface.fill(screen, (0, 0, 0))

        dt = clock_object.tick(60) / 1000

        updatable.update(dt)
        #player.update(dt)

        for drawable_object in drawable:
            drawable_object.draw(screen)
        #player.draw(screen)

        for asteroid in asteroids:
            if player.collision(asteroid):
                print("Game Over!")
                run = False
            for shot in shots:
                if asteroid.collision(shot):
                    asteroid.split()
                    shot.kill()

        pygame.display.flip()
        clock_object.tick(60)

    pygame.quit()


#=====Run Game=====

if __name__ == "__main__":
    main()
