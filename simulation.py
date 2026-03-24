from system import SecondOrderSystem
from disturbances import total_disturbance


def run_simulation(with_disturbance: bool):
    """
    Run an open-loop second-order system simulation.

    Returns:
        time_data: time values
        x_data: output history
        x_dot_data: velocity history
        u_data: total input history
        disturbance_data: applied disturbance history
    """
    wn = 2.0
    zeta = 0.3
    dt = 0.01
    t_final = 10.0

    system = SecondOrderSystem(wn=wn, zeta=zeta, dt=dt)

    time_data = []
    x_data = []
    x_dot_data = []
    u_data = []
    disturbance_data = []

    t = 0.0
    while t <= t_final:
        u = 1.0  # constant input

        d = total_disturbance(t) if with_disturbance else 0.0
        u_total = u + d

        time_data.append(t)
        x_data.append(system.x)
        x_dot_data.append(system.x_dot)
        u_data.append(u_total)
        disturbance_data.append(d)

        system.update(u_total)

        t += dt

    return time_data, x_data, x_dot_data, u_data, disturbance_data