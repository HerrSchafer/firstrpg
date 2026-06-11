import pygame

class StatPanel:
    def __init__(self, x, y, width, height, target=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.target = target
        self.font = pygame.font.Font(None, 28)
        self.bg_color = "black"
        self.border_color = "white"
        self.text_color = "white"
        self.padding = 10
        self.line_height = 25

    def set_target(self, target):
        self.target = target

    def draw(self, screen):
        pygame.draw.rect(screen, self.bg_color, self.rect)
        pygame.draw.rect(screen, self.border_color, self.rect, 2)

        if self.target is None:
            return

        lines = [
            f"Name: {self.target.name}",
            f"Level: {self.target.level}",
            f"HP: {self.target.current_health}/{self.target.max_health}",
        ]

        for i, line in enumerate(lines):
            text = self.font.render(line, True, self.text_color)
            text_x = self.rect.x + self.padding
            text_y = self.rect.y + self.padding + (i * self.line_height)
            screen.blit(text, (text_x, text_y))