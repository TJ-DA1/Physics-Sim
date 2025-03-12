import time, pygame, math, random
from config.config import *

pygame.init()

def scale_surface(surface, new_size):
    return pygame.transform.scale(surface, new_size)

class Ball:
    def __init__(self, screen, radius=5, padding=3, x=width / 2, y=height / 2, dx=0, dy=0):
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.screen = screen
        self.padding = padding
        self.radius = radius

    def moveCalc(self):
        self.x += self.dx
        self.y += self.dy
        if flip == True:
            self.dx += -gx
            self.dy += -gy
        else:
            self.dx += gx
            self.dy += gy

        if self.x <= 0 + windowpad:
            self.x = self.radius + windowpad
            self.dx *=0.9
        elif self.x >= width - windowpad:
            self.x = width - self.radius - windowpad
            self.dx *= 0.9

        if self.y <= 0 + windowpad:
            self.y = self.radius + windowpad
            self.dy *= 0.9
        elif self.y >= height - windowpad:
            self.y = height - self.radius - windowpad
            self.dy *= 0.9

        for i in range(len(balls)):
            self.collision(balls[i])

    def collision(self,b2):
        if self != b2:
            if math.dist((self.x, self.y), (b2.x, b2.y)) <= self.radius + b2.radius:
                self.dx, self.dy, b2.dx, b2.dy = b2.dx * 0.9, b2.dy * 0.9, self.dx * 0.9, self.dy * 0.9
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
        pygame.draw.circle(self.screen, col, (int(self.x), int(self.y)), self.radius + self.padding)

balls = [
    Ball(
        screen,
        dx=random.uniform(-1, 1),
        dy=random.uniform(-1, 1),
        x=random.randint(0, width),
        y=random.randint(0, height),
        radius=rad,
        padding = pad
    )
    for _ in range(bcount)
    ]

while True:
    time.sleep(1/framerate)

    gy, gx = gmag * math.sin(math.radians(degrees)), gmag * math.cos(math.radians(degrees))
    degrees += spinvel
    if degrees > 360:
        degrees %= 360

    keys = pygame.key.get_pressed()

    for i in balls:
        for key, (a,b) in movement.items():
            if keys[key]:
                i.dx += a
                i.dy += b


    if keys[pygame.K_SPACE]:
        flip = True
    else:
        flip = False

    if keys[pygame.K_t]:
        if again == True:
            screentoggle = not screentoggle
        again = False
    if not keys[pygame.K_t]:
        again = True

    if keys[pygame.K_UP]:
        if againu == True:
            scalesize = (scalesize[0] + 10, scalesize[1] + 10)
        againu = False
    elif not keys[pygame.K_UP]:
        againu = True

    if keys[pygame.K_DOWN]:
        if againd == True:
            if scalesize == (0,0):
                pass
            else:
                scalesize = (scalesize[0] - 10, scalesize[1] - 10)
        againd = False
    elif not keys[pygame.K_DOWN]:
        againd = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    screen.fill(bgcol)
    for ball in balls:
        ball.moveCalc()
        ball.drawBall()

    if screentoggle == True:
        small_screen = scale_surface(screen, (scalesize))
        pixelated_screen = scale_surface(small_screen, wsize)
        screen.blit(pixelated_screen, (0, 0))
    else:
        screen.blit(screen,(0,0))
    
    pygame.display.flip()
