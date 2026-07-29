from star import Star


class StarField:

    def __init__(self, count=250):

        self.stars = []

        for _ in range(count):
            self.stars.append(Star())

    def update(self):

        for star in self.stars:
            star.update()

    def draw(self):

        for star in self.stars:
            star.draw()