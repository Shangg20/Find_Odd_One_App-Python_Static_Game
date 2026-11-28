import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QScrollArea,
    QVBoxLayout, QGroupBox, QPushButton
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap

class AboutGameWindow(QWidget):
    def __init__(self):
        super().__init__()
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
        from game_menu_screen import GameMenu
        self.hide()
        self.gamemenu_screen = GameMenu()
        self.gamemenu_screen.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = AboutGameWindow()
    window.show()
    sys.exit(app.exec_())

