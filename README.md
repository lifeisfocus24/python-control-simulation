# Dynamic System Simulation with Disturbance Analysis, PID Control, and ML Prediction in Python

## Overview

This project simulates a second-order dynamic system in Python with disturbance analysis, closed-loop PID control, and a data-driven prediction model. The objective was to strengthen core controls and robotics programming fundamentals by analyzing system behavior under both nominal and disturbed conditions, then improving performance through feedback control.

The project bridges **classical control theory** and **machine learning** by combining:

* open-loop system simulation
* disturbance modeling
* closed-loop PID control
* data-driven next-step prediction

This reflects a foundational workflow commonly encountered in robotics, automation, and intelligent dynamic systems.

---

## Key Features

* Second-order system simulation using numerical integration
* Modular Python code structure (system, simulation, disturbances, control, ML)
* Realistic disturbance modeling:

  * Step disturbance
  * Sinusoidal disturbance
  * Random noise
* Open-loop response analysis
* Closed-loop PID reference tracking
* Disturbance rejection analysis
* Data-driven prediction of system dynamics using regression

---

## System Model

The system is modeled as a standard second-order differential equation:

x'' + 2ζωₙ x' + ωₙ² x = u

where:

* **x** is the system output
* **x'** is the velocity
* **x''** is the acceleration
* **ωₙ** is the natural frequency
* **ζ** is the damping ratio
* **u** is the input

For disturbance analysis, the input is modified as:

u_total = u + d

where **d** includes:

* step disturbance (external load)
* sinusoidal disturbance (vibration)
* random noise (uncertainty)

For closed-loop control, the control input is generated using a PID controller:

u = Kp·e + Ki∫e dt + Kd·de/dt

where:

* **e = setpoint - output**

---

## Project Structure

```text
python_control/
│
├── main.py            # Runs open-loop, closed-loop, ML workflow, and plotting
├── system.py          # Second-order system model
├── simulation.py      # Open-loop and closed-loop simulation logic
├── disturbances.py    # Disturbance generation functions
├── ml_model.py        # Dataset creation, training, and evaluation
├── pid.py             # PID controller implementation
├── requirements.txt   # Project dependencies
└── README.md
```

---

# Phase 1: Open-Loop Simulation and Disturbance Analysis

## Open-Loop Results

### System Response (No Disturbance)

![Nominal Response](plot_nominal_response.png)

### System Response (With Disturbance)

![Disturbed Response](plot_disturbed_response.png)

### Disturbance Signal

![Disturbance](plot_disturbance_signal.png)

### Comparison of Open-Loop Responses

![Comparison](plot_response_comparison.png)

These results show that even simple dynamic systems can exhibit significant deviations under external disturbances. This highlights the importance of robustness in control system design, especially in real-world robotics applications where noise and unexpected inputs are unavoidable.

---

# Phase 2: Closed-Loop PID Control

To improve tracking performance and reject disturbances, the system was extended with a **PID controller**.

## Final PID Gains

* **Kp = 7.0**
* **Ki = 6.0**
* **Kd = 4.0**

These gains were tuned to achieve:

* fast rise time
* low steady-state error
* limited overshoot
* improved disturbance rejection

## Closed-Loop Results

### Closed-Loop PID Response with Disturbance

![PID Closed-Loop Response](plot_pid_closed_loop_response.png)

### PID Control Effort Over Time

![PID Control Effort](plot_pid_control_effort.png)

### Disturbance During Closed-Loop PID Control

![PID Disturbance](plot_pid_disturbance.png)

### Open-Loop vs Closed-Loop Comparison

![Open vs Closed Loop](plot_open_vs_closed_loop.png)

The closed-loop controller significantly improves system performance compared to the open-loop case. Despite the presence of persistent disturbances, the PID-controlled system tracks the setpoint closely and reduces steady-state error substantially.

This demonstrates the practical value of feedback control in dynamic systems and provides a strong foundation for more advanced control methods.

---

# Machine Learning Extension

A regression model is trained to predict the next system output using simulation data.

### Mapping

[x_k, x_dot_k, u_k] → x_(k+1)

Where:

* **x_k** = current output
* **x_dot_k** = current velocity
* **u_k** = input
* **x_(k+1)** = next output

## Model Performance

* **Mean Squared Error (MSE):** 0.000000
* **R² Score:** 1.000000

### Prediction Performance

![ML Prediction](plot_ml_prediction.png)

The model achieves very high prediction accuracy, demonstrating that system dynamics can be approximated using data-driven methods. This is a foundational concept for:

* system identification
* learned dynamics models
* intelligent control systems

---

## Key Takeaways

* Dynamic systems are sensitive to disturbances, even in simple models
* Feedback control significantly improves tracking and disturbance rejection
* Clean simulation architecture improves scalability and readability
* Data generated from simulations can be used for machine learning
* Combining controls and ML is valuable for robotics and autonomy applications

---

## Future Work

Planned extensions include:

* state-space modeling
* observer design (Luenberger observer)
* Kalman filtering for state estimation
* integration with robotics frameworks (e.g., ROS2)
* learning-based control methods
* trajectory tracking and multi-input control extensions

---

## Technologies Used

* Python
* Matplotlib
* scikit-learn

---

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the simulation

```bash
python main.py
```

### 3. Output

* Plots displayed in window
* Images saved as PNG files in project directory
* ML performance printed in terminal

---

## Author

**Ricky Parmar**
Mechanical Engineering, UBC
Interested in Robotics, Controls, and Intelligent Systems
