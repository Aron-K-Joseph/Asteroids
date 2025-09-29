import pygame
from constants import *
from circleshape import *
import random

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
        

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
       
        self.kill()
        
        if(self.radius >= ASTEROID_MIN_RADIUS):
            angle = random.uniform(20,50)
            print(angle)
            #self.velocity.rotate(self.rotation)
            vector1 = self.velocity.rotate(angle)
            vector2 = self.velocity.rotate(-angle) 
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            
            asteroid1 = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid2 = Asteroid(self.position.x,self.position.y,new_radius)
            vector1*=1.2
            asteroid1.velocity = vector1
            asteroid2.velocity = vector2
            