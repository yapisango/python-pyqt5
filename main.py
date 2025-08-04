import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My PyQt5 Application")
        self.setGeometry(100, 100, 800, 600)
        self.setWindowIcon(QIcon("Sango.jpg"))

        label = QLabel("Hello, PyQt5!", self)
        label.setGeometry(0, 0, 500, 100)
        label.setFont(QFont("Arial", 16))
        label.setStyleSheet("color: blue;"
                            "background-color: #6fdcf7;"
                            "font-weight: bold;"
                            "font-style: italic;"
                            "text-decoration: underline;")

        # label.setAlignment(Qt.AlignTop) # VERTICAL TOP
        # label.setAlignment(Qt.AlignBottom) # VERTICAL BOTTOM
        # label.setAlignment(Qt.AlignVCenter) # VERTICAL CENTER

        # label.setAlignment(Qt.AlignRight) # HORIZONTAL RIGHT
        # label.setAlignment(Qt.AlignHCenter) # HORIZONTAL CENTER
        # label.setAlignment(Qt.AlignLeft) # HORIZONTAL LEFT

        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) # HORIZONTAL CENTER + VERTICAL TOP
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom) # HORIZONTAL CENTER + VERTICAL BOTTOM
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter) # HORIZONTAL CENTER + VERTICAL CENTER
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignRight) # HORIZONTAL CENTER + HORIZONTAL RIGHT
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignLeft) # HORIZONTAL CENTER + HORIZONTAL LEFT
        label.setAlignment(Qt.AlignCenter) # VERTICAL CENTER + HORIZONTAL CENTER

        label = QLabel(self)
        label.setGeometry(0, 0, 250, 250)

        pixmap = QPixmap("Sango.jpg")
        label.setPixmap(pixmap)

        label.setScaledContents(True)

        label.setGeometry((self.width() - label.width()) // 2, 
                          (self.height - label.height()) // 2,
                           label.width(),
                           label.height())


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
