import os
import sys

from PySide6.QtGui import QIcon
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle
from PySide6.QtWidgets import QApplication

from Charts.Flow import flowChartManager
from Charts.Level import levelChartManager
from lib.runner import runner

QQuickStyle.setStyle("Imagine")

os.environ["QT_QPA_PLATFORM"] = "xcb"
# os.environ["QT_LOGGING_RULES"] = "*.debug=true"

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(os.path.abspath("icon.png")))
    engine = QQmlApplicationEngine()

    # Load managers
    engine.rootContext().setContextProperty("flowChartManager", flowChartManager)
    engine.rootContext().setContextProperty("levelChartManager", levelChartManager)
    engine.rootContext().setContextProperty("runner", runner)

    engine.addImportPath(os.path.join(os.path.dirname(__file__)))
    engine.load(os.path.join(os.path.dirname(__file__), "main.qml"))

    if not engine.rootObjects():
        sys.exit(-1)
    sys.exit(app.exec())
