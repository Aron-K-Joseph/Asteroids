import pygame
from player import *
from constants import *
from asteroid import *
from asteroidfield import *
from circleshape import *
from shot import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable,drawable)
    Asteroid.containers = (updatable,drawable,asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable,drawable,shots)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()
        

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        
        
        updatable.update(dt)
        for thing in drawable:
            thing.draw(screen)
        
        for asteroid in asteroids:
            for shot in shots:
                if(shot.check_collision(asteroid)):
                    
                    shot.kill()
                    asteroid.split()

        
        for thing in asteroids:
            if(thing.check_collision(player)):
                print("Game over")
                return
        clock.tick()
        dt = clock.tick(60)/1000
        pygame.display.flip() 

if __name__ == "__main__":
    main()
