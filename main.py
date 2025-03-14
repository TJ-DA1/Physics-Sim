import time
from lib.Ball import *
from config.config import *
from lib.definitions import *

pygame.init()

balls = create_ball(Ball, bcount)

while True:
    time.sleep(1/framerate)

    gx, gy = gravityxy(gmag, degrees)

    keys = pygame.key.get_pressed()

    for i in balls:
        i.dx += movestrength * (keys[pygame.K_d] - keys[pygame.K_a])
        i.dy += movestrength * (keys[pygame.K_s] - keys[pygame.K_w])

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
    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            if collide_check(balls[i], balls[j]):
                collision_handle(balls[i], balls[j], overlapcheck = False)
    for i in balls:
        i.moveCalc(keys, gx, gy, balls)
        i.drawBall()

    if screentoggle == True:
        small_screen = scale_surface(screen, (scalesize))
        pixelated_screen = scale_surface(small_screen, wsize)
        screen.blit(pixelated_screen, (0, 0))
    else:
        screen.blit(screen,(0,0))
    
    pygame.display.flip()