import pygame

# Render window
wsize = width, height = 500, 500
scalesize = 30, 30
windowpad = 0
framerate = 60
screentoggle = True
screen = pygame.display.set_mode(wsize, flags=pygame.SCALED, vsync=1)

# Gravity
gmag = 10
degrees = 90
spinvel = 0

# Colours
col = (255,255,255)
bgcol = (0,0,0)

# Balls
rad = 12
pad = 7
bcount = 100

# Controls
movestrength = 14
movement = {
        pygame.K_w: (0, -movestrength),
        pygame.K_s: (0, movestrength),
        pygame.K_a: (-movestrength, 0),
        pygame.K_d: (movestrength, 0),
    }