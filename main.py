import time
from config.config import *
from lib.definitions import *

pygame.init()

balls = create_ball(bcount)

while True:
    time.sleep(1/framerate)

    gy, gx = gmag * math.sin(math.radians(degrees)), gmag * math.cos(math.radians(degrees))
    degrees += spinvel
    if degrees > 360:
        degrees %= 360

    keys = pygame.key.get_pressed()

    for i in balls:
        i.x += 1.5 * movestrength * (keys[pygame.K_d] - keys[pygame.K_a])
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
    for ball in balls:
        for ball2 in balls:
            if collide_check(ball,ball2):
                collision_handle(ball,ball2)
        ball.moveCalc(keys, gx, gy, balls)
        ball.drawBall()

    if screentoggle == True:
        small_screen = scale_surface(screen, (scalesize))
        pixelated_screen = scale_surface(small_screen, wsize)
        screen.blit(pixelated_screen, (0, 0))
    else:
        screen.blit(screen,(0,0))
    
    pygame.display.flip()