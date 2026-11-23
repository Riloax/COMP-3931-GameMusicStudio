import sys
from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QComboBox, QPushButton, QProgressBar, QSlider,
)

from states import STATES

TRACKS_DIR = Path("tracks")
SLOT_COUNT = 4
DEFAULT_ORDER = ["Cathedral", "Underwater", "Low Health", "Flashback"]

class MainWindow(QWidget):

    def update_techniques(self):
        for box, label in zip(self.slot_boxes, self.slot_labels):
            techniques = STATES[box.currentText()]["techniques"]
            lines = [f"• {t}" for t in techniques]
            label.setText("Techniques:\n" + "\n".join(lines))




    def __init__(self):
        # Initialize the main window
        super().__init__()
        self.setWindowTitle("Game Music Studio")
        self.resize(1200, 800)

        # Create the main layout and set it for the window
        main = QVBoxLayout()
        self.setLayout(main)

        # Create the top layout for track selection
        top = QHBoxLayout()
        top.addWidget(QLabel("Select Game Track:"))
        self.track_box = QComboBox()
        for path in sorted(TRACKS_DIR.glob("*.wav")):
            self.track_box.addItem(path.stem, path)
        top.addWidget(self.track_box)
        top.addStretch()
        main.addLayout(top)

        # Create a progress bar to show the playback progress
        self.progress = QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setFixedHeight(8)
        main.addWidget(self.progress)

        # Create a grid layout for the effect slots and their corresponding labels
        grid = QGridLayout()
        self.slot_boxes = []
        self.slot_labels = []
        for i in range(SLOT_COUNT):
            box = QComboBox()
            box.addItems(list(STATES))
            box.setCurrentText(DEFAULT_ORDER[i])

            label = QLabel()
            label.setAlignment(Qt.AlignmentFlag.AlignTop)

            grid.addWidget(box, 0, i)
            grid.addWidget(label, 1, i)
            grid.setColumnStretch(i, 1)

            self.slot_boxes.append(box)
            self.slot_labels.append(label)
            box.currentTextChanged.connect(self.update_techniques)
        main.addLayout(grid)
        self.update_techniques()

        # Create a horizontal layout for the effect amount slider and its label
        amount_row = QHBoxLayout()
        amount_row.addWidget(QLabel("Effect Amount:"))
        self.amount_slider = QSlider(Qt.Orientation.Horizontal)
        self.amount_slider.setRange(0, 100)
        self.amount_slider.setValue(100)
        self.amount_label = QLabel("100%")
        self.amount_slider.valueChanged.connect(
            lambda value: self.amount_label.setText(f"{value}%"))
        amount_row.addWidget(self.amount_slider)
        amount_row.addWidget(self.amount_label)
        main.addLayout(amount_row)

        # Create a horizontal layout for the play and stop buttons
        buttons = QHBoxLayout()
        self.play_buttion = QPushButton("Play")
        self.stop_button = QPushButton("Stop")
        buttons.addWidget(self.play_buttion)
        buttons.addWidget(self.stop_button)
        main.addLayout(buttons)

        main.addStretch()






if __name__ == "__main__":
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec())
