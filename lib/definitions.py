from lib.Ball import *
import random

def scale_surface(surface, new_size):
    return pygame.transform.scale(surface, new_size)

def create_ball(num):
    return [Ball(
        dx=random.uniform(-1, 1),
        dy=random.uniform(-1, 1),
        x=random.randint(0, width),
        y=random.randint(0, height),
        radius=rad,
        padding = pad,
        bounciness = bounce
    ) for _ in range(num)]