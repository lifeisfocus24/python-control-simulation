# Dynamic System Simulation with Disturbance Analysis and ML Prediction in Python

## Overview

This project simulates a second-order dynamic system in Python with disturbance analysis and a data-driven prediction model, bridging classical control theory and machine learning. The objective was to strengthen core controls and robotics programming fundamentals by analyzing system behavior under both nominal conditions and external disturbances.

The simulation is extended with a simple machine learning model that predicts the next system output from the current state and input. This creates a bridge between classical control systems and data-driven modeling, which is increasingly important in modern robotics and autonomous systems.

---

## Key Features

* Second-order system simulation using numerical integration
* Modular Python code structure (system, simulation, disturbances, ML)
* Realistic disturbance modeling:

  * Step disturbance
  * Sinusoidal disturbance
  * Random noise
* Visualization of system response under disturbed and undisturbed conditions
* Comparison of system behavior with and without disturbances
* Data-driven prediction of system dynamics using regression

---

## System Model

The system is modeled as a standard second-order differential equation:

x'' + 2ζωₙ x' + ωₙ² x = u

where:

* x is the system output
* x' is the velocity
* x'' is the acceleration
* ωₙ is the natural frequency
* ζ is the damping ratio
* u is the input

For disturbance analysis, the input is modified as:

u_total = u + d

where d includes:

* step disturbance (external load)
* sinusoidal disturbance (vibration)
* random noise (uncertainty)

---

## Project Structure

```text
python_control/
│
├── main.py            # Runs simulation, ML workflow, and plotting
├── system.py          # Second-order system model
├── simulation.py      # Open-loop simulation with disturbances
├── disturbances.py    # Disturbance generation functions
├── ml_model.py        # Dataset creation, training, and evaluation
├── pid.py             # (Future work) Closed-loop controller
└── README.md
```

---

## Results

### System Response (No Disturbance)

![Nominal Response](plot_nominal_response.png)

### System Response (With Disturbance)

![Disturbed Response](plot_disturbed_response.png)

### Disturbance Signal

![Disturbance](plot_disturbance_signal.png)

### Comparison of Responses

![Comparison](plot_response_comparison.png)

The results show that even simple dynamic systems can exhibit significant deviations under external disturbances. This highlights the importance of robustness in control system design, especially in real-world robotics applications where noise and unexpected inputs are unavoidable.

---

## Machine Learning Extension

A regression model is trained to predict the next system output using simulation data.

Mapping:

[x_k, x_dot_k, u_k] → x_(k+1)

Where:

* x_k = current output
* x_dot_k = current velocity
* u_k = input
* x_(k+1) = next output

### Model Performance

- Mean Squared Error (MSE): 0.000000
- R² Score: 1.000000 

### Prediction Performance

![ML Prediction](plot_ml_prediction.png)

The model achieves high accuracy, demonstrating that system dynamics can be approximated using data-driven methods. This is a foundational concept for:

* system identification
* learned dynamics models
* intelligent control systems

---

## Key Takeaways

* Dynamic systems are sensitive to disturbances, even in simple models
* Clean simulation architecture improves scalability and readability
* Data generated from simulations can be used for machine learning
* Combining controls and ML is valuable for robotics and autonomy applications

---

## Future Work

Planned extensions include:

* PID control and disturbance rejection
* Closed-loop system simulation
* State-space modeling
* Observer design (Luenberger observer)
* Kalman filtering for state estimation
* Integration with robotics frameworks (e.g., ROS2)
* Learning-based control methods

---

## Technologies Used

* Python
* NumPy (optional for future extensions)
* Matplotlib (visualization)
* scikit-learn (machine learning)

---

## How to Run

1. Install dependencies:

```bash
pip install matplotlib scikit-learn
```

2. Run the simulation:

```bash
python main.py
```

3. Output:

* Plots displayed in window
* Images saved as PNG files in project directory
* ML performance printed in terminal

---

## Author

Ricky Parmar
Mechanical Engineering, UBC
Interested in Robotics, Controls, and Intelligent Systems
