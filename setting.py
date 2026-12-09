import pygame
pygame.init()
size = [800,600] #[SK]Setting the size of the window to 800x600 pixels
color = (0,0,0) #[SK]Setting the background color to black
clock = pygame.time.Clock() #[SK]Creating a clock object to control the frame rate of the game
screen = pygame.display.set_mode(size)#[SK]Creating a window with the specified size