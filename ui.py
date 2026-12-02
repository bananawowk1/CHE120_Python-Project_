"""
Draw the game's screens
"""

import pygame


# Dimensions
WIDTH = 800
HEIGHT = 600

# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (40, 120, 200)
LIGHT_BLUE = (100, 200, 255)

FIGHT_BUTTON_RECT = pygame.Rect(310, 405, 180, 80)


def draw_picture(screen, images, name, x, y, width, height):
    """
    Draw an image, resized to the given width and height.
    """
    picture = images.get(name)
    if picture is not None:
        picture = pygame.transform.scale(picture, (width, height))
        screen.blit(picture, (x,y))


def draw_text(screen, words, x, y, size = 30, colour = WHITE):
    """
    Make text and put it on the screen
    """
    font = pygame.font.Font(None, size)
    text_image = font.render(words, True, colour)
    screen.blit(text_image, (x,y))


def draw_centered_text(screen, words, y, size = 30, colour = WHITE):
    """
    Draw horizontally centered text
    """
    font = pygame.font.Font(None, size)
    text_image = font.render(words, True, colour)
    text_rect = text_image.get_rect(center=(WIDTH // 2, y))
    screen.blit(text_image, text_rect)


def draw_start_screen(screen, images):
    """Start screen: H2O boss picture and tap-to-continue message."""
    screen.fill(BLACK)

    draw_picture(screen, images, "h2o_face", 330, 100, 140, 130)
    draw_centered_text(screen, "CHEMISTRY UNDERTALE", 330, 56)
    draw_centered_text(screen, "Tap or press a key to continue", 500, 32, LIGHT_BLUE)


def draw_instructions_screen(screen, images):
    """Instructions and Fight button. main.py handles button clicks."""
    screen.fill(BLACK)

    draw_centered_text(screen, "HOW TO PLAY", 75, 48)
    draw_text(screen, "Move Na inside the beaker and collect Cl2.", 100, 155)
    draw_text(screen, "Avoid the water shot - touching water makes Na explode!", 100, 205, 26)
    draw_text(screen, "When it's your turn to attack, stop the water drop at the dotted line.", 100, 255, 26)
    draw_text(screen, "Click, press Space, or press Enter to stop it.", 100, 305, 28, LIGHT_BLUE)

    draw_picture(screen, images, "fight_button", 310, 405, 180, 80)

    draw_centered_text(screen, "Click Fight to begin", 535, 26, LIGHT_BLUE)


def draw_health (screen, images, hp):
    """
    Draw five hearts
    """

    draw_text(screen, ("HP: " + str(hp) + "%"), 24, 505, 25)

    for num_hearts in range(5):
        x = 24 + num_hearts * 34

    if hp >=  (num_hearts + 1) * 20:
        heart_name = "heart_full"
    elif hp >= num_hearts * 20 + 10:
        heart_name = "heart_empty"

    if heart_name == "heart_full" or heart_name == "heart_empty":
        draw_picture(screen, images, heart_name, x, 535, 30, 30)


def draw_beaker_screen(screen, images, player_rect, cl2_rects, hp, water_shot_rect = None, boss_image = "h2o_face"):
    """
    Draw the beacker screen
    """
    screen.fill(BLACK)

    draw_picture(screen, images, "beaker", 220, 150, 360, 350)
    draw_picture(screen, images, boss_image, 350, 25, 100, 100)

    if water_shot_rect is not None:
        if "water_shot" in images:
            water_image = pygame.transform.scale(
                images["water_shot"], water_shot_rect.size
            )
            screen.blit(water_image, water_shot_rect)
        else:
            pygame.draw.rect(screen, BLUE, water_shot_rect)

    for cl2_rect in cl2_rects:
        if "cl2" in images:
            cl2_image = pygame.transform.scale(images["cl2"], cl2_rect.size)
            screen.blit(cl2_image, cl2_rect)        

    if "na" in images:
        na_image = pygame.transform.scale(images["na"], player_rect.size)
        screen.blit(na_image, player_rect)

    draw_health(screen, images, hp)


def draw_fire_screen(screen, images, drop_rect, boss_image="h2o_angry"):
    """Draw the fire timing screen. main.py moves and stops the water drop."""
    screen.fill(BLACK)

    # H2O changes expression for this screen.
    draw_picture(screen, images, boss_image, 350, 25, 100, 100)

    # Draw the long horizontal bar. - needs to be resized!!!
    bar = pygame.Rect(125, 250, 550, 90)
    pygame.draw.rect(screen, (25, 45, 65), bar)
    pygame.draw.rect(screen, WHITE, bar, 4)

    # Draw a dotted vertical target line in the middle of the bar. 
    target_x = bar.centerx
    for y in range(bar.top + 7, bar.bottom - 7, 15):
        pygame.draw.line(screen, WHITE, (target_x, y), (target_x, y + 7), 3)

    # Draw the moving water drop. - needs to be resized 
    if "water_drop" in images:
        drop_image = pygame.transform.scale(images["water_drop"], drop_rect.size)
        screen.blit(drop_image, drop_rect)

    # Fire is centered below the dotted target line. - small fix needed!!!
    draw_picture(screen, images, "fire", target_x - 45, 370, 90, 90)
