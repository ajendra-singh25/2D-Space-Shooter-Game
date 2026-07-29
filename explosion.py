import arcade
import random


class Particle:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.dx = random.uniform(-8, 8)
        self.dy = random.uniform(-8, 8)

        self.radius = random.randint(3, 8)

        self.life = random.randint(20, 40)

        self.color = random.choice([
            arcade.color.YELLOW,
            arcade.color.ORANGE,
            arcade.color.RED,
            arcade.color.WHITE,
            arcade.color.GOLD,
        ])

    def update(self):

        self.x += self.dx
        self.y += self.dy

        self.dx *= 0.95
        self.dy *= 0.95

        self.radius *= 0.95

        self.life -= 1

    def draw(self):

        if self.life > 0:

            arcade.draw_circle_filled(
                self.x,
                self.y,
                self.radius,
                self.color
            )


class Explosion:

    def __init__(self, x, y):

        self.particles = []

        for _ in range(35):

            self.particles.append(
                Particle(x, y)
            )

    @property
    def alive(self):

        return len(self.particles) > 0

    def update(self, delta_time):

        for particle in self.particles[:]:

            particle.update()

            if particle.life <= 0:

                self.particles.remove(particle)

    def draw(self):

        for particle in self.particles:

            particle.draw()