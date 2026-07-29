import arcade
import random
from settings import *


class Star:

    def __init__(self):

        self.reset(True)

    def reset(self, first=False):

        if first:
            self.x = random.randint(0, SCREEN_WIDTH)
        else:
            self.x = SCREEN_WIDTH + random.randint(0, 150)

        self.y = random.randint(0, SCREEN_HEIGHT)

        self.radius = random.choice([1, 2, 2, 3])
        self.speed = random.uniform(2, 8)
        self.alpha = random.randint(120, 255)

    def update(self):

        self.x -= self.speed

        if self.x < 0:
            self.reset()

    def draw(self):

        arcade.draw_circle_filled(
            self.x,
            self.y,
            self.radius,
            (255, 255, 255, self.alpha)
        )