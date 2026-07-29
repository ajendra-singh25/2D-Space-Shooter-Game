import arcade
import random
from settings import *
from player import Player
from bullet import Bullet
from enemy import Enemy
from boss import Boss
from explosion import Explosion
from ui import UI
from enemy_bullet import EnemyBullet
from starfield import StarField
from engine import Engine
from powerup import PowerUp
from powerup import PowerUp

class Game(arcade.Window):

    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        self.background = None
        self.starfield = StarField(250)
        self.attack_pattern = 0
        self.powerup_list = arcade.SpriteList()

        self.music = arcade.load_sound(BACKGROUND_MUSIC)

        self.laser_sound = arcade.load_sound(LASER_SOUND)

        self.explosion_sound = arcade.load_sound(EXPLOSION_SOUND)

        self.enemy_hit_sound = arcade.load_sound(ENEMY_HIT_SOUND)

        self.game_over_sound = arcade.load_sound(GAME_OVER_SOUND)

        self.victory_sound = arcade.load_sound(VICTORY_SOUND)

        self.music_player = None

        self.player_list = arcade.SpriteList()
        self.enemy_list = arcade.SpriteList()
        self.bullet_list = arcade.SpriteList()
        self.boss_list = arcade.SpriteList()
        self.explosion_list = []
        self.enemy_bullet_list = arcade.SpriteList()
        self.boss_fire_timer = 0

        self.player = None

        self.enemy_timer = 0
        self.score = 0
        
        self.game_over = False
        self.win = False

        self.boss_spawned = False
        self.shake = 0

    def setup(self):

        self.background = arcade.load_texture(BACKGROUND_IMAGE)

        self.player = Player()
        self.engine = Engine(self.player)
        self.player_list.append(self.player)
        self.music = arcade.load_sound(BACKGROUND_MUSIC)
        self.music_player = self.music.play(volume=0.45,loop=True)
    
    def on_draw(self):

        self.clear()
        shake_x = 0
        shake_y = 0
        if self.shake > 0:
            shake_x = random.randint(-self.shake,self.shake)
            shake_y = random.randint(-self.shake,self.shake)

        arcade.draw_texture_rect(
            self.background,
            arcade.LBWH(
            shake_x,
            shake_y,
            SCREEN_WIDTH,
            SCREEN_HEIGHT
        )
    )
        self.starfield.draw()
        self.enemy_list.draw()
        self.enemy_bullet_list.draw()
        self.bullet_list.draw()
        self.engine.draw()
        self.player_list.draw()
        self.boss_list.draw()
        self.powerup_list.draw()

        for explosion in self.explosion_list:
            explosion.draw()
        UI.draw_score(self.score)
        UI.draw_lives(self.player.lives)
        UI.draw_health(self.player)
        UI.draw_shield(self.player)
        if self.player.shield:

          arcade.draw_circle_outline(
             self.player.center_x,
             self.player.center_y,
             45,
            arcade.color.CYAN,
            4
        )
        if len(self.boss_list) > 0:
            UI.draw_boss_bar(self.boss_list[0])

        UI.draw_powerups(self.player)
        UI.draw_fps()

        if self.game_over:
           UI.draw_game_over()

        if self.win:
           UI.draw_victory()

    def on_update(self, delta_time):

        if self.game_over or self.win:
            return
        self.player_list.update(delta_time)
        self.starfield.update()
        self.enemy_list.update(delta_time)
        self.bullet_list.update(delta_time)
        self.boss_list.update(delta_time)
        self.powerup_list.update(delta_time)

        self.enemy_bullet_list.update(delta_time)
        if len(self.boss_list) > 0:

            self.boss_fire_timer += delta_time

            boss = self.boss_list[0]
            if boss.health > boss.max_health * 0.70:
                fire_delay = 1.5
            elif boss.health > boss.max_health * 0.40:
                fire_delay = 1.0
            else:
                fire_delay = 0.6
            if self.boss_fire_timer >= fire_delay:

       
                if boss.health > boss.max_health * 0.70:

                    self.enemy_bullet_list.append(
                       EnemyBullet(
                           boss.left,
                           boss.center_y,
                           180
                        )
                    )

                elif boss.health > boss.max_health * 0.40:

                    for angle in (165,180,195):

                        self.enemy_bullet_list.append(
                            EnemyBullet(
                                boss.left,
                                boss.center_y,
                                angle
                        )
                    )

                else:

                    for angle in range(145,216,10):

                        self.enemy_bullet_list.append(
                            EnemyBullet(
                                boss.left,
                                boss.center_y,
                                angle
                            )
                    )

                self.attack_pattern += 1

                if self.attack_pattern > 2:
                    self.attack_pattern = 0

                self.boss_fire_timer = 0 
        for enemy in self.enemy_list:

            if random.randint(1, 120) == 1:

                bullet = EnemyBullet(
                enemy.left,
                enemy.center_y
                )

                self.enemy_bullet_list.append(bullet)

    
        for explosion in self.explosion_list[:]:

            explosion.update(delta_time)

            if not explosion.alive:
                self.explosion_list.remove(explosion)

        if not self.boss_spawned:

            self.enemy_timer += delta_time

            if self.enemy_timer >= 1:

               self.enemy_list.append(Enemy())

               self.enemy_timer = 0

        if self.score >= 200 and not self.boss_spawned:

            self.enemy_list.clear()

            self.boss_list.append(Boss())

            self.boss_spawned = True

        for bullet in self.bullet_list[:]:

            hit_list = arcade.check_for_collision_with_list(
                bullet,
                self.enemy_list
            )

            if hit_list:

               bullet.remove_from_sprite_lists()

               for enemy in hit_list:

                   dead = enemy.take_damage(bullet.damage)

                   if dead:

                      arcade.play_sound(self.explosion_sound, volume=0.5)

                      self.explosion_list.append(
                          Explosion(
                          enemy.center_x,
                          enemy.center_y
                          )
                      )
                      enemy.remove_from_sprite_lists()

                      if random.randint(1, 5) == 1:

                        self.powerup_list.append(
                            PowerUp(
                            enemy.center_x,
                            enemy.center_y
                            )
                        )

                      self.score += enemy.score

        for bullet in self.bullet_list[:]:

            boss_hit = arcade.check_for_collision_with_list(
                bullet,
                self.boss_list,
            )

            if boss_hit:
                self.shake = 8

                bullet.remove_from_sprite_lists()

                for boss in boss_hit:

                    boss.take_damage(bullet.damage)

                    if boss.is_dead():
                        self.shake = 20
                        arcade.play_sound(self.explosion_sound, volume=1.0)

                        for _ in range(8):

                            self.explosion_list.append(
                               Explosion(
                                   boss.center_x + random.randint(-120, 120),
                                   boss.center_y + random.randint(-120, 120)
                                 
                                )
                            )
                            self.shake = 5


                        boss.remove_from_sprite_lists()

                        self.score += 500

                        if not self.win:
                           if self.music_player:
                            self.music_player.pause()

                           arcade.play_sound(self.victory_sound)

                        self.win = True
    
        hit_list = arcade.check_for_collision_with_list(
           self.player,
           self.enemy_list
        )

        for enemy in hit_list:

            enemy.remove_from_sprite_lists()

            self.player.take_damage(
                enemy.damage if hasattr(enemy, "damage") else 20
            )

        bullet_hit = arcade.check_for_collision_with_list(
           self.player,
           self.enemy_bullet_list
        )

        for bullet in bullet_hit:

           bullet.remove_from_sprite_lists()

           self.player.take_damage(
            bullet.damage if hasattr(bullet, "damage") else 10
        )

        boss_hit = arcade.check_for_collision_with_list(
        self.player,
        self.boss_list,
        )

        for boss in boss_hit:

           self.player.take_damage(1)
        if self.shake > 0:
           self.shake -= 1

        if self.player.lives <= 0:
            if not self.game_over:
                if self.music_player:
                 self.music_player.pause()

                 arcade.play_sound(self.game_over_sound)

     
            self.game_over = True
        powerups = arcade.check_for_collision_with_list(
            self.player,
            self.powerup_list
        )

        for powerup in powerups:

            self.player.collect_powerup(powerup)

            powerup.remove_from_sprite_lists()

    def on_key_press(self, key, modifiers):

        if key == arcade.key.W or key == arcade.key.UP:
            self.player.change_y = PLAYER_SPEED

        elif key == arcade.key.S or key == arcade.key.DOWN:
            self.player.change_y = -PLAYER_SPEED

        elif key == arcade.key.A or key == arcade.key.LEFT:
            self.player.change_x = -PLAYER_SPEED

        elif key == arcade.key.D or key == arcade.key.RIGHT:
            self.player.change_x = PLAYER_SPEED
        elif key == arcade.key.R and (self.game_over or self.win):

            self.__init__()
            self.setup()

        elif key == arcade.key.SPACE:

           if self.player.can_shoot():

             bullet = Bullet(
            self.player.right,
            self.player.center_y
             )

             self.bullet_list.append(bullet)
             arcade.play_sound(self.laser_sound, volume=0.15)

             self.player.reset_fire()

    def on_key_release(self, key, modifiers):

        if key in (
            arcade.key.W,
            arcade.key.UP,
            arcade.key.S,
            arcade.key.DOWN
        ):
            self.player.change_y = 0

        if key in (
            arcade.key.A,
            arcade.key.LEFT,
            arcade.key.D,
            arcade.key.RIGHT
        ):
            self.player.change_x = 0


def main():

    game = Game()
    game.setup()

    arcade.run()


if __name__ == "__main__":
    main()