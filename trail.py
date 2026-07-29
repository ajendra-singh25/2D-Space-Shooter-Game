import arcade
import random


class Trail:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.radius = random.uniform(3, 6)

        self.alpha = 255

        self.alive = True

    def update(self):

        self.radius -= 0.08
        self.alpha -= 10

        if self.alpha <= 0 or self.radius <= 0:
            self.alive = False

    def draw(self):

        arcade.draw_circle_filled(
            self.x,
            self.y,
            self.radius,
            (0, 255, 255, self.alpha)
        )