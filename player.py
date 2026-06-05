from character import Character
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, MELEE_ATTACK_COOLDOWN
import pygame


class Player(Character):
    def __init__(self, x, y, level):
        super().__init__(x, y, PLAYER_RADIUS, level)
        self.rotation = 0
        self.combat = False
        self.attack_delay = 0
        self.flash_timer = 0.0
        self.health = 75 + (level * 10)
    
    def draw(self, screen):
        points = self.triangle()
        color = "red" if self.flash_timer > 0 else "white" #for test/feedback for the attack
        pygame.draw.polygon(screen, color, points, LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += (PLAYER_TURN_SPEED * dt)

    def move(self, dt):
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    
    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-dt)
        
        if self.flash_timer > 0:
            self.flash_timer -= dt
        
        if self.combat:
            self.attack(dt)
    
    def toggle_combat(self):
        self.combat = not self.combat

    def attack(self, dt):
        if self.attack_delay > 0:
            self.attack_delay -= dt
        else:
            self.flash_timer = .2
            for target in self.targets:
                if self.melee_hits(target) == True:
                    self.attack_delay = MELEE_ATTACK_COOLDOWN
                    damage = self.calculate_damage()
                    target.take_damage(damage)

#Triangle to represent the player    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]