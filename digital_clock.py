import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QHBoxLayout, QVBoxLayout, QGridLayout
from PyQt5.QtGui import QIcon, QFont, QPixmap
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 GUI") # Set Name
        self.setGeometry(700, 300, 400, 400) # Set vị trí kích thước
        self.setWindowIcon(QIcon("clock.png")) # Set icon

        label = QLabel(self)
        label.setFont(QFont("Times", 30))
        label.setGeometry(0, 0, 500, 500)
        

    
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()