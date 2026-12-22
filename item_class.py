from __future__ import annotations
import pygame
import error_classes as errors

class Item:
    all_items = []
    all_balls = []
    item_types = ["ball"]




    def __init__(self, screen, pos, name, shape, color="red", radius=None,ay:int=0,ax:int=0):
        self.shape = shape
        if shape in Item.item_types:
            if shape == "ball":
                if radius is not None:
                    pygame.draw.circle(screen, color, pos, radius)
                    self.radius = radius
                    self.color = color
                    Item.all_balls.append(self)
                else:
                    raise errors.NoneRadiusError()
        self.pos: pygame.math.Vector2 = pos
        self.name = name
        self.screen = screen

        self.ax = ax
        self.ay = ay
        self.vx = 0
        self.vy = 0

        Item.all_items.append(self)

    @staticmethod
    def update_pos_all_items() :
        for item in Item.all_items:
            item.update_pos()
    @staticmethod
    def detect_collision_all_items() -> None:
        for ball1 in Item.all_balls:
            for ball2 in Item.all_balls:
                if ball1 != ball2:
                    collision = ball1.detect_collision_circle_v_circle(ball2)
                    if collision:
                        ball1.full_stop_collide(ball2)
                        print("Full stop ran")

    @staticmethod
    def detect_collision_one_for_all_ball(c1) -> bool:
        for c2 in Item.all_items:
            if c2.shape == "ball" and c1 != c2:
                if c1.detect_collision_circle_v_circle(c2):
                    c1.full_stop_collide(c2)
                    return True
        return False





class Ball(Item):

    def redraw(self):
        pygame.draw.circle(self.screen,self.color,self.pos,self.radius)

    def move(self, x, y):
        self.pos.x = x
        self.pos.y = y

    def update_pos(self):
        self.vx += self.ax
        self.vy -= self.ay
        for x in range(abs(self.vx)):
            if self.vx < 0:
                self.pos.x -= 1
            else:
                self.pos.x += 1
            print(self.pos.x)
            if Item.detect_collision_one_for_all_ball(self):
                print("for loop broke")
                break
            self.redraw()
        for y in range(abs(self.vy)):
            if self.vy < 0:
                self.pos.y -= 1
            else:
                self.pos.y += 1
            if Item.detect_collision_one_for_all_ball(self):
                print("for loop broke")
                break
            self.redraw()
        self.pos.x += self.vx
        self.pos.y += self.vy
        self.redraw()

    def __str__(self):
        return f"x: {self.pos.x}, y: {self.pos.y}, ax: {self.ax}, ay: {self.ay}, vx: {self.vx}, vy: {self.vy}"

    def __repr__(self) -> str:
        return self.__str__()

    """
      COLLISION CODE :SOB:
    """


    def detect_collision_circle_v_circle(self,c2) -> bool:

        distance_between_centers = (self.pos.x - c2.pos.x)**2 + (self.pos.y - c2.pos.y)**2
        r_combined = (self.radius + c2.radius)**2
        if distance_between_centers <= r_combined:
            print(self.vx,self.pos.x)
            return True
        else:
            return False
            


    def full_stop_collide(self,c2):
        is_above = self.pos.y > c2.pos.y
        is_right = self.pos.x > c2.pos.x
        same_x  = self.pos.x == c2.pos.x
        same_y = self.pos.y == c2.pos.y
        PIXELS_TO_MOVE = 1
        if same_x and same_y:
            if is_right:
                self.pos.x += PIXELS_TO_MOVE
            elif not is_right:
                self.pos.x -= PIXELS_TO_MOVE
            if is_above:
                self.pos.y -= PIXELS_TO_MOVE
            elif not is_above:
                self.pos.y += PIXELS_TO_MOVE
        elif not same_x:
            if is_right:
                self.pos.x += PIXELS_TO_MOVE
            elif not is_right:
                self.pos.x -= PIXELS_TO_MOVE
        elif not same_y:
            if is_above:
                self.pos.y -= 1
            elif not is_above:
                self.pos.y += 1

        self.ax = 0
        self.ay = 0
        self.vx = 0
        self.vy = 0
        c2.ax = 0
        c2.ay = 0
        c2.vx = 0
        c2.vy = 0




