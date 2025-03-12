import time, sys, pygame, math, random
pygame.init()
size = width, height = 500, 500
windowpad = 0
white = (255,192,203)
black = (0,0,0)
screen = pygame.display.set_mode(size, flags=pygame.SCALED, vsync=1)
gx=6
gy=6
gmag = math.sqrt(gx**2 + gy**2)

def scale_surface(surface, new_size):
    return pygame.transform.scale(surface, new_size)

class Ball:
    def __init__(self, screen, radius = 5, padding = 3, x = width / 2, y = height / 2, dx = 0, dy = 0):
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
            #self.dx *=0.9
        elif self.x >= width - windowpad:
            self.x = width - self.radius - windowpad
            #self.dx *= 0.9


        if self.y <= 0 + windowpad:
            self.y = self.radius + windowpad
            #self.dy *= 0.9
        elif self.y >= height - windowpad:
            self.y = height - self.radius - windowpad
            #self.dy *= 0.9
            
        for i in balls:
            collision(self, i)
        
    def drawBall(self):
        pygame.draw.circle(self.screen, white, (int(self.x), int(self.y)), self.radius + self.padding)

def collision(b1, b2):
    if b1 == b2:
        return
    if math.dist((b1.x, b1.y), (b2.x, b2.y)) <= b1.radius + b2.radius:
        b1.dx, b1.dy, b2.dx, b2.dy = b2.dx*0.9, b2.dy*0.9, b1.dx*0.9, b1.dy*0.9
        resolve_overlap(b1,b2)

def resolve_overlap(ball1, ball2):
    dx, dy = ball2.x - ball1.x, ball2.y - ball1.y
    distance = math.dist((ball1.x, ball1.y), (ball2.x, ball2.y))
    
    if (overlap := ball1.radius + ball2.radius - distance) > 0:  
        if distance == 0:  
            dx = dy = distance = 1
        nx, ny = dx / distance, dy / distance
        correction = overlap / 2
        ball1.x -= correction * nx
        ball1.y -= correction * ny
        ball2.x += correction * nx
        ball2.y += correction * ny
        ball1.dx,ball1.dy = ball1.dx + (random.randint(-5,5)/1000),ball1.dy + (random.randint(-5,5)/1000)
        ball2.dx,ball2.dy = ball2.dx + (random.randint(-5,5)/1000),ball2.dy + (random.randint(-5,5)/1000)

i = 150
balls = [Ball(screen, dx=random.uniform(-1, 1), dy=random.uniform(-1, 1), x=random.randint(0, width), y=random.randint(0, height), radius=12, padding = 7) for _ in range(i)]

degrees = 0
numtemp = 0
while True:
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        flip = True
    else:
        flip = False
    if keys[pygame.K_w]:
        for i in balls:
            i.dy += -12
    if keys[pygame.K_s]:
        for i in balls:
            i.dy += 12
    if keys[pygame.K_a]:
        for i in balls:
            i.dx += -12
    if keys[pygame.K_d]:
        for i in balls:
            i.dx += 12
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    
    
    screen.fill(black)
    for ball in balls:
        ball.moveCalc()
        ball.drawBall()
    
    
    
    gy, gx = gmag * math.sin(math.radians(degrees)), gmag * math.cos(math.radians(degrees))
    degrees += 1
    if degrees > 360:
        degrees -= 360
    
    small_screen = scale_surface(screen, (500, 500))
    pixelated_screen = scale_surface(small_screen, (width, height))
    screen.blit(pixelated_screen, (0, 0))
    
    pygame.display.flip()
