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
    
pygame.init()#resetting the game

size = [1200, 800] #window size
color = (0,0,0) #bg colour
clock = pygame.time.Clock() 
screen = pygame.display.set_mode(size)

#player image setting
player_img = pygame.image.load("assets/Na (coloured).png").convert_alpha() #loading the character image
player_img = pygame.transform.scale(player_img, (35,35)) #scaling the character image to 1x1 pixels
player_rect = player_img.get_rect(center=(size[0] // 2, size[1] // 2)) #location variable for the character image

player_speed = 5 #speed variable for the character image

#game phase reset to 1.
GP = 1 #game state variable


font = pygame.font.Font(None, 60) #font setting for the text on the screen

#UI image load
rect_img = pygame.image.load("assets/rectangle.png").convert_alpha() #loading the rectangle image
fire_img = pygame.image.load("assets/fire.png").convert_alpha() #loading the fire image
waterdrop_img = pygame.image.load("assets/waterdrop.png").convert_alpha() #loading the waterdrop image

rect_img = pygame.transform.scale(rect_img, (800, 60)) #scaling the rectangle image to 800x60 pixels
fire_img = pygame.transform.scale(fire_img, (60, 80)) #scaling the fire image to 60x80 pixels
waterdrop_img = pygame.transform.scale(waterdrop_img, (30, 45)) #scaling the waterdrop image to 30x45 pixels

rect_box = rect_img.get_rect(center=(size[0] // 2, 550)) #location variable for the rectangle image
fire_rect = fire_img.get_rect(midtop = (rect_box.centerx, rect_box.bottom +15)) #location variable for the fire image
waterdrop_rect = waterdrop_img.get_rect(midleft = rect_box.midleft) #location variable for the waterdrop image
#waterdrop starts from left side of the rectangle image, and fire starts from the bottom of the rectangle image



waterdrop_speed = 10

attack_state = "Moving" #"Moving", "HIt", "Missed"
damage = 0
hit_time = 0



while GP != 2:
    screen.fill(color)
    clock.tick(60) #fps
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #if input == quit, game state change to 1(quit)
            GP = 2
        if GP == 1 and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and attack_state == "Moving":
                attack_state = "Hit"
                hit_time = pygame.time.get_ticks() #saving the time when the attack hits
                
                distance = abs(fire_rect.centerx - waterdrop_rect.centerx) #calculating the distance between the fire and waterdrop
                if distance < 20: 
                    damage = 20 #if the distance is less than 20 pixels, damage = 20
                elif distance < 60:
                    damage = 10 #if the distance is less than 60 pixels, damage = 10
                else:
                    damage = 0 #if the distance is more than 60 pixels, damage = 0
            
    if(GP == 1):
        if attack_state == "Moving":
            waterdrop_rect.x += waterdrop_speed #moving the waterdrop to the right
            if waterdrop_rect.right >= rect_box.right:
                attack_state = "Missed" #if the waterdrop reaches the right end of the rectangle, stop it there
                damage = 0
                hit_time = pygame.time.get_ticks() #saving the time when the attack misses
        
        screen.blit(rect_img, rect_box) #drawing the rectangle image
        screen.blit(fire_img, fire_rect) #drawing the fire image
        screen.blit(waterdrop_img, waterdrop_rect) #drawing the waterdrop image
        if attack_state == "Hit" or attack_state == "Missed":
            if attack_state == "Hit":
                result = text = f"Hit! Damage: {damage}" #if the attack hits, display the damage
                text_color = (150,150,150) #text color for hit
                
            
            
            elif attack_state == "Missed":
                result = text = "Missed!" #if the attack misses, display missed
                text_color = (255,80,80) #text color for missed
                
            dmg_surface = font.render(result, True, text_color) #rendering the text
            dmg_rect = dmg_surface.get_rect(center=(size[0] // 2, 350)) #location variable for the text
            screen.blit(dmg_surface, dmg_rect) #drawing the text
        
        
        
        
        
            if pygame.time.get_ticks() - hit_time >= 1000: #if 1 second has passed since the attack hit or missed, reset the waterdrop position and state
                waterdrop_rect.x = rect_box.left #resetting everything to the initial state
                attack_state = "Moving"
                waterdrop_rect.midleft = rect_box.midleft
                damage = 0
                GP = 0 #change the game state to 0, which is the player movement phase
        
    elif GP == 0:
        keys = pygame.key.get_pressed() #checking for key inputs
        if keys[pygame.K_a]:
            player_rect.x -= player_speed#if key input == a, move the character image left by 5 pixels 
        if keys[pygame.K_d]:
            player_rect.x += player_speed# same as above but for right movement
        if keys[pygame.K_w]:
            player_rect.y -= player_speed#same
        if keys[pygame.K_s]:
            player_rect.y += player_speed#same again lol
        screen.blit(player_img, player_rect)
    
    pygame.display.flip()
    

pygame.quit()