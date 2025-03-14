from lib.definitions import *
import math

class Ball:
    def __init__(self, radius=5, padding=3, x=width / 2, y=height / 2, dx=0, dy=0):
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.padding = padding
        self.radius = radius

    def moveCalc(self, keys, gx, gy, balls):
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
            self.dx *= -bounciness
        elif self.x >= width - self.radius - windowpad:
            self.x = width - self.radius - windowpad - 2
            self.dx *= -bounciness

        if self.y <= self.radius + windowpad:
            self.y = self.radius + windowpad + 2
            self.dy *= -bounciness
        elif self.y >= height - self.radius - windowpad:
            self.y = height - self.radius - windowpad - 2
            self.dy *= -bounciness

        for i in balls:
            if collide_check(self, i):
                collision_handle(self, i, overlapcheck = True)

    def drawBall(self):
        pygame.draw.circle(screen, col, (int(self.x), int(self.y)), self.radius + self.padding)