import sys, pygame, math, random

pygame.init()
size = width, height = 100, 100
black = (0,0,0)
white = (255,255,255)
screen = pygame.display.set_mode(size)
gx=0.1
gy=0.1
gmag = math.sqrt(gx**2 + gy**2)

def scale_surface(surface, new_size):
    return pygame.transform.scale(surface, new_size)

class Ball:
    def __init__(self, screen, radius = 5, x = width / 2, y = height / 2, dx = 0, dy = 0):
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.togglex, self.toggley = True, True
        self.screen = screen
        self.radius = radius
        self.togglecoll = True
    
    def moveCalc(self):
        self.x += self.dx
        self.y += self.dy
        
        self.dx += gx
        self.dy += gy
        
        match self.x:     
            case _ if self.x > self.radius and self.x < width - self.radius:
                self.togglex = True

            case _ if self.x <= self.radius * (4/5):
                self.x = self.radius
                self.dx = -self.dx * 0.4

            case _ if self.x >= width - self.radius * (4/5):
                self.x = width - self.radius  
                self.dx = -self.dx  * 0.4

            case _:
                if self.togglex == True:
                    self.dx = -(self.dx*0.4)
                    self.togglex = False

                        
        match self.y:
            case _ if self.y > self.radius and self.y < height - self.radius:
                self.toggley = True

            case _ if self.y <= self.radius * (4/5):
                self.y = self.radius
                self.dy = -self.dy * 0.4

            case _ if self.y >= height - self.radius * (4/5):
                self.y = height - self.radius  
                self.dy = -self.dy * 0.4
                    
            case _:
                if self.toggley == True:
                    self.dy = -(self.dy*0.4)
                    self.toggley = False 

    def drawBall(self):
        pygame.draw.circle(self.screen, white, (int(self.x), int(self.y)), self.radius +2)

def collision(b1,b2):
    if math.dist((b1.x, b1.y), (b2.x, b2.y)) <= b1.radius + b2.radius:
        b1.dx, b1.dy, b2.dx, b2.dy = b2.dx*0.95, b2.dy*0.95, b1.dx*0.95, b1.dy*0.95
        overlap(b1,b2)

def overlap (b1,b2):
    omag = math.sqrt(((b1.x-b2.x) * (b1.x-b2.x)) + ((b1.y-b2.y) * (b1.y-b2.y)))
    oxdelta = b1.x-b2.x
    oydelta = b1.y-b2.y
    inflection = math.degrees(math.atan2(oydelta,oxdelta))
    overlap_amount = (b1.radius + b2.radius) - omag
    if omag == 0:
        omag = 0.1
    oxdelta = (overlap_amount / 2) * (oxdelta / omag)
    oydelta = (overlap_amount / 2) * (oydelta / omag)
    b1.x += oxdelta / 2
    b1.y += oydelta / 2
    b2.x -= oxdelta / 2
    b2.y -= oydelta / 2
    b1.dx,b1.dy = b1.dx + (random.randint(-5,5)/100),b1.dy + (random.randint(-5,5)/100)
    b2.dx,b2.dy = b2.dx + (random.randint(-5,5)/100),b2.dy + (random.randint(-5,5)/100)

i = 300
balls = [Ball(screen, dx=random.uniform(-1, 1), dy=random.uniform(-1, 1), x=random.randint(0, width), y=random.randint(0, height), radius=2) for _ in range(i)]

degrees = 0
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    
    screen.fill(black)
    
    for ball in balls:
        ball.moveCalc()
        ball.drawBall()
    
    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            collision(balls[i], balls[j])
    
    gy, gx = gmag * math.sin(math.radians(degrees)), gmag * math.cos(math.radians(degrees))
    degrees += 0.5
    if degrees > 360:
        degrees -= 360
    
    small_screen = scale_surface(screen, (100, 100))
    pixelated_screen = scale_surface(small_screen, (100, 100))
    screen.blit(pixelated_screen, (0, 0))
    
    pygame.display.flip()
