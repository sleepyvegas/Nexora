
import sys

from PySide6.QtWidgets import QApplication

from nexora.ui.main_window import MainWindow


def create_application() -> QApplication:
    return QApplication(sys.argv)


def run() -> int:
    application = create_application()

    window = MainWindow()
    window.show()

    return application.exec()
