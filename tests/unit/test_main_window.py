
import os

os.environ["QT_QPA_PLATFORM"] = "offscreen"

import pytest
from PySide6.QtWidgets import QApplication

from nexora.ui.main_window import MainWindow


@pytest.fixture(scope="module")
def application():
    app = QApplication.instance() or QApplication([])
    yield app


def test_main_window_initializes(application):
    window = MainWindow()

    assert window.windowTitle() == "Nexora — Android System Analysis Toolkit"
    assert window.pages.count() == 3
    assert window.pages.currentIndex() == 0

    window.close()


def test_navigation_changes_page(application):
    window = MainWindow()

    window._navigation_buttons["Device Explorer"].click()
    assert window.pages.currentIndex() == 1

    window._navigation_buttons["Compare"].click()
    assert window.pages.currentIndex() == 2

    window.close()
