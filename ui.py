#Sookyum Kim(SK), Sienna Park(SP), Preetendra Behura (PB), and Atakan AKTAS(AA)
#SP mainly worked on this file, AA editted to connect with the main.py
"""
Draw the game's screens
"""

import pygame
pygame.init()

from setting import screen

# [SP] Initialize the hp of the player and the enemy to 100 so both start at full HP
player_hp = 100 
enemy_hp = 100

# [SP] Create yes_button_rect and no_button_rect and start them as None (becuase they are only created on the game over screen)
yes_button_rect = None
no_button_rect = None

# [SP] Colours so it can be used in the code later 
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# [SP] Load images & .convert_aplpha() for transparent background
beaker_img = pygame.image.load("assets/beaker.png").convert_alpha()
na_img = pygame.image.load("assets/Na (coloured).png").convert_alpha()
cl2_img = pygame.image.load("assets/Cl2 (coloured).png",).convert_alpha()
h2o_plain_img = pygame.image.load("assets/H2O (plain).png").convert_alpha()
h2o_face_img = pygame.image.load("assets/H2O (face).png",).convert_alpha()
h2o_angry_img = pygame.image.load("assets/H2O (angry).png").convert_alpha()
fire_img = pygame.image.load("assets/fire.png").convert_alpha()
heart_full_img = pygame.image.load("assets/heart (full).png").convert_alpha()
heart_empty_img = pygame.image.load("assets/heart (empty).png").convert_alpha()
waterdrop_img = pygame.image.load("assets/waterdrop.png").convert_alpha()
fightbutton_img = pygame.image.load("assets/fight button.png").convert_alpha()
watershot_img = pygame.image.load("assets/water shot.png").convert_alpha()
rectangle_img = pygame.image.load("assets/rectangle.png").convert_alpha()
yes_button_img = pygame.image.load("assets/yes button.png").convert_alpha()
no_button_img = pygame.image.load("assets/no button.png").convert_alpha()


# [SP] Function for placing image on the screen & resizing
def draw_picture(screen, image, x, y, width, height):
    """
    Draw an image, resized to the given width and height.
    """
    image = pygame.transform.scale(image, (width, height))
    screen.blit(image, (x,y))


# [SP] Function for placing image on the horizontal center of the screen & resizing
def draw_picture_centered(screen, image, y, width, height):
    """
    Draw an image, resized to the given width and height, horizontally centered.
    """
    image = pygame.transform.scale(image, (width, height))
    rect = image.get_rect(centerx=screen.get_width() // 2,top=y)
    screen.blit(image, rect)


# [SP] Fuction for writing text on the horizontal center of the screen
def draw_text(screen, text, size, y):
    """
    Draw text that is horizontally cenetered on the screen
    """
    colour = WHITE

    # Render text on screen
    font = pygame.font.Font("assets/PressStart2P(font).ttf", size)
    text_screen = font.render(text, True, colour)
    
    # Get rectangle and set its horizontal centre to the screen's center
    text_rect = text_screen.get_rect(centerx=screen.get_width() // 2 , top=y)     
    
    # Draw the text onto the screen
    screen.blit(text_screen, text_rect)


# [SP] Function for getting a rectangle around an image (ignore transparent part, only consider non-transparent part)
def get_visible_rect (image, x, y, w, h):
    """
    Return the rectangle of non-transparent pixels after scaling the image to (w, h) and placing it at (x,y)
    """

    # resize the image (resized image dimensions = dimensions of the image on the screen)
    scaled_img = pygame.transform.scale(image, (w, h))

    # scan the image and return a pygame.rect that wraps around the non-transparent pixels, ignoring the transparent part
    bounds = scaled_img.get_bounding_rect()
    
    # match the coordinates of bounds to the actual image on the screen
    bounds.x += x
    bounds.y += y

    return bounds


# [SP] Funciton for drawing hearts (player hp)
def draw_hp(screen, player_hp):

    # first heart
    if player_hp >= 1:
        if player_hp <= 10: 
            draw_picture (screen, heart_empty_img, 10, 10, 30, 30)
        else: 
            draw_picture (screen, heart_full_img, 10, 10, 30, 30)

    # second heart
    if player_hp >= 21:
        if player_hp <= 30:
            draw_picture(screen, heart_empty_img, 50, 10, 30, 30)        
        else:
            draw_picture(screen, heart_full_img, 50, 10, 30, 30)        

    # third heart
    if player_hp >= 41:
        if player_hp <= 50:
            draw_picture(screen, heart_empty_img, 90, 10, 30, 30)        
        else:     
            draw_picture(screen, heart_full_img, 90, 10, 30, 30)        

    # fourth heart
    if player_hp >= 61:
        if player_hp <= 70:
            draw_picture(screen, heart_empty_img, 130, 10, 30, 30)        
        else:     
            draw_picture(screen, heart_full_img, 130, 10, 30, 30)        

    # fifth heart 
    if player_hp >= 81:
            if player_hp <= 90:
                draw_picture(screen, heart_empty_img, 170, 10, 30, 30)        
            else:     
                draw_picture(screen, heart_full_img, 170, 10, 30, 30)        






# [SP] Function for initializing screen layouts for different game phases whenever the phase changes.
# Call this function when the game phase is changed !!
def gp_init(gp_num, player_hp=100, enemy_hp=100):

    # GP == 0 (dodging phase)
    if gp_num == 0:

        # make the background black 
        screen.fill(BLACK)

        # draw beaker and na 
        draw_picture_centered(screen, beaker_img, 250, 500, 300)
        # Player is drawn by main.py.

        # draw H2O 
        if enemy_hp < 30: 
            draw_picture_centered(screen, h2o_angry_img, 85, 250, 250)
        else:
            draw_picture_centered(screen, h2o_face_img, 95, 180, 150)

        # draw cl2 and watershot (invisible at first)
        cl2_img_visible = False
        watershot_img_visible = False

        if cl2_img_visible == True:
            draw_picture(screen, cl2_img, 400, 300, 75, 75)
        if watershot_img_visible == True:
            draw_picture(screen, watershot_img, 0, 150, 800, 210)

        # draw hp 
        draw_hp (screen, player_hp)

    # GP == 1 (attaking phase)
    elif gp_num == 1:

        # make the background black
        screen.fill(BLACK)

        # draw fire, rectangle, and waterdrop
        draw_picture_centered(screen, fire_img, 420, 170, 170)
        # Timing bar is drawn by main.py.
        # Moving waterdrop is drawn by main.py.
        
        # draw H2O
        if enemy_hp < 30: 
            draw_picture_centered(screen, h2o_angry_img, 85, 370, 370)
        else:
            draw_picture_centered(screen, h2o_face_img, 90, 260, 230)
    
        # draw hp 
        draw_hp (screen, player_hp)
        

    # GP == 2 (game over)
    elif gp_num == 2:
        # global declaration so it can be used in other parts of the code as well
        global yes_button_rect
        global no_button_rect
        
        # make the background black 
        screen.fill(BLACK)

        # draw texts
        draw_text(screen, "GAME OVER", 70, 200)
        draw_text(screen, "Play again?", 32, 330)

        # draw yes/no buttons
        draw_picture(screen, yes_button_img, 230, 400, 150, 120)
        draw_picture(screen, no_button_img, 410, 400, 150, 120)

        yes_button_rect = get_visible_rect(yes_button_img, 230, 400, 150, 120)
        no_button_rect = get_visible_rect(no_button_img, 410, 400, 150, 120)
        

    # GP == 3 (start screen)
    elif gp_num == 3:

        # make the background black 
        screen.fill(BLACK)

        # draw H2O
        draw_picture_centered(screen, h2o_plain_img, 50, 260, 230)

        # draw text
        draw_text(screen, "Unstable", 80, 300)
        draw_text(screen, "Press any key or click to start", 20, 500)

    # GP == 4 (inscruction)
    elif gp_num == 4:
        # make the background black 
        screen.fill(BLACK)

        draw_picture_centered(screen, h2o_plain_img, 30, 140, 120)

        draw_text(screen, "How To Play", 30, 170)
        draw_text(screen, "Use WASD to move & dodge attacks.", 15, 250)
        draw_text(screen, "Collect Cl2 for +25% damage ", 15, 300)
        draw_text(screen, "on your next attack.", 15, 320)
        draw_text(screen, "Press SPACE on the fire to", 15, 370)
        draw_text(screen, "stop the waterdrop and attack.", 15, 390)       
        draw_text(screen, "Press any key or click to continue", 18, 490)




# [SP] --- PREVIEW CODE (only runs when running ui.py directly) ---

if __name__ == "__main__":
    pygame.init()
    
    GP = 0  # Change this to 0, 1, or 2 to start on a different screen
    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if GP == 2 and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if no_button_rect.collidepoint(event.pos) == True:
                    running = False    

          
            # Press 0, 1, or 2 to switch between game phases
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_0:
                    GP = 0
                elif event.key == pygame.K_1:
                    GP = 1
                elif event.key == pygame.K_2:
                    GP = 2
                elif event.key == pygame.K_3:
                    GP = 3
                elif event.key == pygame.K_4:
                    GP = 4
        gp_init(GP)
        pygame.display.flip()  # Updates the screen so you can see what was drawn
        clock.tick(60)

    pygame.quit()