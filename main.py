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
pygame.init()
size = [800,1600]
color = (0,0,0)
clock = pygame.time.Clock()
screen = pygame.display.set_mode(size)
SB = 0
while SB == 0:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            SB = 1
    screen.fill(color)
    pygame.display.flip()

pygame.quit()