from PyQt5.QtWidgets import (QApplication,QLabel,QVBoxLayout,QGridLayout,QHBoxLayout,
                             QGroupBox,QFrame,QPushButton,QDialog,QWidget,QFileDialog)
from PyQt5.QtGui import QPixmap,QFont, QMovie,QIcon,QColor
from PyQt5.QtCore import Qt, QTimer
import sys
from PyQt5 import uic
import pause_rc
import game_over_rc

import random



class GamePlay(QFrame):   
    def __init__(self):
        super().__init__()

       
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
        self.TimeCounter.timeout.connect(self.updateTime)
        self.TimeCounter.start(1000)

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
        from game_menu_screen import GameMenu
        if hasattr(self, 'GamePausedWindow') and self.GamePausedWindow.isVisible():
            self.GamePausedWindow.close()  
        if hasattr(self, 'GameOverWindow') and self.GameOverWindow.isVisible():
            self.GameOverWindow.close()
        self.hide()  
        self.game_menu = GameMenu() 
        self.game_menu.show() 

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
    

    

        


if __name__ =="__main__":

    app = QApplication(sys.argv)

    GameStartWindow = GamePlay()
    GameStartWindow.show()
    sys.exit(app.exec_())