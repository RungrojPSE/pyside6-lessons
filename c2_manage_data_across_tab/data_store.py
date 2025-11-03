from PySide6.QtCore import QObject, Signal

class DataStore(QObject):
    counter_updated = Signal(int)  # Signal to notify when counter changes

    def __init__(self):
        super().__init__()
        self._counter = 0

    @property
    def counter(self):
        return self._counter

    def set_counter(self, value):
        self._counter = value
        self.counter_updated.emit(self._counter)