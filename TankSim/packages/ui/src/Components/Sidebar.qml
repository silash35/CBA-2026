import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ColumnLayout {
    id: sidebar

    readonly property int baseInterval: 10 * 1000 // 10 seconds (ms)
    property int interval: 1000
    property double sp_value: 10.3644
    property double noise_intensity: 0.5
    property double alfa1: 0.56
    property double alfa2: 0.3
    property bool isPlaying: false
    property double speedMultiplier: 10

    spacing: 16

    Text {
        text: "TankSim"
        font.bold: true
        font.pointSize: 24
    }

    GroupBox {
        Layout.fillWidth: true
        title: "Simulation"

        ColumnLayout {
            width: parent.width
            spacing: 12

            Button {
                Layout.fillWidth: true
                Layout.preferredHeight: 40
                text: sidebar.isPlaying ? "⏸  Pause" : "▶  Start"
                highlighted: sidebar.isPlaying
                onClicked: {
                    sidebar.isPlaying = !sidebar.isPlaying;
                }
            }

            Label {
                text: "Speed"
                font.pointSize: 10
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 8

                Button {
                    Layout.fillWidth: true
                    text: "x2"
                    checkable: true
                    checked: sidebar.speedMultiplier === 2
                    onClicked: {
                        if (sidebar.speedMultiplier === 2) {
                            sidebar.speedMultiplier = 1;
                            sidebar.interval = sidebar.baseInterval;
                        } else {
                            sidebar.speedMultiplier = 2;
                            sidebar.interval = sidebar.baseInterval / 2;
                        }
                    }
                }

                Button {
                    Layout.fillWidth: true
                    text: "x10"
                    checkable: true
                    checked: sidebar.speedMultiplier === 10
                    onClicked: {
                        if (sidebar.speedMultiplier === 10) {
                            sidebar.speedMultiplier = 1;
                            sidebar.interval = sidebar.baseInterval;
                        } else {
                            sidebar.speedMultiplier = 10;
                            sidebar.interval = sidebar.baseInterval / 10;
                        }
                    }
                }

                Button {
                    Layout.fillWidth: true
                    text: "MAX"
                    checkable: true
                    checked: sidebar.speedMultiplier === -1
                    onClicked: {
                        if (sidebar.speedMultiplier === -1) {
                            sidebar.speedMultiplier = 1;
                            sidebar.interval = sidebar.baseInterval;
                        } else {
                            sidebar.speedMultiplier = -1;
                            sidebar.interval = 1;
                        }
                    }
                }

            }

        }

    }

    GroupBox {
        Layout.fillWidth: true
        title: "Setpoint (SP)"

        ColumnLayout {
            width: parent.width
            spacing: 8

            Label {
                text: "Value: " + slider_sp.value.toFixed(1)
                font.pointSize: 10
                font.bold: true
            }

            Slider {
                id: slider_sp

                Layout.fillWidth: true
                from: 10.3644
                to: 25.74
                stepSize: 0.1
                value: sidebar.sp_value
                onValueChanged: {
                    sidebar.sp_value = value;
                }
            }

            RowLayout {
                Layout.fillWidth: true

                Label {
                    text: slider_sp.from.toFixed(1)
                    font.pointSize: 9
                }

                Item {
                    Layout.fillWidth: true
                }

                Label {
                    text: slider_sp.to.toFixed(1)
                    font.pointSize: 9
                }

            }

        }

    }

    GroupBox {
        Layout.fillWidth: true
        title: "Sensors"

        GridLayout {
            width: parent.width
            columns: 2
            columnSpacing: 16
            rowSpacing: 12

            Label {
                text: "h₁"
                font.pointSize: 11
            }

            Switch {
                id: switch_h1

                objectName: "switch_h1"
                checked: true
                Layout.alignment: Qt.AlignRight
            }

            Label {
                text: "h₂"
                font.pointSize: 11
            }

            Switch {
                id: switch_h2

                objectName: "switch_h2"
                checked: true
                Layout.alignment: Qt.AlignRight
            }

        }

    }

    GroupBox {
        Layout.fillWidth: true
        title: "Advanced Parameters"

        ColumnLayout {
            width: parent.width
            spacing: 16

            ColumnLayout {
                Layout.fillWidth: true
                spacing: 4

                Label {
                    text: "Noise intensity: " + slider_noise.value.toFixed(1)
                }

                Slider {
                    id: slider_noise

                    Layout.fillWidth: true
                    from: 0
                    to: 2
                    stepSize: 0.1
                    value: sidebar.noise_intensity
                    onValueChanged: {
                        sidebar.noise_intensity = value;
                    }
                }

            }

            ColumnLayout {
                Layout.fillWidth: true
                spacing: 4

                Label {
                    text: "α₁: " + slider_alfa1.value.toFixed(2)
                }

                Slider {
                    id: slider_alfa1

                    Layout.fillWidth: true
                    from: 0
                    to: 1
                    stepSize: 0.01
                    value: sidebar.alfa1
                    onValueChanged: {
                        sidebar.alfa1 = value;
                    }
                }

            }

            ColumnLayout {
                Layout.fillWidth: true
                spacing: 4

                Label {
                    text: "α₂: " + slider_alfa2.value.toFixed(2)
                }

                Slider {
                    id: slider_alfa2

                    Layout.fillWidth: true
                    from: 0
                    to: 1
                    stepSize: 0.01
                    value: sidebar.alfa2
                    onValueChanged: {
                        sidebar.alfa2 = value;
                    }
                }

            }

        }

    }

    Item {
        Layout.fillHeight: true
    }

    Timer {
        interval: sidebar.interval
        running: sidebar.isPlaying
        repeat: true
        onTriggered: {
            runner.run(sp_value, noise_intensity, [switch_h1.checked, switch_h2.checked], [sidebar.alfa1, sidebar.alfa2]);
        }
    }

}
