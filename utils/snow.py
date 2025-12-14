import arcade
from utils.snow import Snowfall
from utils.loader import load_font, load_music


class MainMenuView(arcade.View):

    def __init__(self):
        super().__init__()
        self.snow = Snowfall(120, 800, 600)

        # Шрифт: просто имя файла, loader сам добавляет assets/fonts
        self.font_path = load_font("SnowRegular.ttf")
        arcade.load_font(self.font_path)

        # Музыка: loader сам добавляет assets/music
        music_path = load_music("../music/theme.ogg")
        self.music = arcade.Sound(music_path)
        self.music_player = None

    def on_show(self):
        arcade.set_background_color(arcade.color.BLACK)

        if self.music_player is None:
            # loop=True — зацикливание
            self.music_player = self.music.play(loop=True)

    def on_hide_view(self):
        # Если хочешь, чтобы музыка останавливалась при выходе из меню
        if self.music_player is not None:
            self.music_player.pause()

    def on_draw(self):
        # В Arcade 3.0 вместо start_render()
        self.clear()

        self.snow.draw()

        arcade.draw_text(
            "ЗИМНЯЯ ГОЛОВОЛОМКА",
            400, 450,
            arcade.color.LIGHT_CYAN,
            40,
            anchor_x="center",
            font_name=self.font_path,
        )

        arcade.draw_text(
            "Нажмите ENTER чтобы начать",
            400, 280,
            arcade.color.WHITE,
            20,
            anchor_x="center",
        )

        arcade.draw_text(
            "Настройки: S",
            400, 220,
            arcade.color.WHITE,
            18,
            anchor_x="center",
        )

    def on_update(self, delta_time: float):
        self.snow.update()

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            from views.puzzle_view import PuzzleView
            self.window.show_view(PuzzleView())

        if key == arcade.key.S:
            from views.settings_view import SettingsView
            self.window.show_view(SettingsView())