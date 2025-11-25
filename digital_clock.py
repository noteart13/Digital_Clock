import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout
from PyQt5.QtGui import QIcon, QFont, QPixmap
from PyQt5.QtCore import QTimer, QTime, Qt

class  DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel("12:00:00", self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(100, 100, 300, 150)
        self.setWindowIcon(QIcon("clock_icon.png")) 

        vbox = QVBoxLayout()
        self.time_label.setFont(QFont("Arial", 48))
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("color: yellow; font-size: 48px; background-color: black;")
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)  # Update every second
        self.update_time()  # Initial call to set the time immediately
    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)
    
def main():
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()