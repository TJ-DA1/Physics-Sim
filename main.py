import time
from config.config import *
from lib.Ball import *
from lib.definitions import *

pygame.init()

balls = create_ball(Ball, bcount)

while True:
    time.sleep(1/framerate)

    gx, gy = gravity_xy(gmag, degrees)

    keys = pygame.key.get_pressed()

    for i in balls:
        i.dx += movestrength * (keys[pygame.K_d] - keys[pygame.K_a])
        i.dy += movestrength * (keys[pygame.K_s] - keys[pygame.K_w])

    if keys[pygame.K_UP] or keys[pygame.K_DOWN]:
        if againu == True:
            scalesize = (scalesize[0] + 10, scalesize[1] + 10) if keys[pygame.K_UP] else (scalesize[0] - 10, scalesize[1] - 10)
            scalesize = (10,10) if scalesize == (0,0) else scalesize
        againu = False
    elif not (keys[pygame.K_UP] or keys[pygame.K_DOWN]):
        againu = True

    if keys[pygame.K_t]:
        if again == True:
            screentoggle = not screentoggle
            again = False
    else:
        again = True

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
        balls[i].drawball()

    if screentoggle == True:
        small_screen = pygame.transform.scale(screen, scalesize)
        pixelated_screen = pygame.transform.scale(small_screen, wsize)
        screen.blit(pixelated_screen, (0, 0))
    else:
        screen.blit(screen,(0,0))
    
    pygame.display.flip()