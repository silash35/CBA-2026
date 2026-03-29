# type: ignore
import time

import numpy as np
from Charts.Flow import flowChartManager
from Charts.Level import levelChartManager
from common.lib.api import NMPC_pirnn
from common.lib.database import push
from common.lib.simulator import simulator
from common.types.data import Data
from PySide6.QtCore import QObject, QThread, Slot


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

        # Get h1(k+1), h2(k+1) and q(k+1) from API
        start_time = time.perf_counter()
        response = NMPC_pirnn(
            {
                "h1": parent.h_sensor[0] if h1_switch else None,
                "h2": parent.h_sensor[1] if h2_switch else None,
                "sp": parent.sp,
            }
        )
        end_time = time.perf_counter()
        elapsed = end_time - start_time

        h1_API = response["h1"]
        h2_API = response["h2"]
        q = response["q"]

        # Get h1(k+1) and h2(k+1) from simulator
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
            "request_duration": elapsed,
            "optimization_status": response.get("status", 0),
            "objective_func_calls": response.get("objective_func_calls", 1),
        }
        push(data)

        t_hours = parent.t / (60 * 60)  # Convert t from seconds to hours for charting
        levelChartManager.pushApi(t_hours, h1_API, h2_API)
        levelChartManager.pushSensor(t_hours, h_sensor[0], h_sensor[1])
        levelChartManager.pushSp(t_hours, parent.sp)
        flowChartManager.pushPoint(t_hours, q)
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
