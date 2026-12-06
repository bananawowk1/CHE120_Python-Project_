"""
Draw the game's screens
"""

import pygame
pygame.init()

# From main.py (delete when combining!)
size = [800, 600] #window size
color = (0,0,0) #bg colour
screen = pygame.display.set_mode(size)

# initialize the hp of the player and the enemy to 100
player_hp = 100 
enemy_hp = 100

# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
LIGHT_BLUE = (100, 200, 255)

# Load images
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



# Function for placing image on the screen & resizing
def draw_picture(screen, image, x, y, width, height):
    """
    Draw an image, resized to the given width and height.
    """
    image = pygame.transform.scale(image, (width, height))
    screen.blit(image, (x,y))


# Function for placing image on the screen & resizing
def draw_picture_centered(screen, image, y, width, height):
    """
    Draw an image, resized to the given width and height, horizontally centered.
    """
    image = pygame.transform.scale(image, (width, height))
    rect = image.get_rect(centerx=screen.get_width() // 2,top=y)
    screen.blit(image, rect)


# Fuction for writing text on the screen
def draw_text(screen, text, size, y):
    """
    Draw text that is horizontally cenetered on the screen
    """
    colour = WHITE

    # Render text on screen
    font = pygame.font.Font(None, size)
    text_screen = font.render(text, True, colour)
    
    # Get rectangle and set its horizontal centre to the screen's center
    text_rect = text_screen.get_rect(centerx=screen.get_width() // 2 , top=y)     
    
    # Draw the text onto the screen
    screen.blit(text_screen, text_rect)


# Funciton for drawing hearts (hp)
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
    

# Function for initializing screens for different game phases
def gp_init(gp_num):

    # GP == 0 (dodging phase)
    if gp_num == 0:

        # make the background black 
        screen.fill(BLACK)

        # draw beaker and na 
        draw_picture_centered(screen, beaker_img, 250, 500, 300)
        draw_picture_centered(screen, na_img, 400, 30, 30)

        # draw H2O 
        if enemy_hp < 30: 
            draw_picture_centered(screen, h2o_angry_img, 50, 250, 250)
        else:
            draw_picture_centered(screen, h2o_face_img, 60, 180, 150)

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
        draw_picture_centered(screen, rectangle_img, 140, 800, 430)
        draw_picture_centered(screen, waterdrop_img, 345, 55, 55)
        
        # draw H2O
        if enemy_hp < 30: 
            draw_picture_centered(screen, h2o_angry_img, 50, 370, 370)
        else:
            draw_picture_centered(screen, h2o_face_img, 50, 260, 230)
    
        # draw hp 
        draw_hp (screen, player_hp)
        

    # GP == 2 (game over)
    elif gp_num == 2:
        draw_text(screen, "GAME OVER", 100, 200)


# --- PREVIEW CODE (only runs when running ui.py directly) ---
# delete when combining

if __name__ == "__main__":
    pygame.init()
    
    current_gp = 0  # Change this to 0, 1, or 2 to start on a different screen
    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Press 0, 1, or 2 to switch between game phases
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_0:
                    current_gp = 0
                elif event.key == pygame.K_1:
                    current_gp = 1
                elif event.key == pygame.K_2:
                    screen.fill(BLACK)  
                    current_gp = 2

        
        gp_init(current_gp)
        pygame.display.flip()  # Updates the screen so you can see what was drawn
        clock.tick(60)

    pygame.quit()