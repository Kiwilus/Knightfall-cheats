from PySide6.QtCore import QTimer

from config import COIN_OFFSET, COIN_VALUE, WRITE_INTERVAL_MS
from memory import get_stack, read_int, write_int


class Trainer:
    def __init__(self):
        self.pid = 0
        self.stack = 0
        self.timers = {}

    def attach(self, pid):
        stack = get_stack(pid)
        self.pid = pid
        self.stack = stack
        return stack

    def stop_timer(self, key):
        old_timer = self.timers.pop(key, None)
        if old_timer:
            old_timer.stop()

    def start_timer(self, key, offset, value):
        timer = QTimer()
        timer.timeout.connect(
            lambda: write_int(self.pid, self.stack, offset, value)
        )
        timer.start(WRITE_INTERVAL_MS)
        self.timers[key] = timer

    def coins_clicked(self, checked):
        self.stop_timer("coins")
        if checked:
            self.start_timer("coins", COIN_OFFSET, COIN_VALUE)

    def freeze_clicked(self, axis, offset, checked):
        self.stop_timer(axis)
        if checked:
            value = read_int(self.pid, self.stack, offset)
            self.start_timer(axis, offset, value)

    def stop_all(self):
        for key in list(self.timers):
            self.stop_timer(key)
