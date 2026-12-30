from PySide6.QtWidgets import (
    QCheckBox,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from config import FREEZE_X_OFFSET, FREEZE_Y_OFFSET
from trainer import Trainer


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.trainer = Trainer()

        self.setWindowTitle("Knightfall Cheats")
        self.setFixedSize(600, 400)

        layout = QVBoxLayout()

        self.pid_input = QLineEdit()
        self.pid_input.setPlaceholderText("Knightfall PID")
        self.attach_button = QPushButton("Attach")
        self.status_label = QLabel("Not attached")
        layout.addWidget(self.pid_input)
        layout.addWidget(self.attach_button)
        layout.addWidget(self.status_label)

        self.coins = QCheckBox("INFINITE COINS")
        self.freezex = QCheckBox("FREEZE X")
        self.freezey = QCheckBox("FREEZE Y")
        self.checkboxes = (self.coins, self.freezex, self.freezey)
        for box in self.checkboxes:
            box.setEnabled(False)
            layout.addWidget(box)

        self.setLayout(layout)

        self.attach_button.clicked.connect(self.attach)
        self.pid_input.returnPressed.connect(self.attach)
        self.coins.toggled.connect(self.trainer.coins_clicked)
        self.freezex.toggled.connect(
            lambda checked: self.trainer.freeze_clicked("x", FREEZE_X_OFFSET, checked)
        )
        self.freezey.toggled.connect(
            lambda checked: self.trainer.freeze_clicked("y", FREEZE_Y_OFFSET, checked)
        )

    def attach(self):
        try:
            pid = int(self.pid_input.text())
            self.trainer.attach(pid)
        except (ValueError, OSError):
            self.status_label.setText("Could not attach to process.")
            for box in self.checkboxes:
                box.setEnabled(False)
            return

        self.status_label.setText(f"Attached to PID {self.trainer.pid}")
        for box in self.checkboxes:
            box.setEnabled(True)
