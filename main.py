import time
import random
import numpy as np
from dataclasses import dataclass, field

# --------------------------
# CONFIG
# --------------------------
AMBIENT_TEMP = 32
DT = 1

# --------------------------
# MACHINE CLASS
# --------------------------

@dataclass
class Machine:
    machine_id: str
    operating_mode: str = "IDLE"
    engine_load: float = 10
    engine_rpm: float = 800
    coolant_temp: float = 75
    oil_pressure: float = 40
    hydraulic_pressure: float = 2200
    fuel_level: float = 100
    degradation: float = 0
    mode_timer: int = 0

    def update_mode(self):
        if self.mode_timer <= 0:
            self.operating_mode = random.choice(
                ["IDLE","TRAVEL","DIGGING","LIFT"]
            )
            self.mode_timer = random.randint(30,120)
        else:
            self.mode_timer -= 1

    def update_physics(self):
        mode_load = {
            "IDLE":0.1,
            "TRAVEL":0.5,
            "DIGGING":0.9,
            "LIFT":0.75
        }[self.operating_mode]

        self.engine_load = mode_load*100 + np.random.normal(0,3)
        self.engine_rpm = 600 + 18*self.engine_load + np.random.normal(0,20)
        self.hydraulic_pressure = 2000 + 30*self.engine_load

        # Thermal lag
        self.coolant_temp += DT*(0.02*self.engine_load - 0.01*(self.coolant_temp - AMBIENT_TEMP))

        # Oil pressure degradation
        self.oil_pressure = 20 + 0.015*self.engine_rpm - 10*self.degradation

        # Stress index
        stress = (
            0.4*(self.engine_load/100) +
            0.3*(self.hydraulic_pressure/5000) +
            0.3*(self.coolant_temp/110)
        )

        self.degradation += stress*1e-6

        self.fuel_level -= 0.0003*self.engine_load

        return stress

# --------------------------
# WORKER CLASS
# --------------------------

@dataclass
class Worker:
    worker_id: str
    machine: Machine
    proximity: float
    HR_rest: float
    HRV_base: float
    fatigue: float = 0

    def update(self, machine_stress):
        stress = machine_stress * self.proximity

        HR = (
            self.HR_rest +
            25*stress +
            15*self.fatigue +
            np.random.normal(0,2)
        )

        HRV = (
            self.HRV_base *
            (1 - 0.6*stress) *
            (1 - 0.5*self.fatigue)
        )

        self.fatigue += 0.0005*HR - 0.0003*(1-stress)
        self.fatigue = max(0, min(self.fatigue,1))

        motion = 0.2 + 0.6*stress + np.random.normal(0,0.05)
        pitch = random.uniform(-5,5) + 10*stress
        roll = random.uniform(-3,3) + 5*stress

        return HR, HRV, motion, pitch, roll

# --------------------------
# INITIALIZATION
# --------------------------

machines = [Machine(f"CONST-{i:03}") for i in range(1,7)]

workers = []
for i in range(10):
    machine = random.choice(machines)
    proximity = random.choice([0.8,0.5,0.2])
    workers.append(
        Worker(
            worker_id=f"W{i+1}",
            machine=machine,
            proximity=proximity,
            HR_rest=random.randint(60,80),
            HRV_base=random.randint(50,80)
        )
    )

# --------------------------
# LIVE LOOP
# --------------------------

while True:
    print("="*80)

    machine_stress_map = {}

    for m in machines:
        m.update_mode()
        stress = m.update_physics()
        machine_stress_map[m.machine_id] = stress

        print(f"[MACHINE] {m.machine_id} | Mode:{m.operating_mode} "
              f"| Load:{m.engine_load:.1f}% "
              f"| Temp:{m.coolant_temp:.1f}C "
              f"| Oil:{m.oil_pressure:.1f} PSI "
              f"| Deg:{m.degradation:.6f}")

    for w in workers:
        stress = machine_stress_map[w.machine.machine_id]
        HR, HRV, motion, pitch, roll = w.update(stress)

        print(f"[WORKER] {w.worker_id} | Machine:{w.machine.machine_id} "
              f"| HR:{HR:.1f} "
              f"| HRV:{HRV:.1f} "
              f"| Fatigue:{w.fatigue:.3f}")

    time.sleep(1)