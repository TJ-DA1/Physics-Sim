from lib.Ball import *
import random

def scale_surface(surface, new_size):
    return pygame.transform.scale(surface, new_size)

def create_ball(num):
    return [Ball(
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

def collision_handle(b1,b2):
    diffy = b2.y - b1.y
    diffx = b2.x - b1.x
    collangle = math.atan2(diffy, diffx)
    b1norm = 0.3 * (b1.dx * math.cos(collangle)) + (b1.dy * math.sin(collangle))
    b1tan = (-1 * b1.dx * math.sin(collangle)) + (b1.dy * math.cos(collangle))
    b2norm = 0.3 * (b2.dx * math.cos(collangle)) + (b2.dy * math.sin(collangle))
    b2tan = (-1 * b2.dx * math.sin(collangle)) + (b2.dy * math.cos(collangle))

    b1norm, b2norm = b2norm, b1norm

    b1.dx = (b1norm * math.cos(collangle)) - (b1tan * math.sin(collangle))
    b1.dy = (b1norm * math.sin(collangle)) + (b1tan * math.cos(collangle))
    b2.dx = (b2norm * math.cos(collangle)) - (b2tan * math.sin(collangle))
    b2.dy = (b2norm * math.sin(collangle)) + (b2tan * math.cos(collangle))
