import arcade
import math
from settings import *


class EnemyBullet(arcade.Sprite):

    def __init__(self, x, y, angle=180, speed=7):

        super().__init__(BULLET_IMAGE, BULLET_SCALE)
        
        self.center_x = x
        self.center_y = y

        self.damage = 10

        self.angle = 180

        radians = math.radians(angle)

        self.change_x = math.cos(radians) * speed
        self.change_y = math.sin(radians) * speed

    def update(self, delta_time=1 / 60):

        self.center_x += self.change_x
        self.center_y += self.change_y

        if (
            self.right < 0
            or self.left > SCREEN_WIDTH
            or self.top < 0
            or self.bottom > SCREEN_HEIGHT
        ):
            self.remove_from_sprite_lists()