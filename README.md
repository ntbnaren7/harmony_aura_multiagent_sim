# 🏗️ Harmony Aura Simulation Engine

Welcome to the **Harmony Aura Simulation Engine**, a sophisticated Python-based framework designed to model the intricate relationship between heavy machinery operations and worker physiology in high-stress environments.

This engine simulates a dynamic construction or industrial site where multiple machines operate in various modes, exerting physical stress that directly impacts the health and performance metrics of nearby workers.

---

## 📑 Table of Contents
1. [Introduction](#-introduction)
2. [Core Components](#-core-components)
    - [Machine Simulation](#machine-simulation)
    - [Worker Simulation](#worker-simulation)
3. [Mathematical Foundation](#-mathematical-foundation)
    - [Machine Physics](#machine-physics)
    - [Worker Physiology](#worker-physiology)
4. [Simulation Workflow](#-simulation-workflow)
5. [Getting Started](#-getting-started)
6. [Project Structure](#-project-structure)

---

## 🌟 Introduction

The Harmony Aura Simulation Engine uses a stochastic, event-driven approach to model real-world industrial scenarios. It tracks machine parameters like engine load, RPM, and thermal states, while simultaneously monitoring worker vital signs such as Heart Rate (HR) and Heart Rate Variability (HRV).

The "Aura" in the name refers to the **Proximity Stress Field**—the concept that a machine's operational intensity creates a zone of influence that affects human operators and bystanders based on their distance and the machine's state.

---

## 🛠️ Core Components

### Machine Simulation
Each machine is an instance of the `Machine` class, capable of transitioning between different operational modes:
- **IDLE**: Minimal load, cooling state.
- **TRAVEL**: Moderate load, movement simulation.
- **DIGGING**: Maximum load, high stress.
- **LIFT**: High load, precision movement.

### Worker Simulation
Workers are modeled with individual baseline physiological markers:
- **Heart Rate (HR)**: Real-time cardiovascular response.
- **Heart Rate Variability (HRV)**: An indicator of autonomic nervous system stress.
- **Fatigue**: A cumulative metric representing physical exhaustion.
- **Spatial Awareness**: Proximity to active machinery determines the stress multiplier.

---

## 🧮 Mathematical Foundation

The heart of the engine lies in its mathematical model. Below are the equations governing the simulation.

### Machine Physics

#### 1. Engine Load ($L$)
The engine load is determined by the operating mode plus a normal distribution of noise to simulate real-world variability.
$$L = (\text{mode\_load} \times 100) + \mathcal{N}(0, 3)$$

#### 2. Engine RPM ($R$)
RPM scales linearly with load.
$$R = 600 + 18L + \mathcal{N}(0, 20)$$

#### 3. Hydraulic Pressure ($P_h$)
$$P_h = 2000 + 30L$$

#### 4. Thermal Dynamics (Coolant Temp $T_c$)
Uses a simplified Newton's Law of Cooling with heat generation proportional to load.
$$\Delta T_c = \Delta t \times [0.02L - 0.01(T_c - T_{\text{ambient}})]$$

#### 5. Oil Pressure ($P_o$)
Pressure decreases as the machine degrades over time.
$$P_o = 20 + 0.015R - 10D$$
*Where $D$ is the current degradation factor.*

#### 6. Machine Stress Index ($S_m$)
A weighted normalized index of machine operational intensity.
$$S_m = 0.4\left(\frac{L}{100}\right) + 0.3\left(\frac{P_h}{5000}\right) + 0.3\left(\frac{T_c}{110}\right)$$

#### 7. Cumulative Degradation ($D$)
$$D_{t+1} = D_t + S_m \times 10^{-6}$$

---

### Worker Physiology

#### 1. Effective Stress ($S_w$)
The stress experienced by a worker depends on their proximity ($P$) to the machine.
$$S_w = S_m \times P$$

#### 2. Heart Rate ($HR$)
Heart rate rises due to machine stress and cumulative fatigue.
$$HR = HR_{\text{rest}} + 25S_w + 15F + \mathcal{N}(0, 2)$$
*Where $F$ is fatigue.*

#### 3. Heart Rate Variability ($HRV$)
HRV decreases as stress and fatigue increase, modeled as a percentage reduction from base.
$$HRV = HRV_{\text{base}} \times (1 - 0.6S_w) \times (1 - 0.5F)$$

#### 4. Fatigue Accumulation ($F$)
Fatigue builds up based on high HR and recovers slightly during low-stress periods.
$$F_{t+1} = F_t + (0.0005 \times HR) - [0.0003 \times (1 - S_w)]$$
*Note: $F$ is clamped between $[0, 1]$.*

#### 5. Motion & Posture
Randomized motion and postural angles (Pitch/Roll) are influenced by site stress.
$$\text{Motion} = 0.2 + 0.6S_w + \mathcal{N}(0, 0.05)$$
$$\text{Pitch} = \text{Unif}(-5, 5) + 10S_w$$
$$\text{Roll} = \text{Unif}(-3, 3) + 5S_w$$

---

## 🔄 Simulation Workflow

1. **Initialization**: 6 machines and 10 workers are spawned with randomized baseline characteristics.
2. **Mode Update**: Machines randomly switch modes (IDLE, TRAVEL, etc.) every 30-120 seconds.
3. **Physics Step**: Every second ($DT=1$), the engine calculates thermal changes, pressure fluctuations, and degradation.
4. **Physiology Step**: Workers update their vital signs based on the stress field of their assigned machine.
5. **Logging**: Real-time console output displays the harmony (or lack thereof) between man and machine.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- NumPy

### Installation
```bash
git clone https://github.com/your-username/harmony-aura-simulation-engine.git
cd harmony-aura-simulation-engine
pip install numpy
```

### Running the simulation
```bash
python main.py
```

---

## 📁 Project Structure
```text
.
├── main.py          # Core simulation logic and classes
├── README.md        # Documentation (You are here)
└── requirements.txt # Project dependencies
```

---

## ⚙️ Configuration
You can modify baseline constants in `main.py`:
- `AMBIENT_TEMP`: Standardizes cooling rates.
- `DT`: The time delta for each simulation step.
- `proximity`: Worker proximity factors ($0.8$ for close, $0.2$ for distant).

---

> [!NOTE]
> This simulation is for educational and research purposes in the field of industrial ergonomics and preventive maintenance.
