"""Simple preview window for ui.py. Press 1-4 to view each screen."""

import pygame
import ui


pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Chemistry Game UI Preview")
clock = pygame.time.Clock()

# Files
asset_files = {
    "beaker": "assets/beaker.png",
    "na": "assets/Na (coloured).png",
    "cl2": "assets/Cl2 (coloured).png",
    "h2o_plain": "assets/H2O (plain).png",
    "h2o_face": "assets/H2O (face).png",
    "h2o_angry": "assets/H2O (angry).png",
    "fire": "assets/fire.png",
    "heart_full": "assets/heart (full).png",
    "heart_empty": "assets/heart (empty).png",
    "water_drop": "assets/waterdrop.png",
    "fight_button": "assets/fight button.png",
    "water_shot": "assets/water shot.png",
}

# Load images 
images = {}
for name, path in asset_files.items():
    try:
        images[name] = pygame.image.load(path).convert_alpha()
    except (pygame.error, FileNotFoundError):
        print(f"Image not found (will use blank space): {path}")

# Sample positions - needs to be fixed!!!!
player_rect = pygame.Rect(380, 390, 40, 40)
cl2_rects = [
    pygame.Rect(320, 330, 32, 32),
    pygame.Rect(440, 360, 32, 32),
]
water_shot_rect = pygame.Rect(300, 280, 150, 35)
drop_rect = pygame.Rect(365, 275, 40, 40)
hp = 90

# Screen previews - Start on screen 1. Use number keys 1-4 to switch screens.
screen_number = 1
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                screen_number = 1
            elif event.key == pygame.K_2:
                screen_number = 2
            elif event.key == pygame.K_3:
                screen_number = 3
            elif event.key == pygame.K_4:
                screen_number = 4

    if screen_number == 1:
        ui.draw_start_screen(screen, images)
    elif screen_number == 2:
        ui.draw_instructions_screen(screen, images)
    elif screen_number == 3:
        ui.draw_beaker_screen(
            screen, images, player_rect, cl2_rects, hp,
            water_shot_rect=water_shot_rect,
        )
    elif screen_number == 4:
        ui.draw_fire_screen(screen, images, drop_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
