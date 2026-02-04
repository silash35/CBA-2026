import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ColumnLayout {
    id: sidebar

    readonly property int baseInterval: 10 * 1000 // 10 segundos (ms)
    property int interval: 1000
    property double sp_value: 10.3644
    property double noise_intensity: 0.5
    property double alfa1: 0.56
    property double alfa2: 0.3

    spacing: 32

    Text {
        text: "TankSim"
        font.bold: true
        font.pointSize: 24
    }

    ColumnLayout {
        Text {
            text: "Setpoint (SP): " + slider_sp.value.toFixed(1)
        }

        Slider {
            id: slider_sp

            from: 10.3644
            to: 25.74
            stepSize: 0.5
            value: sidebar.sp_value
            Layout.fillWidth: true
            onValueChanged: {
                sidebar.sp_value = value;
            }
        }

    }

    ColumnLayout {
        Layout.alignment: Qt.AlignHCenter
        spacing: 16

        RowLayout {
            spacing: 4

            Text {
                text: "h<sub>1</sub>"
            }

            Switch {
                id: switch_h1

                objectName: "switch_h1"
                checked: true
            }

        }

        RowLayout {
            Text {
                text: "h<sub>2</sub>"
            }

            Switch {
                id: switch_h2

                objectName: "switch_h2"
                checked: true
            }

        }

    }

    RowLayout {
        Layout.alignment: Qt.AlignHCenter

        Text {
            text: "Speed:"
        }

        ComboBox {
            id: speedComboBox

            Layout.fillWidth: true
            model: ["Slow Motion (0.5x)", "Real Time (1x)", "Double Speed (2x)", "10x Speed", "Max Speed"]
            currentIndex: 3
            onCurrentIndexChanged: {
                switch (currentIndex) {
                case 0:
                    sidebar.interval = baseInterval / 0.5;
                    break;
                case 1:
                    sidebar.interval = baseInterval;
                    break;
                case 2:
                    sidebar.interval = baseInterval / 2;
                    break;
                case 3:
                    sidebar.interval = baseInterval / 10;
                    break;
                case 4:
                    sidebar.interval = 1;
                    break;
                default:
                    sidebar.interval = baseInterval;
                }
            }
        }

    }

    ColumnLayout {
        Text {
            text: "Noise intensity: " + slider_noise.value.toFixed(1)
        }

        Slider {
            id: slider_noise

            from: 0
            to: 2
            stepSize: 0.1
            value: sidebar.noise_intensity
            Layout.fillWidth: true
            onValueChanged: {
                sidebar.noise_intensity = value;
            }
        }

    }

    ColumnLayout {
        Text {
            text: "α\u2081: " + slider_alfa1.value.toFixed(2)
        }

        Slider {
            id: slider_alfa1

            from: 0
            to: 1
            stepSize: 0.01
            value: sidebar.alfa1
            Layout.fillWidth: true
            onValueChanged: {
                sidebar.alfa1 = value;
            }
        }

        Text {
            text: "α\u2082: " + slider_alfa2.value.toFixed(2)
        }

        Slider {
            id: slider_alfa2

            from: 0
            to: 1
            stepSize: 0.01
            value: sidebar.alfa2
            Layout.fillWidth: true
            onValueChanged: {
                sidebar.alfa2 = value;
            }
        }

    }

    Timer {
        interval: sidebar.interval
        running: true
        repeat: true
        onTriggered: {
            runner.run(sp_value, noise_intensity, [switch_h1.checked, switch_h2.checked], [sidebar.alfa1, sidebar.alfa2]);
        }
    }

}
