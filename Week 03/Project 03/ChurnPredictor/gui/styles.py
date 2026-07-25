AI_THEME = """
/* Global Application Style */
QWidget {
    background-color: #1A1A24; /* Deep AI Dark Blue/Black */
    color: #E0E0E0;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 13px;
}

/* Tab Widget */
QTabWidget::pane {
    border: 1px solid #333344;
    background: #1A1A24;
    border-radius: 8px;
}

QTabBar::tab {
    background: #252533;
    color: #8888A0;
    padding: 8px 10px;
    min-width: 180px;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    margin-right: 2px;
    font-weight: bold;
}

QTabBar::tab:selected {
    background: #3A3A52;
    color: #00E5FF; /* Cyan Neon AI Accent */
    border-bottom: 2px solid #00E5FF;
}

QTabBar::tab:hover:!selected {
    background: #2D2D3D;
    color: #FFFFFF;
}

/* Buttons */
QPushButton {
    background-color: #007ACC; /* Blue Accent */
    color: #FFFFFF;
    border: none;
    padding: 10px 20px;
    border-radius: 6px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #0099FF;
}

QPushButton:pressed {
    background-color: #005C99;
}

QPushButton:disabled {
    background-color: #333344;
    color: #555566;
}

/* Specialized Buttons by objectName */
QPushButton#predict_btn, QPushButton#batch_predict_btn {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #8A2BE2, stop:1 #4B0082); /* Purple AI Gradient */
    color: white;
    font-size: 15px;
    border-radius: 8px;
}
QPushButton#predict_btn:hover, QPushButton#batch_predict_btn:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #9B30FF, stop:1 #5C246E);
}

QPushButton#export_btn {
    background-color: #00E5FF;
    color: #000000;
}
QPushButton#export_btn:hover {
    background-color: #33EEFF;
}

/* Input Fields (SpinBoxes, ComboBoxes) */
QSpinBox, QDoubleSpinBox, QComboBox {
    background-color: #252533;
    color: #FFFFFF;
    border: 1px solid #333344;
    border-radius: 4px;
    padding: 5px;
}

QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {
    border: 1px solid #00E5FF; /* Neon Cyan focus */
}

QComboBox::drop-down {
    border: none;
    width: 20px;
}

QComboBox QAbstractItemView {
    background-color: #252533;
    color: #FFFFFF;
    selection-background-color: #3A3A52;
}

/* Frames and Panels */
QFrame {
    background-color: #1E1E2A;
    border-radius: 8px;
    border: 1px solid #2A2A3A;
}

/* Specific Labels */
QLabel {
    background: transparent;
    border: none;
}

QLabel#title_label {
    color: #00E5FF; /* Cyan Neon */
}

/* Table Widget */
QTableWidget {
    background-color: #1E1E2A;
    color: #E0E0E0;
    gridline-color: #333344;
    border: 1px solid #333344;
    border-radius: 6px;
}

QHeaderView::section {
    background-color: #252533;
    color: #00E5FF;
    font-weight: bold;
    padding: 5px;
    border: 1px solid #333344;
}

QTableWidget::item:selected {
    background-color: #3A3A52;
}
"""
