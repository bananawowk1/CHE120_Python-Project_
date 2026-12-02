import pygame

# Load all game images
def load_images():

    beaker_img = pygame.image.load("assets/beaker.png").convert_alpha()
    player_img = pygame.image.load("assets/Na (coloured).png").convert_alpha()
    cl2_img = pygame.image.load("assets/Cl2 (coloured).png").convert_alpha()  
    h2o_plain_img = pygame.image.load("assets/H2O (plain).png").convert_alpha()
    h2o_face_img = pygame.image.load("assets/H2O (face).png").convert_alpha()
    h2o_angry_img = pygame.image.load("assets/H2O (angry).png").convert_alpha()
    fire_img = pygame.image.load("assets/fire.png").convert_alpha()
    heart_full_img = pygame.image.load("assets/heart (full).png").convert_alpha()
    heart_empty_img = pygame.image.load("assets/heart (empty).png").convert_alpha()

    return beaker_img, player_img, cl2_img, h2o_plain_img, h2o_face_img, h2o_angry_img, fire_img, heart_full_img, heart_empty_img
