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
pygame.init()#resetting the game
size = [1200, 800] #window size
color = (0,0,0) #bg colour
clock = pygame.time.Clock() 
screen = pygame.display.set_mode(size)
SB = 0 #game state variable
player_img = pygame.image.load("assets/Na (coloured).png.png").convert_alpha() #loading the character image
player_img = pygame.transform.scale(player_img, (35,35)) #scaling the character image to 1x1 pixels
player_rect = player_img.get_rect(center=(size[0] // 2, size[1] // 2)) #location variable for the character image

player_speed = 5 #speed variable for the character image
while SB == 0:
    clock.tick(60) #fps
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #if input == quit, game state change to 1(quit)
            SB = 1
    
    keys = pygame.key.get_pressed() #checking for key inputs
    if keys[pygame.K_a]:
        player_rect.x -= player_speed#if key input == a, move the character image left by 5 pixels 
    if keys[pygame.K_d]:
        player_rect.x += player_speed# same as above but for right movement
    if keys[pygame.K_w]:
        player_rect.y -= player_speed#same
    if keys[pygame.K_s]:
        player_rect.y += player_speed#same again lol
    screen.fill(color)
    screen.blit(player_img, player_rect)
    pygame.display.flip()
    

pygame.quit()