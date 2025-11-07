import pygame
import random
from logger import log_event
from constants import*
from circleshape import*

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen, (100,30,100), self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity*dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle1 = random.uniform(20, 100)
            a = self.velocity.rotate(angle1)
            b = self.velocity.rotate(-angle1)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid1.velocity = a*1.2
            asteroid2 = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid2.velocity = b*1.2
