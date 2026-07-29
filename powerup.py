import arcade
import random
from settings import *


class PowerUp(arcade.Sprite):

    def __init__(self, x, y):

        power_type = random.choice(["health", "shield"])

        self.type = power_type

        if power_type == "health":
            image = HEALTH_IMAGE
        else:
            image = SHIELD_IMAGE

        super().__init__(image, POWERUP_SCALE)

        self.center_x = x
        self.center_y = y

        self.change_x = -POWERUP_SPEED

    def update(self, delta_time=1/60):

        self.center_x += self.change_x

        if self.right < 0:
            self.remove_from_sprite_lists()