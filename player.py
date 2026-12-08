"""game process
1. start game
2. reset the game
3. Set up the game(popping up the game window
4. Begin the main event.
- Set FPS
- Collect inputs
-update the screen
- Check for game over
5. Game over
"""
import pygame

WHITE = (255, 255, 255)    
    
from setting import size, color, clock, screen


#player image setting
player_img = pygame.image.load("assets/Na (coloured).png").convert_alpha() #loading the character image
player_img = pygame.transform.scale(player_img, (35,35)) #scaling the character image to 1x1 pixels
player_rect = player_img.get_rect(center=(size[0] // 2, size[1] // 2)) #location variable for the character image

player_speed = 5 #speed variable for the character image

#UI image load
rect_img = pygame.image.load("assets/rectangle.png").convert_alpha() #loading the rectangle image
fire_img = pygame.image.load("assets/fire.png").convert_alpha() #loading the fire image
waterdrop_img = pygame.image.load("assets/waterdrop.png").convert_alpha() #loading the waterdrop image

rect_img = pygame.transform.scale(rect_img, (640, 60)) #scaling the rectangle image to 800x60 pixels
fire_img = pygame.transform.scale(fire_img, (60, 80)) #scaling the fire image to 60x80 pixels
waterdrop_img = pygame.transform.scale(waterdrop_img, (30, 45)) #scaling the waterdrop image to 30x45 pixels

rect_box = rect_img.get_rect(center=(size[0] // 2, 375)) #location variable for the rectangle image
fire_rect = fire_img.get_rect(midtop = (rect_box.centerx, rect_box.bottom + 15)) #location variable for the fire image
waterdrop_rect = waterdrop_img.get_rect(midleft = rect_box.midleft) #location variable for the waterdrop image
#waterdrop starts from left side of the rectangle image, and fire starts from the bottom of the rectangle image



waterdrop_speed = 10


def move_player(player_rect, box):
    keys = pygame.key.get_pressed() #checking for key inputs
    if keys[pygame.K_a]:
        player_rect.x -= player_speed#if key input == a, move the character image left by 5 pixels 
    if keys[pygame.K_d]:
        player_rect.x += player_speed# same as above but for right movement
    if keys[pygame.K_w]:
        player_rect.y -= player_speed
    if keys[pygame.K_s]:
        player_rect.y += player_speed#same mechanism for up and down movement
    player_rect.clamp_ip(box)

def calculate_damage(fire_rect, waterdrop_rect):
    distance = abs(fire_rect.centerx - waterdrop_rect.centerx) #calculating the distance between the fire and waterdrop
    if distance < 20: 
        damage = 20 #if the distance is less than 20 pixels, damage = 20
    elif distance < 60:
        damage = 10 #if the distance is less than 60 pixels, damage = 10
    else:
        damage = 0 #if the distance is more than 60 pixels, damage = 0
    return damage

def move_waterdrop(waterdrop_rect, rect_box):
    waterdrop_rect.x += waterdrop_speed
    if waterdrop_rect.right >= rect_box.right:
        waterdrop_rect.right = rect_box.right
        return True
    return False

def reset_waterdrop(waterdrop_rect, rect_box):
    waterdrop_rect.midleft = rect_box.midleft
