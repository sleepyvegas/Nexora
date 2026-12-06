
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Nexora — Android System Analysis Toolkit")
        self.resize(1100, 700)
        self.setMinimumSize(850, 550)

        self._navigation_buttons: dict[str, QPushButton] = {}

        self._build_interface()

    def _build_interface(self) -> None:
        central_widget = QWidget()
        root_layout = QHBoxLayout(central_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        sidebar = self._create_sidebar()
        self.pages = QStackedWidget()

        self.pages.addWidget(self._create_page(
            "ROM Analyzer",
            "Inspect Android firmware packages and explore their contents.",
        ))
        self.pages.addWidget(self._create_page(
            "Device Explorer",
            "Explore Android device information through ADB.",
        ))
        self.pages.addWidget(self._create_page(
            "Compare",
            "Compare ROMs and Android device configurations.",
        ))

        root_layout.addWidget(sidebar)
        root_layout.addWidget(self.pages, 1)

        self.setCentralWidget(central_widget)
        self._apply_styles()
        self._navigate_to("ROM Analyzer")

    def _create_sidebar(self) -> QWidget:
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(230)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(18, 24, 18, 18)
        layout.setSpacing(10)

        logo = QLabel("NEXORA")
        logo.setObjectName("logo")

        subtitle = QLabel("ANDROID SYSTEM TOOLKIT")
        subtitle.setObjectName("subtitle")

        layout.addWidget(logo)
        layout.addWidget(subtitle)
        layout.addSpacing(30)

        navigation = [
            ("ROM Analyzer", "ROM Analyzer"),
            ("Device Explorer", "Device Explorer"),
            ("Compare", "Compare"),
        ]

        for label, page_name in navigation:
            button = QPushButton(label)
            button.setObjectName("navigationButton")
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setCheckable(True)
            button.clicked.connect(
                lambda checked=False, name=page_name: self._navigate_to(name)
            )

            self._navigation_buttons[page_name] = button
            layout.addWidget(button)

        layout.addStretch()

        version = QLabel("Nexora 0.1.0 · Early Development")
        version.setObjectName("version")
        layout.addWidget(version)

        return sidebar

    @staticmethod
    def _create_page(title: str, description: str) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(48, 42, 48, 42)
        layout.setSpacing(14)

        heading = QLabel(title)
        heading.setObjectName("pageTitle")

        details = QLabel(description)
        details.setObjectName("pageDescription")
        details.setWordWrap(True)

        layout.addWidget(heading)
        layout.addWidget(details)
        layout.addStretch()

        return page

    def _navigate_to(self, page_name: str) -> None:
        page_indexes = {
            "ROM Analyzer": 0,
            "Device Explorer": 1,
            "Compare": 2,
        }

        self.pages.setCurrentIndex(page_indexes[page_name])

        for name, button in self._navigation_buttons.items():
            button.setChecked(name == page_name)

    def _apply_styles(self) -> None:
        self.setStyleSheet("""
            QMainWindow {
                background-color: #111318;
            }

            #sidebar {
                background-color: #191c23;
                border-right: 1px solid #292d36;
            }

            #logo {
                color: #f0f2f5;
                font-size: 25px;
                font-weight: 800;
                letter-spacing: 3px;
            }

            #subtitle {
                color: #858c9a;
                font-size: 9px;
                letter-spacing: 1px;
            }

            QPushButton#navigationButton {
                color: #aeb5c2;
                background-color: transparent;
                border: none;
                border-radius: 7px;
                padding: 12px;
                text-align: left;
                font-size: 13px;
            }

            QPushButton#navigationButton:hover {
                background-color: #252a34;
                color: #ffffff;
            }

            QPushButton#navigationButton:checked {
                background-color: #29364b;
                color: #ffffff;
                font-weight: 600;
            }

            #pageTitle {
                color: #f0f2f5;
                font-size: 30px;
                font-weight: 700;
            }

            #pageDescription {
                color: #9299a7;
                font-size: 14px;
            }

            #version {
                color: #737b89;
                font-size: 10px;
            }
        """)
