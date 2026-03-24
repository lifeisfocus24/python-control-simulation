import math
import random


def step_disturbance(t: float, start: float = 2.0, magnitude: float = 0.5) -> float:
    return magnitude if t >= start else 0.0


def sinusoidal_disturbance(t: float, amplitude: float = 0.1, frequency: float = 1.0) -> float:
    return amplitude * math.sin(2.0 * math.pi * frequency * t)


def noise_disturbance(amplitude: float = 0.02) -> float:
    return random.uniform(-amplitude, amplitude)


def total_disturbance(t: float) -> float:
    d_step = step_disturbance(t, start=2.0, magnitude=0.5)
    d_sin = sinusoidal_disturbance(t, amplitude=0.1, frequency=1.0)
    d_noise = noise_disturbance(amplitude=0.02)
    return d_step + d_sin + d_noise