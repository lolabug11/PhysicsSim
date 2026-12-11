import pygame
class Item:
    all_items = []
    item_types = ["ball"]




    def __init__(self, screen, pos, name, shape, color="red", radius=None):
        if shape in Item.item_types:
            if shape == "ball":
                pygame.draw.circle(screen, color, pos, radius)
                self.radius = radius
                self.color = color

        self.pos: pygame.math.Vector2 = pos
        self.name = name
        self.screen = screen

        self.ax = 1
        self.ay = 0
        self.vx = 0
        self.vy = 0

        Item.all_items.append(self)

    @staticmethod
    def update_pos():
        for item in Item.all_items:
            item.update_pos()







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

    def circle_vs_circle(self,c2:Ball):

        dx = (self.pos.x + self.radius) - (c2.pos.x - self.radius)
        dy = self.pos.y - c2.pos.y


