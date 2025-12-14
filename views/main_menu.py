import pygame
import sys
import colorsys

def run_game():
    pygame.init()    
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Игра-головоломка")

background_color = (255, 255, 255)

figures = [
        {"x": 100, "y": 100, "width": 50, "height": 50},
        {"x": 200, "y": 200, "width": 50, "height": 50},
        {"x": 300, "y": 300, "width": 50, "height": 50}
]

levels = [
        {"figure1": {"x": 100, "y": 100}, "figure2": {"x": 200, "y": 200}, "figure3": {"x": 300, "y": 300}},
        {"figure1": {"x": 200, "y": 200}, "figure2": {"x": 300, "y": 300}, "figure3": {"x": 100, "y": 100}}
    ]

level = 0
clock = pygame.time.Clock()

while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
              
                    
                    pass
            screen.fill(background_color)
            for figure in figures:
                pygame.draw.rect(screen, (0, 0, 0), (figure["x"], figure["y"], figure["width"], figure["height"]))
            pygame.display.flip()   
            clock.tick(60)  