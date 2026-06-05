import pygame
from character import Character
from constants import LINE_WIDTH, SKELETON_RADIUS


class Skeleton(Character):
    containers = ()

    def __init__(self, x, y, radius=SKELETON_RADIUS, level=1):
        super().__init__(x, y, radius, level)
        self.health = 9 + (2 * level)
        self.combat = False
        self.attack_delay = 0.0

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        if self.combat == True:
            self.attack(dt)

    def take_damage(self, damage):
        self.health -= damage
        self.combat = True
        print(f"{type(self).__name__} health: {self.health}")