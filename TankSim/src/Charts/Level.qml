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

        titleText: "Level / cm"
        min: 0
        max: 30
    }

    ScatterSeries {
        id: h1SeriesSensor

        name: "h<sub>1</sub> (Sensor)"
        axisX: axisX
        axisY: axisY
        markerShape: ScatterSeries.MarkerShapeCircle
        markerSize: 8
        borderColor: "transparent"
    }

    ScatterSeries {
        id: h2SeriesSensor

        name: "h<sub>2</sub> (Sensor)"
        axisX: axisX
        axisY: axisY
        markerShape: ScatterSeries.MarkerShapeCircle
        markerSize: 8
        borderColor: "transparent"
    }

    LineSeries {
        id: h1SeriesApi

        name: "h<sub>1</sub> (API)"
        axisX: axisX
        axisY: axisY
    }

    LineSeries {
        id: h2SeriesApi

        name: "h<sub>2</sub> (API)"
        axisX: axisX
        axisY: axisY
    }

    LineSeries {
        id: spSeries

        name: "h<sub>2</sub> (SP)"
        axisX: axisX
        axisY: axisY
    }

    Connections {
        function onApiPointAdded(t, h1, h2) {
            h1SeriesApi.append(t, h1);
            h2SeriesApi.append(t, h2);
            GraphUtils.adjustAxes(axisX, t);
        }

        function onSensorPointAdded(t, h1, h2) {
            h1SeriesSensor.append(t, h1);
            h2SeriesSensor.append(t, h2);
            GraphUtils.adjustAxes(axisX, t);
        }

        function onSpPointAdded(t, sp) {
            spSeries.append(t, sp);
            GraphUtils.adjustAxes(axisX, t);
        }

        target: levelChartManager
    }

}
