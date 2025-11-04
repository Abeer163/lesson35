import pygame
import random

pygame.init()

sp1_colour = pygame.USEREVENT + 1
bg_colour = pygame.USEREVENT + 2

colour1 = pygame.Color("blue")
colour2 = pygame.Color("lightblue")
colour3 = pygame.Color("darkblue")

colour4 = pygame.Color("yellow")
colour5 = pygame.Color("pink")
colour6 = pygame.Color("purple")
colour7 = pygame.Color("orange")

class Sprite(pygame.sprite.Sprite):

    def __init__(self, color,height,width):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]), random.choice([-1,1])]

    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True

        if boundary_hit:
            pygame.event.post(pygame.event.Event(sp1_colour))
            pygame.event.post(pygame.event.Event(bg_colour))

    def change_color(self):
        self.image.fill(random.choice([colour4,colour5,colour6,colour7]))

def change_bg_color():
    global bgc
    bgc = random.choice([colour1,colour2,colour3])

all_sprites = pygame.sprite.Group()
sp1 = Sprite(colour7,20,30)
sp1.rect.x = random.randint(0,480)
sp1.rect.y = random.randint(0,370)
all_sprites.add(sp1)

screen = pygame.display.set_mode((500,400))
pygame.display.set_caption("Boundary Sprite")
bgc = colour1
screen.fill(bgc)

exit = False
clock = pygame.time.Clock()

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == sp1_colour:
            sp1.change_color()
        elif event.type == bg_colour:
            change_bg_color()
    
    all_sprites.update()
    screen.fill(bgc)
    all_sprites.draw(screen)

    pygame.display.flip()
    clock.tick(240)

pygame.quit()

