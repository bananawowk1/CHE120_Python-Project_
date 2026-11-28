import pygame
pygame.init()
size = [800,1600]
color = (0,0,0)
clock = pygame.time.Clock()
screen = pygame.display.set_mode(size)
SB = 0
pygame.image.load("assets/character.webp")
while SB == 0:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            SB = 1
        
    screen.fill(color)
    pygame.display.flip()

pygame.quit()