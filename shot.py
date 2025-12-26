import pygame

import circleshape
from constants import LINE_WIDTH


class Shot(circleshape.CircleShape):
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
