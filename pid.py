"""
PID controller module (planned for Phase 2).

This will be used for closed-loop control and disturbance rejection.
"""
class PIDController:
    def __init__(
        self,
        kp: float,
        ki: float,
        kd: float,
        dt: float,
        u_min: float | None = None,
        u_max: float | None = None,
    ) -> None:
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.dt = dt

        self.u_min = u_min
        self.u_max = u_max

        self.integral = 0.0
        self.prev_error = None

    def compute(self, setpoint: float, measurement: float) -> float:
        """
        Compute PID control input with saturation and simple anti-windup.
        """
        error = setpoint - measurement
        
        if self.prev_error is None:
            derivative = 0.0
        else:
            derivative = (error - self.prev_error) / self.dt

        # Candidate integral update
        proposed_integral = self.integral + error * self.dt

        # Unsaturated control input using proposed integral
        u_unsat = (
            self.kp * error
            + self.ki * proposed_integral
            + self.kd * derivative
        )

        # Apply saturation if limits are defined
        u_sat = u_unsat
        if self.u_min is not None:
            u_sat = max(self.u_min, u_sat)
        if self.u_max is not None:
            u_sat = min(self.u_max, u_sat)

        # Anti-windup:
        # only accept the new integral if control was not saturated
        # or if saturation is absent
        if u_sat == u_unsat:
            self.integral = proposed_integral

        self.prev_error = error
        return u_sat