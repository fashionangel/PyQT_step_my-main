QSS = """QWidget {
    background-color: #562626;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 10px;
    color: #efe3d3;
}

QPushButton {
    background-color: #efe3d3;         
    color: #3a2018;
    border: 2px solid #c4ae96;
    border-radius: 5px;
    padding: 4px;
    min-height: 28px;
    font-weight: 500;
}

QPushButton:hover {
    background-color: #fbf3e8;
    border-color: #d4af37;
}

QPushButton:pressed {
    background-color: #d9c6b0;
}

QPushButton:checked {
    background-color: #b84a27;
    color: #fff8ed;
    border-color: #ffd27d;
    font-weight: bold;
}

QPushButton:disabled {
    background-color: #6b4848;
    color: #a88888;
    border-color: #523737;
}

QPushButton[weekend="true"] {
    background-color: #bea203;
    color: #2b1b1b;
    border-color: #8f7a00;
    font-weight: bold;
}

QPushButton[weekend="true"]:hover {
    background-color: #d4b61a;
    border-color: #fff2b2;
}

QPushButton[weekend="true"]:pressed {
    background-color: #9c8500;
}

QPushButton[weekend="true"]:checked {
    background-color: #8f1d1d;
    color: #ffffff;
    border-color: #ffd966;
}

QPushButton[weekend="true"]:disabled {
    background-color: #7c6a2a;
    color: #b9aa7a;
    border-color: #63541e;
}

QPushButton#navButton {
    background-color: #bea203;
    color: #2b1b1b;
    border: 1px solid #8f7a00;
    border-radius: 8px;
    padding: 6px 18px;
    font-weight: bold;
    font-size: 14pt;
}

QPushButton#navButton:hover   { background-color: #d4b61a; }
QPushButton#navButton:pressed { background-color: #9c8500; }

QLabel#monthLabel {
    font-size: 15pt;
    font-weight: bold;
    color: #f3e6d8;
}

QLabel#weekdayLabel {
    font-weight: bold;
    color: #dcc7b4;
    padding: 6px;
    qproperty-alignment: AlignCenter;
}

QPushButton#addButton {
    background-color: #bea203;
    color: #2b1b1b;
    border: 1px solid #8f7a00;
    border-radius: 6px;
    padding: 8px 12px;
    font-weight: bold;
}

QPushButton#addButton:hover   { background-color: #d4b61a; }
QPushButton#addButton:pressed { background-color: #9c8500; }

QListWidget {
    background-color: #f7efe6;
    color: #3a2018;
    border: 2px solid #8a5a5a;
    border-radius: 6px;
    padding: 6px;
}

QListWidget::item {
    padding: 5px;
    border-radius: 4px;
}

QListWidget::item:selected {
    background-color: #b84a27;
    color: #fff8ed;
}

QLineEdit {
    background-color: #f7efe6;
    color: #3a2018;
    border: 2px solid #8a5a5a;
    border-radius: 5px;
    padding: 7px;
}

QLineEdit:focus {
    border-color: #bea203;
}"""