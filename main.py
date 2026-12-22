from item_class import *


pygame.init()
running = True
screen = pygame.display.set_mode((1000,500))
clock = pygame.time.Clock()
delta_time = clock.tick(60) / 1000


ball_one = Ball(
                screen,
                pygame.Vector2(screen.get_width()/2,0),
                name="ball_one",
                color="red",
                shape="ball",
                radius=10,
                ay=-1
                )

ball_two = Ball(
                screen,
                pygame.Vector2(screen.get_width()/2,screen.get_height() - 10),
                name="ball_two",
                color="green",
                shape="ball",
                radius=10,
                )


while running:
    screen.fill("black")
    # pygame.draw.rect(screen, "green", pygame.Rect(screen.width/2,0, 10, 1080))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    Item.update_pos_all_items()
    Item.detect_collision_all_items()
    pygame.display.update()

        
    delta_time = clock.tick(10) / 1000

print(ball_two.pos)
pygame.quit()
