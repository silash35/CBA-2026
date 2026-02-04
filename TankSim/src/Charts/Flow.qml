import QtCharts
import QtQuick
import "utils.js" as GraphUtils

ChartView {
    antialiasing: true

    ValueAxis {
        id: axisX

        titleText: "Time / s"
        min: 0
        max: 10
    }

    ValueAxis {
        id: axisY

        titleText: "Flow rate / (cm<sup>2</sup>s<sup>-1</sup>)"
        min: 20
        max: 35
    }

    LineSeries {
        id: qSeries

        name: "Flow rate (q)"
        axisX: axisX
        axisY: axisY
    }

    Connections {
        function onPointAdded(t, q) {
            qSeries.append(t, q);
            GraphUtils.adjustAxes(axisX, t);
        }

        target: flowChartManager
    }

}
