import pygame
from item_class import *
import json



pygame.init()
running = True
screen = pygame.display.set_mode((1920,1080))
clock = pygame.time.Clock()
delta_time = clock.tick(60) / 1000
# pos_of_ball_one = pygame.Vector2(screen.height/screen., screen.width/2)



ball_one = Ball(
                screen,
                pygame.Vector2(5,screen.height/2),
                name="ball_one",
                color="red",
                shape="ball",
                radius=10,
                )


while running:
    screen.fill("black")
    pygame.draw.rect(screen, "green", pygame.Rect(screen.width/2,0, 10, 1080))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False



    Item.update_pos()
    print(Item.all_items)
    pygame.display.update()
        
    delta_time = clock.tick(120) / 1000


pygame.quit()
