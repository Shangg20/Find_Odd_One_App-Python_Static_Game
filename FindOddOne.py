import sys
from PyQt5.QtWidgets import QApplication, QSlider, QScrollArea, QStackedWidget, QMainWindow, QLabel, QFrame, QHBoxLayout, QGroupBox, QGridLayout, QDialog, QPushButton, QWidget, QVBoxLayout
from PyQt5.QtGui import QPixmap, QMovie, QColor
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
import pygame
import random
from PyQt5 import uic   
import game_menu_rc
import pause_rc
import game_over_rc
import settings_rc


class MainWindow(QFrame):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Color Sequence Game")
        self.setGeometry(0, 0, 1000, 700)
        self.setWindowFlags(Qt.FramelessWindowHint)  # Optional: Make the window frameless
        self.center_window()
        # Create a QStackedWidget to manage screens
        self.stacked_widget = QStackedWidget(self)
        self.stacked_widget.setGeometry(0, 0, 1000, 700)

        # Add screens to the QStackedWidget
        self.game_loading = GameLoading(self)
        self.game_menu = GameMenu(self)
        self.gameplay_screen = GamePlay(self)
        self.settings_screen = Settings(self)
        self.info_screen = AboutGameWindow(self)

        self.stacked_widget.addWidget(self.game_loading)
        self.stacked_widget.addWidget(self.game_menu)
        self.stacked_widget.addWidget(self.gameplay_screen)
        self.stacked_widget.addWidget(self.settings_screen)
        self.stacked_widget.addWidget(self.info_screen)

        # Start with the splash screen
        self.stacked_widget.setCurrentWidget(self.game_loading)

        # Connect splash screen to transition to the game menu
        self.game_loading.finished.connect(self.show_game_menu)
    
    def center_window(self):
        """Center the MainWindow on the screen."""
        screen_geometry = QApplication.primaryScreen().availableGeometry()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_geometry.center())
        self.move(window_geometry.topLeft())

    def show_game_menu(self):
        """Switch to the GameMenu."""
        self.stacked_widget.setCurrentWidget(self.game_menu)

        if not pygame.mixer.get_init():  # Initialize the mixer if not already initialized
            pygame.mixer.init()

        if not pygame.mixer.music.get_busy():  # Check if music is already playing
            pygame.mixer.music.load("C:/Workspace/FindOddOne/ariane.mp3")
            pygame.mixer.music.play(-1)  # Loop indefinitely
            pygame.mixer.music.set_volume(0.5)

    def show_gameplay_screen(self):
        """Switch to the GameplayScreen."""
        self.stacked_widget.setCurrentWidget(self.gameplay_screen)

    def show_settings_screen(self):
        """Switch to the Settings screen."""
        self.stacked_widget.setCurrentWidget(self.settings_screen)

    def show_info_screen(self):
        """Switch to the Mechanics screen."""
        self.stacked_widget.setCurrentWidget(self.info_screen)

    

class GameLoading(QFrame):
    finished = pyqtSignal()  # Signal to indicate loading is finished
    
    def __init__(self, parent=None):
        super().__init__(parent)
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
        layout = QVBoxLayout()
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
        self.finished.emit()

class GameMenu(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi("C:/Workspace/FindOddOne/ui/game_menu.ui", self)
        self.controller = controller
        self.setWindowFlags(Qt.Window)
        self.setup_buttons()
        self.center_window()
        self.setWindowFlags(Qt.FramelessWindowHint)
    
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
        self.controller.show_gameplay_screen()

    def open_settings(self):
        self.controller.show_settings_screen()

    def open_info(self):
        self.controller.show_info_screen()

    def close_game(self):
        QApplication.instance().quit()



class GamePlay(QFrame):   
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("Which One Is Weird?")
        self.setGeometry(0, 0, 1000, 700)
        self.setFixedSize(1000, 700)
        self.setWindowFlags(Qt.FramelessWindowHint)

       
        self.WindowCenter()
        self.initUI()
        self.generate_grid()
       

    def WindowCenter(self):
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_geometry.center())
        self.move(window_geometry.topLeft())

    def initUI(self):
        self.background_label = QLabel(self)
        self.background_label.setGeometry(0, 0, 1000, 700)
        self.background_label.setPixmap(QPixmap("C:/Workspace/FindOddOne/images/game_play_bg.png"))
        self.background_label.setScaledContents(True)  

        self.grid_size = 2
        self.score = 0
        self.timer_left = 10
        self.base_color_diff = 30
        self.buttons = []

        self.TimeCounter = QTimer()
        self.TimeCounter.setInterval(1000)
        self.TimeCounter.timeout.connect(self.updateTime)


        self.pause_button = QPushButton(self)
        self.pause_button.setGeometry(870,20,100,100)
        self.pause_button.setStyleSheet("""
            QPushButton {
                background-image: url(C:/Workspace/FindOddOne/images/pause_button.png);
                border: none;                 
            }
        """)
        self.pause_button.clicked.connect(self.pause_game)

        #Layout for the label such as score , time, grid layout

        Outer_layout = QVBoxLayout()
        Outer_layout.setAlignment(Qt.AlignCenter)
        Time_and_score_layout = QHBoxLayout()
        self.Grid_Group_Box = QGroupBox()
        self.Grid_Layout = QGridLayout()
        self.Grid_Layout.setContentsMargins(20,10,20,20)
        self.Grid_Layout.setSpacing(10)

        Outer_layout.addLayout(Time_and_score_layout)
        Outer_layout.addWidget(self.Grid_Group_Box)

        self.Grid_Group_Box.setFixedSize(550,450)
        self.Grid_Group_Box.setLayout(self.Grid_Layout)
        self.Grid_Group_Box.setStyleSheet("""
            QGroupBox {
                border: 2px solid #9ACD32;
                border-radius: 30px;
                background-color: rgba(154, 205, 50, 0.9); 
    }
""")

        self.setLayout(Outer_layout)

        self.timer = QLabel(f"Time: {self.timer_left}")
        self.timer.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;  
                color: white;  
                background-color: #1DB954;  
                padding: 5px;  
                border-radius: 10px;  
            }
        """)
        
        self.score_board = QLabel(f"Score: {self.score}")
        self.score_board.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;  
                color: white;  
                background-color: #1DB954;  
                padding: 5px;  
                border-radius: 5px;  
            }
        """)   

        Time_and_score_layout.addWidget(self.timer)
        Time_and_score_layout.addWidget(self.score_board)

        


    def generate_grid(self):
        for btn in self.buttons:
            self.Grid_Layout.removeWidget(btn)
            btn.deleteLater()
        self.buttons.clear()

        # determine the number of buttons
        total_number_of_buttons = self.grid_size **2

        #randomly generates the weird one in the tiles of buttons
        odd_index = random.randint(0,total_number_of_buttons -1)

        #used to generate the normal buttons

        base_color_r =random.randint(50,200)
        base_color_g =random.randint(50,200)
        base_color_b =random.randint(50,200)

        # controls the difficulty of the game ensuring the game becomes difficult gradually
        difficulty = max(5, self.base_color_diff - self.score // 3)

        #components for the odd button

        odd_color_r = min(255, max(0, base_color_r + random.choice([-difficulty, difficulty])))
        odd_color_g = min(255, max(0, base_color_g + random.choice([-difficulty, difficulty])))
        odd_color_b = min(255, max(0, base_color_b + random.choice([-difficulty, difficulty])))


        # creates the odd and the base color
        base_color = QColor(base_color_r, base_color_g, base_color_b)
        odd_color = QColor(odd_color_r, odd_color_g, odd_color_b)


        #calculate the button size relative to the group box

        groupBox_width = self.Grid_Group_Box.width()
        groupBox_height = self.Grid_Group_Box.height()

        #calculate the number ofnthe columns and rows 
        rows = self.grid_size
        cols = self.grid_size

         # to automatically adjust button size
        scaling_factor = 0.9  # Adjust this value to scale the buttons
        button_width = int((groupBox_width // cols) * scaling_factor)
        button_height = int((groupBox_height // rows) * scaling_factor)

        button_size = min(button_width, button_height)

         # Set a minimum button size to prevent buttons from being too small
        button_size = max(button_size, 20)

        #generate the buttons
        for i in range(total_number_of_buttons):
            btn = QPushButton("")
            btn.setFixedSize(button_size, button_size)
            color = odd_color if i == odd_index else base_color
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color.name()};
                    border-radius: 20px;
                    border: 2px solid white;
                    margin:3px;
                }}
                QPushButton:hover {{
                    border: 2px solid;
                }}
            """)

            if i == odd_index:
                btn.clicked.connect(self.correct_answer)
            else:
                btn.clicked.connect(self.incorrect_answer)

            self.buttons.append(btn)
            self.Grid_Layout.addWidget(btn, i // self.grid_size, i % self.grid_size)

#initialize when the answer is wrong 
    def incorrect_answer(self):
        self.score_board.setText(f"Score: {self.score}")

        self.timer_left = max(0, self.timer_left - 2)

        self.timer.setText(f"Time: {self.timer_left}")

        if self.timer_left == 0:
            self.gameover_message()
       
    
#initialize when the user selected the correct answer
    def correct_answer(self):
        self.score += 1
        self.score_board.setText(f"Score: {self.score}")
        self.timer_left += 1        


        if self.timer_left > 10:
            self.timer_left = 10

        self.timer.setText(f"Time: {self.timer_left}")

        if self.score %4 == 0:
            self.grid_size += 1

        self.generate_grid()

#restart the game 
    def retry_game(self):

        self.score = 0
        self.timer_left = 10
        self.grid_size = 2
        self.score_board.setText("Score: 0")
        self.timer.setText("Time: 10")
        self.TimeCounter.start(1000)
        self.generate_grid()
        
        self.GameOverWindow.hide()

        for btn in self.buttons:
            btn.setEnabled(True)
        
        

#gameover message
    def Game_Over(self):
        self.timer_left = 0 

        if self.timer_left == 0:
            self.TimeCounter.stop()
            self.gameover_message()
 # Ensure timer stops
        for btn in self.buttons:
            btn.setEnabled(False)
              

    def updateTime(self):
        self.timer_left -= 1
        self.timer.setText(f"Time: {self.timer_left}")
        if self.timer_left == 0:
            self.timer_left = 0
            self.TimeCounter.stop()
            self.gameover_message()
           

    def gameover_message(self):
        self.GameOverWindow = QDialog()
        uic.loadUi("C:/Workspace/FindOddOne/ui/game_over.ui", self.GameOverWindow)
        self.GameOverWindow.setWindowFlags(Qt.FramelessWindowHint)

        # Connect buttons from the UI file
        retry_button = self.GameOverWindow.findChild(QPushButton, "retry_button")
        home_button = self.GameOverWindow.findChild(QPushButton, "home_button")

        if retry_button:
            retry_button.clicked.connect(self.retry_game)
        if home_button:
            home_button.clicked.connect(self.go_to_game_menu)

        # Show the Game Over dialog

        self.GameOverWindow.exec()
    
    def go_to_game_menu(self):
        if hasattr(self, 'GamePausedWindow') and self.GamePausedWindow.isVisible():
            self.GamePausedWindow.close()  
        if hasattr(self, 'GameOverWindow') and self.GameOverWindow.isVisible():
            self.GameOverWindow.close()
        self.TimeCounter.stop()  # Stop timer when going to menu
        self.timer_left = 10      # Reset timer to initial value
        self.timer.setText(f"Time: {self.timer_left}")
        self.controller.show_game_menu()

    def pause_game(self):
        self.TimeCounter.stop()
        self.GamePausedWindow = QDialog()
        uic.loadUi("C:/Workspace/FindOddOne/ui/game_paused.ui", self.GamePausedWindow)
        self.GamePausedWindow.setWindowFlags(Qt.FramelessWindowHint) 

        # Connect buttons from the UI file
        play_button = self.GamePausedWindow.findChild(QPushButton, "play_button")
        restart_button = self.GamePausedWindow.findChild(QPushButton, "restart_button")
        home_button = self.GamePausedWindow.findChild(QPushButton, "home_button")

        if play_button:
            play_button.clicked.connect(self.resume_btn_open)
        if restart_button:
            restart_button.clicked.connect(self.restart_game)
        if home_button:
            home_button.clicked.connect(self.go_to_game_menu)
        
        self.GamePausedWindow.exec()
        

    #controls the events of opening and closing the qdialogue widget

    def resume_btn_open(self):
        self.GamePausedWindow.close()
        self.TimeCounter.start()

    def restart_game(self):

        self.score = 0
        self.timer_left = 10
        self.grid_size = 2
        self.score_board.setText("Score: 0")
        self.timer.setText("Time: 10")
        self.TimeCounter.start(1000)
        self.generate_grid()
        
        self.GamePausedWindow.hide()

        for btn in self.buttons:
            btn.setEnabled(True)
    
    def showEvent(self, event):
        super().showEvent(event)
        self.TimeCounter.start(1000)  # Start timer when Gameplay screen is shown

    def hideEvent(self, event):
        super().hideEvent(event)
        self.TimeCounter.stop()  # Stop timer when Gameplay screen is hidden

class Settings(QFrame):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi("C:/Workspace/FindOddOne/ui/settings.ui", self)
        self.controller = controller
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
        self.controller.show_game_menu()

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

class AboutGameWindow(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("Game - About Section")
        self.setGeometry(100, 50, 1000, 700)  # Main window size

        
        #background image
        background_image = QPixmap("C:\Workspace\FindOddOne\images\game_play_bg.png")

        self.background = QLabel(self)
        self.background.setPixmap(background_image)
        self.background.setScaledContents(True)
        self.background.setGeometry(0,0,1000,700)

        #back button 
        self.backbutton = QPushButton(self)
        self.backbutton.setGeometry(895,10,81,81)

        self.backbutton.setStyleSheet("""
            QPushButton {
                background-image: url('images/close_button_GO.png');  /* adjust path */
                background-repeat: no-repeat;
                background-position: center;
                border: none;
                border-radius: 39px;
                padding: 10px;
                color: white;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: rgba(0, 0, 0, 0.2);  /* overlay effect */
            }
        """)

        self.backbutton.clicked.connect(self.close)

        # Main layout to center groupbox
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignCenter)

        # GroupBox
        group_box = QGroupBox()
        group_box.setFixedSize(800, 550)  # Size of the box
        group_box.setStyleSheet("""
            QGroupBox {
                background-color: #9ACD32; /* Semi-transparent green */
                color: white;
                font-size: 18px;
                border-radius: 20px;
                padding: 30px;
                border: 2px solid #4CAF50; /* Green border */
            }
        """)

        # Scroll Area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        # Custom Scrollbar Styling
        scroll_area.setStyleSheet("""
            QScrollArea {
                background-color: rgba(38, 166, 91, 0.4);  /* semi-transparent black */
                border: none;
                border-radius: 15px
            }
            QScrollArea > QWidget > QWidget {
                background: transparent;
            }
            QScrollArea > QWidget {
                background: transparent;
            }
            QScrollArea > QViewport {
                background: transparent;
            }

            QScrollBar:vertical {
                background: transparent;
                width: 18px;
                margin: 0px;
                border-radius: 3px;
            }
            QScrollBar::handle:vertical {
                background: #107808;
                min-height: 20px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical:hover {
                background: #66d9ff;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
                background: none;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: none;
            }
        """)


        # Scroll content
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)

        # Long about text
        about_text = (
           """Prepare for a giggle-inducing, brain-bending adventure with Which One's Weird? the wildly fun game created by the ingenious minds at Team OPA! Get ready to flex your observation muscles, test your color-spotting skills, and maybe even discover a hidden talent for spotting the hilariously out-of-place.

This isn't your grandma's "find the difference" game (unless your grandma has exceptionally sharp eyes and a penchant for playful chaos!). Which One's Weird? takes the classic odd-one-out concept and throws it into a vibrant, fast-paced, and utterly addictive blender.

This isn't your grandma's "find the difference" game (unless your grandma has exceptionally sharp eyes and a penchant for playful chaos!). Which One's Weird? takes the classic odd-one-out concept and throws it into a vibrant, fast-paced, and utterly addictive blender.

Here's what makes this game so uniquely weird (in the best possible way!):

A Kaleidoscope of Colors: We're not just talking about subtle shades here. We're talking bold, bright, and sometimes bizarre color combinations that'll make your eyes pop! Your mission? To spot the single item that dares to be a different color from the rest. It's a colorful challenge that's as visually stimulating as it is mentally engaging.

From Easy Peasy to Seriously Tricky: We start you off gently, with a manageable handful of choices. But don't let that fool you! As you progress, the number of items explodes, and the color differences become increasingly subtle (and sometimes hilariously unexpected). Get ready for a real test of your observation skills and your ability to resist the urge to scream, "I can't find it!"

Tick-Tock! The 10-Second Countdown: Every level is a race against time. You've got a mere 10 seconds to pinpoint the weird one before the timer runs out. The pressure is on, the stakes are high, and the adrenaline is pumping! It's a heart-stopping, laugh-out-loud experience that'll keep you coming back for more.

Game Over? Try Again, Silly! Running out of time doesn't mean the fun is over. It just means it's time to sharpen your focus, hone your skills, and prepare for another round of colorful chaos. There's no limit to the number of times you can try, so keep those eyes peeled and those brains buzzing!

More Than Just a Game: While we're all about the laughs and the thrills, Which One's Weird? secretly helps players develop crucial skills like observation, color recognition, and quick thinking. It's learning disguised as pure, unadulterated fun!

So, gather your friends, family, or even your pet goldfish (if it can operate a touchscreen!), and prepare to dive into the wonderfully weird world of Which One's Weird? Get ready for a game that's as addictive as it is hilarious. Enjoy!

           """
        ) 

        sample = QPixmap("The_ODD_One_project/sampleimage.png")
        content_label = QLabel(group_box)
        content_label.setPixmap(sample)
        content_label.setScaledContents(True)
        content_label.setGeometry(0,0,800,600)
        
        
        label = QLabel(about_text)
        label.setWordWrap(True)
        label.setStyleSheet("font-size: 25px; padding: 10px; background:none; color: white; font-family: Times New Roman")
        content_layout.addWidget(label)
        label.setAlignment(Qt.AlignCenter)

        scroll_area.setWidget(content_widget)

        # Layout for groupbox
        group_box_layout = QVBoxLayout()

                # Title Label (outside scroll area, inside group box)
        title_label = QLabel("Which One's Weird?\nA Hilariously Challenging Game from Team OPA!")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: white;
            padding: 5px;
            font-family: Comic Sans MS;
        """)
        group_box_layout.addWidget(title_label)

        # Add some space before scroll area (optional)
        group_box_layout.addSpacing(10)

        group_box_layout.addWidget(scroll_area)
        group_box.setLayout(group_box_layout)

        # Add groupbox to main layout
        main_layout.addWidget(group_box)

    def close(self):
        self.controller.show_game_menu()
        if hasattr(self, 'GamePausedWindow') and self.GamePausedWindow.isVisible():
            self.GamePausedWindow.close()  
        if hasattr(self, 'GameOverWindow') and self.GameOverWindow.isVisible():
            self.GameOverWindow.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())