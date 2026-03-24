#second order system

class SecondOrderSystem:
    def __init__(self, wn: float, zeta: float, dt: float) -> None:
        self.wn = wn
        self.zeta = zeta
        self.dt = dt

        self.x = 0.0
        self.x_dot = 0.0

    def update(self, u: float) -> float:
        """
        Update the second-order system by one time step using Euler integration.
        Returns the new output x.
        """
        x_ddot = u - 2 * self.zeta * self.wn * self.x_dot - (self.wn ** 2) * self.x

        self.x_dot = self.x_dot + x_ddot * self.dt
        self.x = self.x + self.x_dot * self.dt

        return self.x