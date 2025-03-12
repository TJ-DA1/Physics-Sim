from config.config import *
import math

class Ball:
    def __init__(self, radius=5, padding=3, x=width / 2, y=height / 2, dx=0, dy=0, bounciness = 0.9):
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.padding = padding
        self.radius = radius
        self.bounciness = bounciness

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
            self.x = self.radius + windowpad + 1
            self.dx *= -0.1
        elif self.x >= width - self.radius - windowpad:
            self.x = width - self.radius - windowpad - 1
            self.dx *= -0.1

        if self.y <= self.radius + windowpad:
            self.y = self.radius + windowpad + 1
            self.dy *= -0.1
        elif self.y >= height - self.radius - windowpad:
            self.y = height - self.radius - windowpad - 1
            self.dy *= -0.1

        for i in range(len(balls)):
            self.collision(balls[i],gx,gy)

    def collision(self,b2,gx,gy):
        if self != b2:
            if math.dist((self.x, self.y), (b2.x, b2.y)) <= self.radius + b2.radius:
                self.dx, self.dy, b2.dx, b2.dy = b2.dx * self.bounciness, b2.dy * self.bounciness, self.dx * self.bounciness, self.dy * self.bounciness
                dx, dy = b2.x - self.x, b2.y - self.y
                distance = math.dist((self.x, self.y), (b2.x, b2.y))
                overlap = self.radius + b2.radius - distance

                if distance == 0:
                    dx = dy = distance = 0.1

                nx, ny = dx / distance, dy / distance
                correction = overlap / 2

                self.x -= correction * nx
                self.y -= correction * ny
                b2.x += correction * nx
                b2.y += correction * ny

            else:
                return

        else:
            return


    def drawBall(self):
        pygame.draw.circle(screen, col, (int(self.x), int(self.y)), self.radius + self.padding)