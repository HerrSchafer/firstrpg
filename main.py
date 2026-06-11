import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state
from player import Player
from skeleton import Skeleton
from randomspawner import RandomSpawner
from statpanel import StatPanel
import sys


def main():
    print("Welcome to my First RPG: firstrpg Version 2.6.1!")

    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    #Create the window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    my_font = pygame.font.SysFont("Magneto", 30) #create text font and size

    #Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    skeletons = pygame.sprite.Group()
    skelespawner = RandomSpawner(group=skeletons,
        object_factory=Skeleton,
        spawn_rate=1.0,
        max_objects=10,
        x_min=0,
        x_max=SCREEN_WIDTH,
        y_min=0,
        y_max=SCREEN_HEIGHT / 2,)

    Player.containers = (updatable, drawable)
    Skeleton.containers = (updatable, drawable, skeletons)
    
    #Instatiate Player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 1, 0)
    player.targets = skeletons

    player_panel = StatPanel(10, 10, 220, 110, player)
    target_panel = StatPanel(10, 130, 220, 110)
    #Set game loop
    while True:

        #1. Check for player input/events
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_f:
                    player.toggle_combat()

        #2. Draw to the screen
        screen.fill("black")
        updatable.update(dt)
        skelespawner.update(dt)
        

        for skeleton in skeletons:
            skeleton.targets = [player]
            if skeleton.current_health <=0:
                print("skeleton killed")
                player.get_experience(skeleton.award_experience())
                skeleton.kill()

        if player.current_health <=0:
                print("You died")
                sys.exit()                      

        #3. Refresh the display
        for object in drawable:
            object.draw(screen)
            
        player_panel.draw(screen)
        target_panel.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
