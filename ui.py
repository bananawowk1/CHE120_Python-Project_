import pygame
pygame.init()

# Dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


# Draw the background
def draw_background(screen):                  
    screen.fill(BLACK)

# Draw all the objects
def draw_objects(screen, assets):
    # Draw beaker
    beaker_img = pygame.transform.scale(assets["beaker"], (300, 400))  
    screen.blit(beaker_img, (250,150))

    # Draw Na
    player_img = pygame.transform.scale(assets["na"], (70, 70))
    screen.blit(player_img, (150, 300))

    # Draw Cl2
    cl2_img = pygame.transform.scale(assets["cl2"], (70, 70))
    screen.blit(cl2_img, (550, 300))

    # Draw H2O
    h2o_img = pygame.transform.scale()