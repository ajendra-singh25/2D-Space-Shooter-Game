import arcade
from settings import *


class UI:

    @staticmethod
    def draw_score(score):

        arcade.draw_lrbt_rectangle_filled(
            10,
            220,
            SCREEN_HEIGHT - 55,
            SCREEN_HEIGHT - 10,
            (20, 20, 20, 180)
        )

        arcade.draw_text(
            f"SCORE : {score}",
            25,
            SCREEN_HEIGHT - 42,
            arcade.color.WHITE,
            22,
            bold=True
        )

    @staticmethod
    def draw_lives(lives):

        arcade.draw_lrbt_rectangle_filled(
            10,
            220,
            SCREEN_HEIGHT - 95,
            SCREEN_HEIGHT - 60,
            (20, 20, 20, 180)
        )

        arcade.draw_text(
            f"LIVES : {lives}",
            25,
            SCREEN_HEIGHT - 88,
            arcade.color.YELLOW,
            18,
            bold=True
        )

    @staticmethod
    def draw_health(player):

        x = SCREEN_WIDTH - 260
        y = SCREEN_HEIGHT - 50

        width = 220
        height = 22

        arcade.draw_lrbt_rectangle_filled(
            x - 15,
            x + width + 15,
            y - 15,
            y + height + 35,
            (20, 20, 20, 170)
        )

        arcade.draw_text(
            "HEALTH",
            x,
            y + 28,
            arcade.color.WHITE,
            14,
            bold=True
        )

        arcade.draw_lrbt_rectangle_filled(
            x,
            x + width,
            y,
            y + height,
            arcade.color.DARK_RED
        )

        arcade.draw_lrbt_rectangle_outline(
            x,
            x + width,
            y,
            y + height,
            arcade.color.WHITE,
            2
        )

        current = width * player.health / PLAYER_HEALTH

        if player.health > 60:
            color = arcade.color.LIME_GREEN
        elif player.health > 30:
            color = arcade.color.YELLOW
        else:
            color = arcade.color.RED

        arcade.draw_lrbt_rectangle_filled(
            x,
            x + current,
            y,
            y + height,
            color
        )

        arcade.draw_text(
            f"{player.health}/{PLAYER_HEALTH}",
            x + 70,
            y + 2,
            arcade.color.WHITE,
            14,
            bold=True
        )

    @staticmethod
    def draw_boss_bar(boss):

        width = 700
        height = 18

        x = (SCREEN_WIDTH - width) // 2
        y = SCREEN_HEIGHT - 28

        arcade.draw_text(
            "BOSS",
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT - 60,
            arcade.color.RED,
            20,
            anchor_x="center",
            bold=True
        )

        arcade.draw_lrbt_rectangle_filled(
            x,
            x + width,
            y,
            y + height,
            arcade.color.DARK_RED
        )

        arcade.draw_lrbt_rectangle_outline(
            x,
            x + width,
            y,
            y + height,
            arcade.color.WHITE,
            2
        )

        current = width * boss.health / boss.max_health

        arcade.draw_lrbt_rectangle_filled(
            x,
            x + current,
            y,
            y + height,
            arcade.color.RED
        )

    @staticmethod
    def draw_fps():

        fps = arcade.get_fps()

        arcade.draw_text(
            f"FPS : {fps:.0f}",
            SCREEN_WIDTH - 110,
            15,
            arcade.color.LIGHT_GRAY,
            14
        )

    @staticmethod
    def draw_game_over():

        arcade.draw_lrbt_rectangle_filled(
            0,
            SCREEN_WIDTH,
            0,
            SCREEN_HEIGHT,
            (0, 0, 0, 170)
        )

        arcade.draw_text(
            "GAME OVER",
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2 + 40,
            arcade.color.RED,
            56,
            anchor_x="center",
            bold=True
        )

        arcade.draw_text(
            "Press R to Restart",
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2 - 30,
            arcade.color.WHITE,
            22,
            anchor_x="center"
        )

    @staticmethod
    def draw_victory():

        arcade.draw_lrbt_rectangle_filled(
            0,
            SCREEN_WIDTH,
            0,
            SCREEN_HEIGHT,
            (0, 0, 0, 170)
        )

        arcade.draw_text(
            "MISSION COMPLETE",
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2 + 40,
            arcade.color.GOLD,
            50,
            anchor_x="center",
            bold=True
        )

        arcade.draw_text(
            "Press R to Play Again",
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT // 2 - 30,
            arcade.color.WHITE,
            22,
            anchor_x="center"
        )

    @staticmethod
    def draw_powerups(player):

        x = SCREEN_WIDTH - 260
        y = SCREEN_HEIGHT - 120

        if player.shield:

            arcade.draw_text(
                "🛡 SHIELD",
                x,
                y,
                arcade.color.CYAN,
                16,
                bold=True
            )

            y -= 22

        if player.rapid_fire:

            arcade.draw_text(
                "⚡ RAPID FIRE",
                x,
                y,
                arcade.color.ORANGE,
                16,
                bold=True
            )

            y -= 22

        if player.triple_shot:

            arcade.draw_text(
                "✦ TRIPLE SHOT",
                x,
                y,
                arcade.color.YELLOW,
                16,
                bold=True
            )
    @staticmethod
    def draw_shield(player):

       if player.shield:

          arcade.draw_text(
            "🛡 SHIELD",
            SCREEN_WIDTH - 220,
            SCREEN_HEIGHT - 90,
            arcade.color.CYAN,
            18,
            bold=True
        )