import time
from config.config import *
from lib.Ball import *
from lib.definitions import *

pygame.init()

balls = create_ball(Ball, bcount)
padtemp = balls[0].padding

while True:
    time.sleep(1/framerate)

    gy, gx = gmag * math.sin(math.radians(degrees)), gmag * math.cos(math.radians(degrees))
    degrees += spinvel
    if -360 > degrees > 360:
        degrees %= 360

    keys = pygame.key.get_pressed()

    if keys[pygame.K_g]:
        gx, gy = 0,0

    controlx = keys[pygame.K_d] - keys[pygame.K_a]
    controly = keys[pygame.K_s] - keys[pygame.K_w]

    if check_move(keys):
        gx = controlx * gmag
        gy = controly * gmag

    if keys[pygame.K_UP] or keys[pygame.K_DOWN]:
        if againpix == True:
            scalesize = (scalesize[0] + 10, scalesize[1] + 10) if keys[pygame.K_UP] else (scalesize[0] - 10, scalesize[1] - 10)
            scalesize = (10,10) if scalesize == (0,0) else scalesize
        againupix = False
    elif not (keys[pygame.K_UP] or keys[pygame.K_DOWN]):
        againpix  = True

    if keys[pygame.K_t]:
        if againflip == True:
            screentoggle = not screentoggle
            againflip = False
    else:
        againflip = True

    if keys[pygame.K_p]:
        if againpad == True:
            padtoggle = not padtoggle
            againpad = False
    else:
        againpad = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT or keys[pygame.K_ESCAPE]:
            pygame.quit()
            raise SystemExit

    screen.fill(bgcol)
    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            if collide_check(balls[i], balls[j]):
                collision_handle(balls[i], balls[j])

        balls[i].movecalc(keys, gx, gy, balls)
        if padtoggle:
            balls[i].padding = padtemp
        else:
            balls[i].padding = 0
        balls[i].drawball()

    if screentoggle == True:
        small_screen = pygame.transform.scale(screen, scalesize)
        pixelated_screen = pygame.transform.scale(small_screen, wsize)
        screen.blit(pixelated_screen, (0, 0))
    else:
        screen.blit(screen,(0,0))
    
    pygame.display.flip()