import arcade
from settings import *


class Boss(arcade.Sprite):

    def __init__(self):

        super().__init__(BOSS_IMAGE, BOSS_SCALE)
        self.center_x = SCREEN_WIDTH + 250
        self.center_y = SCREEN_HEIGHT // 2
        self.target_x = SCREEN_WIDTH - 180
        self.change_y = 4
        self.max_health = BOSS_HEALTH
        self.health = BOSS_HEALTH
        self.damage = 2
        self.alpha = 255


    def update(self, delta_time=1 / 60):

        if self.center_x > self.target_x:
            self.center_x -= 3

      

        if self.health > self.max_health * 0.70:
            speed = 3

        elif self.health > self.max_health * 0.40:
            speed = 5

        else:
            speed = 7

        self.center_y += self.change_y

        if self.top >= SCREEN_HEIGHT:
            self.change_y = -speed

        elif self.bottom <= 0:
            self.change_y = speed

      

        if self.alpha < 255:
            self.alpha += 12

            if self.alpha > 255:
                self.alpha = 255



    def take_damage(self, damage):

        self.health -= damage

        if self.health < 0:
            self.health = 0

        
        self.alpha = 120

    def is_dead(self):

        return self.health <= 0