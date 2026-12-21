#imports
import pygame, sys, math, time
pygame.init()
#display
SW = 1000
SH = 1000
screen = pygame.display.set_mode((SW, SH))

#game loop
running = True
while running:
    for event in pygame.event.get():
        if event == pygame.QUIT():
            sys.exit()
            pygame.quit()
            running = False
        