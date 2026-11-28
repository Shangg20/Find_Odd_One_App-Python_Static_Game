from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QFrame, QPushButton, QMainWindow
from PyQt5.QtCore import Qt
import sys
import game_menu_rc
from gamelogic import GamePlay
from settings import Settings
import pygame
from about import AboutGameWindow

class GameMenu(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("C:/Workspace/FindOddOne/ui/game_menu.ui", self)
        self.setWindowFlags(Qt.Window)
        self.setup_buttons()
        self.center_window()
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.game_music()
    
    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())

    def setup_buttons(self):
        self.start_button = self.findChild(QPushButton, "start_button")
        if self.start_button:
            self.start_button.clicked.connect(self.start_game)
        
        self.exit_button = self.findChild(QPushButton, "exit_button")
        if self.exit_button:
            self.exit_button.clicked.connect(self.close_game)

        self.settings_button = self.findChild(QPushButton, "settings_button")
        if self.settings_button:
            self.settings_button.clicked.connect(self.open_settings)

        self.info_button = self.findChild(QPushButton, "info_button")
        if self.info_button:
            self.info_button.clicked.connect(self.open_info)
    
    def start_game(self):
        self.hide()
        self.gameplay_screen = GamePlay()
        self.gameplay_screen.show()

    def open_settings(self):
        self.hide()
        self.settings_screen = Settings()
        self.settings_screen.show()

    def open_info(self):
        self.hide()
        self.info_screen = AboutGameWindow()
        self.info_screen.show()

    def close_game(self):
        QApplication.instance().quit()

    def game_music(self):
        if not pygame.mixer.get_init():  # Initialize the mixer if not already initialized
            pygame.mixer.init()

        if not pygame.mixer.music.get_busy():  # Check if music is already playing
            pygame.mixer.music.load("C:/Workspace/FindOddOne/ariane.mp3")
            pygame.mixer.music.play(-1)  # Loop indefinitely
            pygame.mixer.music.set_volume(0.5)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    settings_screen = GameMenu()
    settings_screen.show()
    sys.exit(app.exec_())
