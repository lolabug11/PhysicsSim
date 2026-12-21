from __future__ import annotations
import pygame
import error_classes as errors

class Item:
    all_items = []
    all_balls = []
    item_types = ["ball"]




    def __init__(self, screen, pos, name, shape, color="red", radius=None,ay=0,ax=0):
        self.pos: pygame.math.Vector2 = pos
        if shape in Item.item_types:
            if shape == "ball":
                if radius is not None:
                    pygame.draw.circle(screen, color, pos, radius)
                    self.radius = radius
                    self.color = color
                    Item.all_balls.append(self)
                    self.boundary = [self.pos.y + self.radius, self.pos.y - self.radius, self.pos.x - self.radius, self.pos.x + self.radius]
                else:
                    raise errors.NoneRadiusError()

        self.name = name
        self.screen = screen

        self.ax = ax
        self.ay = -ay
        self.vx = 0
        self.vy = 0

        Item.all_items.append(self)

    @staticmethod
    def update_pos_alL_items():
        for item in Item.all_items:
            item.update_pos()
    @staticmethod
    def detect_collision(c1=None):
        if c1 is None:
            for ball1 in Item.all_balls:
                for ball2 in Item.all_balls:
                    if ball1 != ball2:
                        ball1.circle_vs_circle(ball2)
            return None
        else:
            for c2 in Item.all_balls:
                if c1 != c2:
                    collision = c1.circle_vs_circle(c2)
                    if collision:
                        return True
            return False





class Ball(Item):

    def redraw(self):
        pygame.draw.circle(self.screen,self.color,self.pos,self.radius)


    def move(self, x, y):
        self.pos.x = x
        self.pos.y = y
        self.redraw()

    def update_pos(self):
        self.vx += self.ax
        self.vy += self.ay
        temp_vx = self.vx
        temp_vy = self.vy
        is_x_turn = True
        while temp_vx + temp_vy != 0:
            if is_x_turn:
                if temp_vx != 0:
                    if temp_vx > 0:
                        self.pos.x += 1
                        temp_vx -= 1
                    else:
                        self.pos.x -= 1
                        temp_vx += 1
                is_x_turn = False

            else:
                if temp_vy != 0:
                    if temp_vy > 0:
                        self.pos.y += 1
                        temp_vy -= 1
                    else:
                        self.pos.y -= 1
                        temp_vy += 1
                is_x_turn = True
            Item.detect_collision()
        self.boundary = [self.pos.y + self.radius, self.pos.y - self.radius, self.pos.x - self.radius, self.pos.x + self.radius]
        self.redraw()

    def __str__(self):
        return f"x: {self.pos.x}, y: {self.pos.y}, ax: {self.ax}, ay: {self.ay}, vx: {self.vx}, vy: {self.vy}"

    def __repr__(self) -> str:
        return self.__str__()




    """
      COLLISION CODE :SOB:
    """

    def circle_vs_circle(self,c2) -> bool:

        distance_between_centers = (self.pos.x - c2.pos.x)**2 + (self.pos.y - c2.pos.y)**2
        r_combined = (self.radius + c2.radius)**2
        if distance_between_centers <= r_combined:



            """
            Determine if self is on the left or right side of c2 
            then det
            """
            is_same_x = self.pos.x == c2.pos.x
            is_same_y = self.pos.y == c2.pos.y
            is_left = self.pos.x < c2.pos.x
            is_above = self.pos.y > c2.pos.y
            is_aligned = is_same_x and is_same_y
            is_diagonal = self.ax != 0 and self.ay !=0
            # if not is_aligned and is_diagonal:
            x_turn = True
            while distance_between_centers//2 > (self.radius + c2.radius):
                if is_left and is_above:
                    if x_turn:
                        self.pos.x -= 1
                        x_turn = False
                    else:
                        self.pos.y += 1
                        x_turn = True
                elif not is_left and is_above:
                    if x_turn:
                        self.pos.x += 1
                        x_turn = False
                    else:
                        self.pos.y += 1
                        x_turn = True
                elif is_left and not is_above:
                    if x_turn:
                        self.pos.x -= 1
                        x_turn = False
                    else:
                        self.pos.y -= 1
                        x_turn = True
                elif not is_left and not is_above:
                    if x_turn:
                        self.pos.x += 1
                        x_turn = False
                    else:
                        self.pos.y -= 1
                        x_turn = True
                distance_between_centers = (self.pos.x - c2.pos.x)**2 + (self.pos.y - c2.pos.y)**2
            # if not is_same_x:
            #     if is_left:
            #
            #         radius_combined = self.radius + c2.radius
            #         distance_between_center_x =  c2.pos.x - self.pos.x
            #
            #         while radius_combined >= distance_between_center_x:
            #
            #             self.pos.x -= 1
            #             distance_between_center_x = c2.pos.x - self.pos.x
            #
            #     else:
            #
            #         radius_combined = self.radius + c2.radius
            #         distance_between_center_x =  self.pos.x - c2.pos.x
            #
            #         while radius_combined >= distance_between_center_x:
            #
            #             self.pos.x += 1
            #             distance_between_center_x = self.pos.x - c2.pos.x
            #
            # if not is_same_y:
            #
            #
            #     if is_above:
            #
            #         radius_combined = self.radius + c2.radius
            #         distance_between_center_y = self.pos.y - c2.pos.y
            #
            #         while radius_combined >= distance_between_center_y:
            #
            #             self.pos.y += 1
            #             distance_between_center_y = self.pos.y - c2.pos.y
            #
            #     else:
            #
            #         radius_combined = self.radius + c2.radius
            #         distance_between_center_y = c2.pos.y - self.pos.y
            #
            #         while radius_combined >= distance_between_center_y:
            #
            #             self.pos.y -= 1
            #             distance_between_center_y = c2.pos.y - self.pos.y


            self.vx = 0
            self.vy = 0
            self.ax = 0
            self.ay = 0

            c2.ax = 0
            c2.ay = 0
            c2.vx = 0
            c2.vy = 0

            return True
        else:
            return False




