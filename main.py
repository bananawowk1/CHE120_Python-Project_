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
size = [1600,1000] #window size
color = (0,0,0) #bg colour
clock = pygame.time.Clock() 
screen = pygame.display.set_mode(size)
SB = 0 #game state variable
while SB == 0:
    clock.tick(60) #fps
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #if input == quit, game state change to 1(quit)
            SB = 1
    screen.fill(color)
    pygame.display.flip()

pygame.quit()