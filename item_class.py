from __future__ import annotations
import pygame
import error_classes as errors

class Item:
    all_items = []
    all_balls = []
    item_types = ["ball"]




    def __init__(self, screen, pos, name, shape, color="red", radius=None,ay=0,ax=0):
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
    def update_pos():
        for item in Item.all_items:
            item.update_pos()
    @staticmethod
    def detect_collision():
        for ball1 in Item.all_balls:
            for ball2 in Item.all_balls:
                if ball1 != ball2:
                    ball1.circle_vs_circle(ball2)







class Ball(Item):

    def redraw(self):
        pygame.draw.circle(self.screen,self.color,self.pos,self.radius)

    def move(self, x, y):
        self.pos.x = x
        self.pos.y = y

    def update_pos(self):
        self.vx += self.ax
        self.vy -= self.ay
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

    def circle_vs_circle(self,c2) -> None:

        distance_between_centers = (self.pos.x - c2.pos.x)**2 + (self.pos.y - c2.pos.y)**2
        r_combined = (self.radius + c2.radius)**2
        if distance_between_centers <= r_combined:
            self.ax = 0
            self.ay = 0
            c2.ax = 0
            c2.ay = 0
            self.vx = 0
            self.vy = 0
            c2.vx = 0
            c2.vy = 0

            




