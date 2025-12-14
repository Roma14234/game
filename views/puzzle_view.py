import pygame
import sys


pygame.init()

screen = pygame.display.set_mode((800, 600))

background_color = (135, 206, 235) 
screen.fill(background_color)

pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()