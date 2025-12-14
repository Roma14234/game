import pygame
import sys
import colorsys

def main():
    pygame.init()
    screen = pygame.display.set_mode((800,600))
    return screen

def draw_buttons(screen, buttons):
    h = 0.5 
    s = 0.5
    v = 0.5
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    screen.fill((r * 255, g * 255, b * 255))
    for button in buttons:
        pygame.draw.rect(screen, (255, 255, 255), (button["x"], button["y"], button["width"], button["height"]))
        font = pygame.font.Font(None, 36)
        text = font.render(button["text"], 1, (0, 0, 0))
        screen.blit(text, (button["x"] + 10, button["y"] + 10)) 
    pygame.display.flip()


def main_loop(screen, buttons):
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for button in buttons:
                    if button["x"] < event.pos[0] < button["x"] + button["width"] and button["y"] < event.pos[1] < button["y"] + button["height"]:
                        if button["text"] == "Начать игру":
                            game_loop()
                            running = False
                        elif button["text"] == "Настройки":
                            print("Открыть настройки")
                        elif button["text"] == "Выход":
                            pygame.quit()
                            sys.exit()

def game_loop():
   
    pass

def start_game():
    
    pass

def main_menu():
    screen = main()
    buttons = [
        {"text": "Начать игру", "x": 100, "y": 100, "width": 200, "height": 50},
        {"text": "Настройки", "x": 100, "y": 200, "width": 200, "height": 50},
        {"text": "Выход", "x": 100, "y": 300, "width": 200, "height": 50}
    ]
    draw_buttons(screen, buttons)
    main_loop(screen, buttons)

if __name__ == "__main__":
    main_menu()