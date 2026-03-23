from PySide6.QtCore import QObject, Signal, Slot


class FlowChartManager(QObject):
    pointAdded = Signal(float, float)

    @Slot(float, float)
    def pushPoint(self, t, q):
        self.pointAdded.emit(t, q)


flowChartManager = FlowChartManager()
