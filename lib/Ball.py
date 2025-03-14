from lib.definitions import *

class Ball:
    def __init__(self, radius=5, padding=3, x=width / 2, y=height / 2, dx=0, dy=0):
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.padding = padding
        self.radius = radius

    def movecalc(self, keys, gx, gy, balls):
        self.x += self.dx
        self.y += self.dy
        if keys[pygame.K_SPACE]:
            self.dx += -gx
            self.dy += -gy
        else:
            self.dx += gx
            self.dy += gy

        if self.x <= self.radius + windowpad:
            self.x = self.radius + windowpad + 2
            self.dx *= -bounciness * 0.5
        elif self.x >= width - self.radius - windowpad:
            self.x = width - self.radius - windowpad - 2
            self.dx *= -bounciness * 0.5

        if self.y <= self.radius + windowpad:
            self.y = self.radius + windowpad + 2
            self.dy *= -bounciness * 0.5
        elif self.y >= height - self.radius - windowpad:
            self.y = height - self.radius - windowpad - 2
            self.dy *= -bounciness * 0.5

        for i in balls:
            if collide_check(self, i):
                collision_handle(self, i)

    def drawball(self):
        pygame.draw.circle(screen, col, (int(self.x), int(self.y)), self.radius + self.padding)