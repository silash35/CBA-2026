import Charts as Charts
import Components
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    id: root

    width: 16 * 96
    height: 9 * 96
    visible: true
    title: "TankSim"

    RowLayout {
        anchors.fill: parent
        anchors.margins: 32
        spacing: 8

        ScrollView {
            Layout.fillHeight: true
            width: 224

            Sidebar {
                Layout.alignment: Qt.AlignTop
                Layout.fillWidth: true
            }

        }

        ColumnLayout {
            spacing: 0

            Charts.Flow {
                Layout.fillWidth: true
                Layout.fillHeight: true
            }

            Charts.Level {
                Layout.fillWidth: true
                Layout.fillHeight: true
            }

        }

    }

}
