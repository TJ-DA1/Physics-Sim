from config.config import *
import random, math

def gravity_xy(magnitude, increment):
    gy, gx = magnitude * math.sin(math.radians(increment)), magnitude * math.cos(math.radians(increment))
    increment += spinvel
    if -360 > increment > 360:
        increment %= 360
    return gx,gy

def create_ball(obj, num):
    return [obj(
        dx=random.uniform(-10, 10),
        dy=random.uniform(-10, 10),
        x=random.randint(0, width),
        y=random.randint(0, height),
        radius=rad,
        padding = pad
    ) for _ in range(num)]

def collide_check(b1,b2):
    if b1 == b2:
        return False
    elif math.dist((b1.x, b1.y), (b2.x, b2.y)) <= b1.radius + b2.radius:
        return True
    else:
        return False

def collision_handle(b1, b2):
    diffx, diffy = b2.x - b1.x, b2.y - b1.y
    distance = math.dist((b1.x, b1.y), (b2.x, b2.y))
    overlap = b1.radius + b2.radius - distance

    if distance == 0:
        dx = dy = distance = 0.1

    nx, ny = diffx / distance, diffy / distance
    correction = overlap / 2

    b1.x -= correction * nx
    b1.y -= correction * ny
    b2.x += correction * nx
    b2.y += correction * ny

    collangle = math.atan2(diffy, diffx)
    b1norm = (b1.dx * math.cos(collangle)) + (b1.dy * math.sin(collangle))
    b1tan = (-1 * b1.dx * math.sin(collangle)) + (b1.dy * math.cos(collangle))
    b2norm = (b2.dx * math.cos(collangle)) + (b2.dy * math.sin(collangle))
    b2tan = (-1 * b2.dx * math.sin(collangle)) + (b2.dy * math.cos(collangle))

    b1norm, b2norm = bounciness * b2norm, bounciness * b1norm

    b1.dx = (b1norm * math.cos(collangle)) - (b1tan * math.sin(collangle))
    b1.dy = (b1norm * math.sin(collangle)) + (b1tan * math.cos(collangle))
    b2.dx = (b2norm * math.cos(collangle)) - (b2tan * math.sin(collangle))
    b2.dy = (b2norm * math.sin(collangle)) + (b2tan * math.cos(collangle))

def check_move(keylist):
    if keylist[pygame.K_w] or keylist[pygame.K_a] or keylist[pygame.K_s] or keylist[pygame.K_d]:
        return True
    else:
        return False
