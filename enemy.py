import arcade
import random
from settings import *


class Enemy(arcade.Sprite):

    def __init__(self):

        enemy_type = random.choice(["normal", "fast", "heavy"])

        super().__init__(ENEMY_IMAGE, ENEMY_SCALE)

        self.enemy_type = enemy_type

        self.center_x = SCREEN_WIDTH + random.randint(50, 250)
        self.center_y = random.randint(60, SCREEN_HEIGHT - 60)

        self.pattern = random.choice(["straight", "zigzag"])
        self.direction = random.choice([-1, 1])

        if enemy_type == "normal":

            self.health = 20
            self.max_health = 20

            self.damage = 20
            self.score = 10

            self.change_x = -4

        elif enemy_type == "fast":

            self.health = 10
            self.max_health = 10

            self.damage = 15
            self.score = 15

            self.change_x = -7

        else: 

            self.health = 50
            self.max_health = 50

            self.damage = 35
            self.score = 30

            self.change_x = -2

        self.change_y = random.uniform(1.5, 3)

    def update(self, delta_time=1 / 60):

        self.center_x += self.change_x

        if self.pattern == "zigzag":

            self.center_y += self.change_y * self.direction

            if self.top >= SCREEN_HEIGHT:
                self.direction = -1

            elif self.bottom <= 0:
                self.direction = 1

        if self.right < 0:
            self.remove_from_sprite_lists()

    def take_damage(self, damage):

        self.health -= damage

        if self.health <= 0:
            self.remove_from_sprite_lists()
            return True

        return False

    def is_dead(self):
        return self.health <= 0