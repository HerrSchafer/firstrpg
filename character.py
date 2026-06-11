import pygame
from constants import WEAPON_LENGTH, MELEE_ATTACK_COOLDOWN

#Base class for game objects
class Character(pygame.sprite.Sprite):
    containters: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float, level: int) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()
    
        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius
        self.level = level

    def draw(self, screen: pygame.Surface) -> None:
        #Must override
        pass

    def update(self, dt: float) -> None:
        #Must override
        pass

    def melee_hits(self, other):
        return self.radius + WEAPON_LENGTH + other.radius >= self.position.distance_to(other.position)

    def take_damage(self, damage):
        self.current_health -= damage
        print(f"{type(self).__name__} health: {self.current_health}")

    def calculate_damage(self):
        self.damage = self.level + 2
        return self.damage
    
    def attack(self, dt):
        if self.attack_delay > 0:
            self.attack_delay -= dt
        else:
            for target in self.targets:
                if self.melee_hits(target) == True:
                    self.attack_delay = MELEE_ATTACK_COOLDOWN
                    damage = self.calculate_damage()
                    target.take_damage(damage)
    
    def stat_box(self):
        pass
        #Create a physical box
        #Inside this box will have:
            #Name
            #Max Health
            #Current Health
            #If things like Mana are implemented, they'll be shown here
        #This is to be used in the main to show on the screen, so i dont' need to use the terminal
        #Would be used so that if you click on someone it pulls this to a spot.