from PySide6.QtCore import QObject, Signal, Slot


class LevelChartManager(QObject):
    apiPointAdded = Signal(float, float, float)
    sensorPointAdded = Signal(float, float, float)
    spPointAdded = Signal(float, float)

    @Slot(float, float, float)
    def pushApi(self, t, h1, h2):
        self.apiPointAdded.emit(t, h1, h2)

    @Slot(float, float, float)
    def pushSensor(self, t, h1, h2):
        self.sensorPointAdded.emit(t, h1, h2)

    @Slot(float, float)
    def pushSp(self, t, sp):
        self.spPointAdded.emit(t, sp)


levelChartManager = LevelChartManager()
