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
size = [800, 600] #window size
color = (0,0,0) #bg colour
clock = pygame.time.Clock() 
screen = pygame.display.set_mode(size)
GP = 0 #Game Phase variable
# 0 = enemy attack, 1 = player turn, 2 = game over

    
while GP != 2:
    clock.tick(60) #fps
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #if input == quit, game state change to 1(quit)
            GP = 2
    screen.fill(color)
    pygame.display.flip()

pygame.quit()