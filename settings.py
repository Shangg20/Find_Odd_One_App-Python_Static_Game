from PyQt5 import uic
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QFrame, QPushButton,QSlider
import sys
import settings_rc
import pygame



class Settings(QFrame):
    def __init__(self):
        super().__init__()
        uic.loadUi("C:/Workspace/FindOddOne/ui/settings.ui", self)
        self.setWindowFlags(Qt.Window)
        self.setup_buttons()
        self.center_window()
        self.music_volume_slider()

    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())

    def setup_buttons(self):
        self.settings_button = self.findChild(QPushButton, "close_button")
        if self.settings_button:
            self.settings_button.clicked.connect(self.open_gamemenu)

    def open_gamemenu(self):
        from game_menu_screen import GameMenu
        self.hide()
        self.gamemenu_screen = GameMenu()
        self.gamemenu_screen.show()

    def music_volume_slider(self):
        self.volume_slider = self.findChild(QSlider, "music_horizontalSlider")
        self.volume_slider.setMinimum(0)
        self.volume_slider.setMaximum(100)
        self.volume_slider.setValue(50)  # Set default volume to 50%
        if self.volume_slider:
            self.volume_slider.valueChanged.connect(self.volume_control)   


    def volume_control(self,value):
        # Implement volume control logic here
        volume = value/100  # Convert to a value between 0.0 and 1.0
        pygame.mixer.music.set_volume(volume)
        print(f"Slider Value: {value}, Calculated Volume: {value / 100}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    settings_screen = Settings()
    settings_screen.show()
    sys.exit(app.exec_())
