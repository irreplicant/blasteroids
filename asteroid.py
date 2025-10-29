from circleshape import CircleShape
from constants import *
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if(self.radius <= ASTEROID_MIN_RADIUS):
            return
        defl = random.uniform(20, 50)
        left_child_v = self.velocity.rotate(defl)
        right_child_v = self.velocity.rotate(-defl)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        
        l_child = Asteroid(self.position.x, self.position.y, new_rad)
        l_child.velocity = left_child_v * 1.2
        
        r_child = Asteroid(self.position.x, self.position.y, new_rad)
        r_child.velocity = right_child_v * 1.2
        
