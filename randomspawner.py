import pygame
import random

class RandomSpawner(pygame.sprite.Sprite):
    def __init__(
        self,
        group,
        object_factory,
        spawn_rate,
        max_objects,
        x_min,
        x_max,
        y_min,
        y_max,
    ):
        self.group = group
        self.object_factory = object_factory
        self.spawn_rate = spawn_rate
        self.max_objects = max_objects
        self.x_min = x_min
        self.x_max = x_max
        self.y_min = y_min
        self.y_max = y_max
        self.timer = 0.0

    def random_position(self):
        return pygame.Vector2(
            random.uniform(self.x_min, self.x_max),
            random.uniform(self.y_min, self.y_max),
        )

    def spawn(self):
        position = self.random_position()
        obj = self.object_factory(position.x, position.y)
        self.group.add(obj)

    def update(self, dt):
        self.timer += dt

        if self.timer >= self.spawn_rate and len(self.group) < self.max_objects:
            self.spawn()
            self.timer = 0.0
