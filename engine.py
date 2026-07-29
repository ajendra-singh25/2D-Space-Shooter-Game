import arcade
import random


class Engine:

    def __init__(self, player):
        self.player = player

    def draw(self):

        moving = (
            self.player.change_x != 0 or
            self.player.change_y != 0
        )

        
        if moving:
            flame_length = random.randint(24, 34)
        else:
            flame_length = random.randint(16, 22)

        flame_width = random.randint(8, 12)
        x = self.player.left - 8
        y1 = self.player.center_y + 10
        y2 = self.player.center_y - 10
        for y in (y1, y2):
            arcade.draw_triangle_filled(
                x,
                y,
                x - flame_length,
                y + flame_width,
                x - flame_length,
                y - flame_width,
                arcade.color.ORANGE
            )
            arcade.draw_triangle_filled(
                x,
                y,
                x - flame_length * 0.75,
                y + flame_width * 0.65,
                x - flame_length * 0.75,
                y - flame_width * 0.65,
                arcade.color.YELLOW
            )
            arcade.draw_triangle_filled(
                x,
                y,
                x - flame_length * 0.45,
                y + flame_width * 0.35,
                x - flame_length * 0.45,
                y - flame_width * 0.35,
                arcade.color.WHITE
            )
            arcade.draw_circle_filled(
                x - 2,
                y,
                random.uniform(2, 4),
                arcade.color.WHITE
            )