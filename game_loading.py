from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget
from PyQt5.QtGui import QPixmap, QMovie
from PyQt5.QtCore import Qt, QTimer
import sys


class GameLoading(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Loading Screen") 
        self.setFixedSize(1000, 700)  
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setup_background()
        self.setup_spinner()
        self.center_window()

        QTimer.singleShot(3000,self.close_loading_screen)
    
    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())

    def setup_background(self):
  
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0) 
        layout.setSpacing(0) 

        background_label = QLabel(self)
        background_label.setPixmap(QPixmap("C:/Workspace/FindOddOne/images/game_ui.jpg"))  
        background_label.setScaledContents(True) 

        layout.addWidget(background_label)

    def setup_spinner(self):
        spinner_label = QLabel(self)
        spinner_label.setAlignment(Qt.AlignCenter)

        spinner_label.setFixedSize(300, 200)
        spinner_label.setStyleSheet("Background: transparent;")
        spinner_movie = QMovie("C:/Workspace/FindOddOne/ui/loading-4.gif")  
        spinner_label.setMovie(spinner_movie)
        spinner_movie.start()

        offset_x = 0  # Keep it centered horizontally
        offset_y = 130  # Move it 100 pixels downward
        spinner_label.move(
            (self.width() - spinner_label.width()) // 2 + offset_x,
            (self.height() - spinner_label.height()) // 2 + offset_y
        )

    def close_loading_screen(self):
        from game_menu_screen import GameMenu
        self.close()
        self.game_menu = GameMenu()
        self.game_menu.show()

    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    loading_screen = GameLoading()
    loading_screen.show()
    sys.exit(app.exec_())