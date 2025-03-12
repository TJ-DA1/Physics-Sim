import sys, pygame, math, random

pygame.init()
size = width, height = 300, 300
black = (0,0,0)
white = (255,255,255)
screen = pygame.display.set_mode(size)
gmag = 6
gy, gx = gmag * math.sin(math.radians(90)), gmag * math.cos(math.radians(90))

class Ball:
    def __init__(self, screen, radius = 5, padding = 3, x = width / 2, y = height / 2, dx = 0, dy = 0):
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.togglex, self.toggley = True, True
        self.screen = screen
        self.padding = padding
        self.radius = radius
        self.togglecoll = True
    
    def moveCalc(self):
        self.dx += gx
        self.dy += gy
        self.x += self.dx
        self.y += self.dy
        match self.x:     
            case _ if self.x > self.radius and self.x < width - self.radius:
                self.togglex = True
            case _ if self.x <= 0:
                self.x = self.radius
                self.dx *=-0.3
            case _ if self.x >= width:
                self.x = height - self.radius  
                self.dx *=-0.3
            case _:
                if self.togglex:
                    self.dx *= -0.25
                    self.togglex = False
              
        match self.y:
            case _ if self.y > self.radius and self.y < height - self.radius:
                self.toggley = True
            case _ if self.y <= 0:
                self.y = self.radius
                self.dy *=-0.3
            case _ if self.y >= height:
                self.y = height - self.radius  
                self.dy *=-0.3
            case _:
                if self.toggley:
                    self.dy *= -0.25
                    self.toggley = False

    def drawBall(self):
        pygame.draw.circle(self.screen, white, (int(self.x), int(self.y)), self.radius + self.padding)

def scale_surface(surface, new_size):
    return pygame.transform.scale(surface, new_size)

def collision(b1,b2):
    if math.dist((b1.x, b1.y), (b2.x, b2.y)) <= b1.radius + b2.radius:
        b1.dx, b1.dy, b2.dx, b2.dy = b2.dx*0.95, b2.dy*0.95, b1.dx*0.95, b1.dy*0.95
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
        ball2.dx,ball2.dy = ball2.dx + (random.randint(-5,5)/100),ball2.dy + (random.randint(-5,5)/100)

i = 250
balls = [Ball(screen, dx=random.uniform(-1, 1), dy=random.uniform(-1, 1), x=random.randint(0, width), y=random.randint(0, height), radius=10, padding = 5) for _ in range(i)]

degrees = 0
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    
    screen.fill(black)

    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            collision(balls[i], balls[j])
    
    for ball in balls:
        ball.moveCalc()
        ball.drawBall()
    
    gy, gx = gmag * math.sin(math.radians(degrees)), gmag * math.cos(math.radians(degrees))
    degrees += 1
    if degrees > 360:
        degrees -= 360
    
    small_screen = scale_surface(screen, (300, 300))
    pixelated_screen = scale_surface(small_screen, (width, height))
    screen.blit(pixelated_screen, (0, 0))
    
    pygame.display.flip()
