import arcade
from settings import *


class Player(arcade.Sprite):

    def __init__(self):
        super().__init__(PLAYER_IMAGE, PLAYER_SCALE)
        
        self.center_x = 150
        self.center_y = SCREEN_HEIGHT // 2
        self.change_x = 0
        self.change_y = 0
        self.health = PLAYER_HEALTH
        self.lives = PLAYER_LIVES
        self.fire_timer = 0
        self.fire_rate = PLAYER_FIRE_RATE
        self.shield = False
        self.rapid_fire = False
        self.triple_shot = False
        self.invincible = False
        self.invincible_timer = 0

    def update(self, delta_time=1 / 60):

        self.center_x += self.change_x
        self.center_y += self.change_y

        if self.left < 0:
            self.left = 0

        if self.right > SCREEN_WIDTH:
            self.right = SCREEN_WIDTH

        if self.bottom < 0:
            self.bottom = 0

        if self.top > SCREEN_HEIGHT:
            self.top = SCREEN_HEIGHT

        if self.fire_timer > 0:
            self.fire_timer -= delta_time

        if self.invincible:

            self.invincible_timer -= delta_time

            if self.invincible_timer <= 0:
                self.invincible = False

    def can_shoot(self):

        return self.fire_timer <= 0


    def reset_fire(self):

        if self.rapid_fire:
            self.fire_timer = self.fire_rate / 2
        else:
            self.fire_timer = self.fire_rate

    def take_damage(self, damage):

        if self.invincible:
            return

        if self.shield:
            self.shield = False
            return

        self.health -= damage

        self.invincible = True
        self.invincible_timer = 1.0

        if self.health <= 0:

            self.lives -= 1

            if self.lives > 0:
                self.health = PLAYER_HEALTH
            else:
                self.health = 0

    def heal(self, amount):

        self.health += amount

        if self.health > PLAYER_HEALTH:
            self.health = PLAYER_HEALTH
    def collect_powerup(self, powerup):

       if powerup.type == "health":

          self.health += 30

          if self.health > PLAYER_HEALTH:
            self.health = PLAYER_HEALTH

       elif powerup.type == "shield":

        self.shield = True