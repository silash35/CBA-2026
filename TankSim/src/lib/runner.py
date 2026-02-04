import numpy as np
import requests
from PySide6.QtCore import QObject, QThread, Slot

from Charts.Flow import flowChartManager
from Charts.Level import levelChartManager
from lib.database import push
from lib.simulator import simulator
from lib.types import ApiRequest, ApiResponse, Data

url = "http://127.0.0.1:8000/PID"


def add_noise(h_values: list, noise_intensity: float):
    h_values = np.array(h_values)
    noise = np.random.normal(loc=0.0, scale=noise_intensity, size=(2))
    return (h_values + noise).tolist()


class Worker(QThread):
    def __init__(self, parent: QObject):
        self.parent = parent
        super().__init__(parent)

    def run(self):
        parent = self.parent

        h1_switch, h2_switch = parent.switches

        # Update alfas
        simulator.update_alfas(parent.alfas[0], parent.alfas[1])

        # Get h1(t), h2(t) and q(t) from Arduino
        request: ApiRequest = {
            "h1": parent.h_sensor[0] if h1_switch else None,
            "h2": parent.h_sensor[1] if h2_switch else None,
            "sp": parent.sp,
        }
        response: ApiResponse = requests.post(url, json=request).json()
        print("API response:", response)

        h1_API = response["h1"]
        h2_API = response["h2"]
        q = response["q"]

        # Get h1(t) and h2(t) from simulator
        h_sim = simulator.get_next_point(q, parent.h_sim[0], parent.h_sim[1])
        h_sensor = add_noise(h_sim, parent.noise_intensity)

        # Push complete state at t time
        data: Data = {
            "t": parent.t,
            #
            "sp": parent.sp,
            "h1_switch": h1_switch,
            "h2_switch": h2_switch,
            #
            "h1_sensor": h_sensor[0],
            "h2_sensor": h_sensor[1],
            #
            "q": q,
            "h1_API": h1_API,
            "h2_API": h2_API,
        }
        push(data)
        levelChartManager.pushApi(parent.t, h1_API, h2_API)
        levelChartManager.pushSensor(parent.t, h_sensor[0], h_sensor[1])
        levelChartManager.pushSp(parent.t, parent.sp)
        flowChartManager.pushPoint(parent.t, q)
        parent.h_sim = h_sim
        parent.h_sensor = h_sensor
        parent.t += simulator.dt


class Runner(QObject):
    def __init__(self):
        super().__init__()
        self.worker = None

        self.t = 0
        self.h_sim = [2.9745, 10.3644]
        self.h_sensor = self.h_sim

    @Slot(float, float, list, list)
    def run(
        self,
        sp: float,
        noise_intensity: float,
        switches: list[bool],
        alfas: list[float],
    ):
        self.sp = sp
        self.noise_intensity = noise_intensity
        self.switches = switches
        self.alfas = alfas

        if self.worker and self.worker.isRunning():
            return
        if self.worker and not self.worker.isRunning():
            self.worker.deleteLater()
            self.worker = None

        self.worker = Worker(parent=self)
        self.worker.start()


runner = Runner()
