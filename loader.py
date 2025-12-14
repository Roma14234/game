import pygame
import colorsys
import game
import os

def main():
    pygame.init()

    music_file = "assets/music/theme.ogg"
    if os.path.exists(music_file):
        pygame.mixer.music.load(music_file)
        pygame.mixer.music.play(-1)
    else:
        print("Файл музыки не найден")

   
    game.main_menu()

if __name__ == "__main__":
    main()

