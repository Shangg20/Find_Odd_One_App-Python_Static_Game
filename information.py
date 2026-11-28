from PyQt5 import uic
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QFrame, QPushButton, QScrollArea, QLabel, QVBoxLayout
import sys
import about_info_rc




class Information(QFrame):
    def __init__(self):
        super().__init__()
        uic.loadUi("C:/Workspace/FindOddOne/ui/information.ui", self)
        self.setWindowFlags(Qt.Window)
        self.setup_buttons()
        self.center_window()

        # Make infoDescription scrollable
        self.setup_scrollable_description()

    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())

    def setup_buttons(self):
        self.info_button = self.findChild(QPushButton, "close_button")
        if self.info_button:
            self.info_button.clicked.connect(self.open_gamemenu)

    def setup_scrollable_description(self):
        # Get scroll area and its content widget
        self.scroll_area = self.findChild(QScrollArea, "description_scrollArea")
        scroll_content = self.scroll_area.widget()  # This gets scrollAreaWidgetContents
        self.info_description = scroll_content.findChild(QLabel, "info_description")

        if self.info_description:
            self.info_description.setWordWrap(True)
            # Add long text to force scroll
 
        print("info_description:", self.info_description)
        print("scroll_area:", self.scroll_area)

    def open_gamemenu(self):
        from game_menu_screen import GameMenu
        self.hide()
        self.gamemenu_screen = GameMenu()
        self.gamemenu_screen.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    info_screen = Information()
    info_screen.show()
    sys.exit(app.exec_())
