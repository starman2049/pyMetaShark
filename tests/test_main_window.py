from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel, QSplitter

from main import MainWindow


def test_main_window_structure(qtbot) -> None:
    window = MainWindow()
    qtbot.addWidget(window)
    window.show()

    central_widget = window.centralWidget()
    assert isinstance(central_widget, QSplitter)
    assert central_widget.orientation() == Qt.Orientation.Vertical
    assert central_widget.count() == 2

    top_widget = central_widget.widget(0)
    bottom_widget = central_widget.widget(1)

    assert isinstance(top_widget, QLabel)
    assert top_widget.text() == "top/Decoded Metadata"

    assert isinstance(bottom_widget, QLabel)
    assert bottom_widget.text() == "bottom/binary data"
