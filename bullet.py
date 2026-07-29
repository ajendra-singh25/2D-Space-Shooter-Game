import arcade
from settings import *
from trail import Trail


class Bullet(arcade.Sprite):

    def __init__(self, x, y):

        super().__init__(BULLET_IMAGE, BULLET_SCALE)

        self.center_x = x
        self.center_y = y

        self.change_x = BULLET_SPEED

        self.damage = BULLET_DAMAGE

        self.trails = []

    def update(self, delta_time=1/60):

        self.center_x += self.change_x
        self.trails.append(
            Trail(
                self.center_x,
                self.center_y
            )
        )

        for trail in self.trails[:]:

            trail.update()

            if not trail.alive:
                self.trails.remove(trail)

        if self.left > SCREEN_WIDTH:
            self.remove_from_sprite_lists()

    def draw(self):
        for trail in self.trails:
            trail.draw()

       
        super().draw()
        arcade.draw_circle_outline(
            self.center_x,
            self.center_y,
            8,
            arcade.color.CYAN,
            2
        )

        arcade.draw_circle_outline(
            self.center_x,
            self.center_y,
            14,
            (0, 255, 255, 80),
            2
        )