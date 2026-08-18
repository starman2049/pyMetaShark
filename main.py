import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow, QSplitter


class MainWindow(QMainWindow):

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("pyMetaShark")
        self.resize(800, 600)

        splitter = QSplitter(Qt.Orientation.Vertical)

        top_label = QLabel("top/Decoded Metadata")
        top_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        bottom_label = QLabel("bottom/binary data")
        bottom_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        splitter.addWidget(top_label)
        splitter.addWidget(bottom_label)

        self.setCentralWidget(splitter)


def main() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
