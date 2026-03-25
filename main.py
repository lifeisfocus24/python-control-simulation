import matplotlib.pyplot as plt
from simulation import run_simulation
from ml_model import build_ml_dataset, split_data, train_next_step_model, evaluate_model
from pid import PIDController
from simulation import run_closed_loop_simulation


def main():
    # -----------------------------
    # Phase 1: Open-loop simulation
    # -----------------------------
    # Run both simulations
    time_nominal, x_nominal, xdot_nominal, u_nominal, d_nominal = run_simulation(with_disturbance=False)
    time_dist, x_dist, xdot_dist, u_dist, d_dist = run_simulation(with_disturbance=True)

    # Plot 1: undisturbed response
    plt.figure()
    plt.plot(time_nominal, x_nominal)
    plt.xlabel("Time (s)")
    plt.ylabel("Output x")
    plt.title("Second-Order System Response Without Disturbance")
    plt.grid(True)
    plt.savefig("plot_nominal_response.png", dpi=300, bbox_inches="tight")

    # Plot 2: disturbed response
    plt.figure()
    plt.plot(time_dist, x_dist)
    plt.xlabel("Time (s)")
    plt.ylabel("Output x")
    plt.title("Second-Order System Response With Disturbance")
    plt.grid(True)
    plt.savefig("plot_disturbed_response.png", dpi=300, bbox_inches="tight")

    # Plot 3: disturbance signal
    plt.figure()
    plt.plot(time_dist, d_dist, label="Total Disturbance")
    plt.axvline(x=2.0, linestyle="--", label="Step Starts")
    plt.xlabel("Time (s)")
    plt.ylabel("Disturbance")
    plt.title("Applied Disturbance Over Time")
    plt.legend()
    plt.grid(True)
    plt.savefig("plot_disturbance_signal.png", dpi=300, bbox_inches="tight")

    # Plot 4: comparison
    plt.figure()
    plt.plot(time_nominal, x_nominal, label="No Disturbance")
    plt.plot(time_dist, x_dist, label="With Disturbance")
    plt.xlabel("Time (s)")
    plt.ylabel("Output x")
    plt.title("Comparison of System Responses")
    plt.legend()
    plt.grid(True)
    plt.savefig("plot_response_comparison.png", dpi=300, bbox_inches="tight")

    # ML extension
    features, targets = build_ml_dataset(x_dist, xdot_dist, u_dist)
    X_train, y_train, X_test, y_test = split_data(features, targets)

    model = train_next_step_model(X_train, y_train)
    predictions, mse, r2 = evaluate_model(model, X_test, y_test)

    print(f"ML Model Mean Squared Error: {mse:.6f}")
    print(f"ML Model R^2 Score: {r2:.6f}")

    # Plot 5: actual vs predicted
    plt.figure()
    plt.plot(y_test, label="Actual x(k+1)")
    plt.plot(predictions, label="Predicted x(k+1)")
    plt.xlabel("Sample")
    plt.ylabel("Next Output")
    plt.title("ML Prediction vs Actual Next-Step Output")
    plt.legend()
    plt.grid(True)
    plt.savefig("plot_ml_prediction.png", dpi=300, bbox_inches="tight")


    # -----------------------------
    # Phase 2: Closed-loop PID control
    # -----------------------------
    controller = PIDController(
        kp=7.0,
        ki=6.0,
        kd=4.0,
        dt=0.01,
        u_min=-10.0,
        u_max=10.0,
    )

    setpoint = 1.0

    time_cl, x_cl, xdot_cl, u_cl, d_cl, setpoint_cl = run_closed_loop_simulation(
        controller=controller,
        setpoint=setpoint,
        with_disturbance=True,
    )

    # Plot 6: closed-loop output vs setpoint
    plt.figure()
    plt.plot(time_cl, x_cl, label="System Output")
    plt.plot(time_cl, setpoint_cl, linestyle="--", label="Setpoint")
    plt.xlabel("Time (s)")
    plt.ylabel("Output x")
    plt.title("Closed-Loop PID Response with Disturbance")
    plt.legend()
    plt.grid(True)
    plt.savefig("plot_pid_closed_loop_response.png", dpi=300, bbox_inches="tight")

    # Plot 7: control effort
    plt.figure()
    plt.plot(time_cl, u_cl)
    plt.xlabel("Time (s)")
    plt.ylabel("Control Input u")
    plt.title("PID Control Effort Over Time")
    plt.grid(True)
    plt.savefig("plot_pid_control_effort.png", dpi=300, bbox_inches="tight")

    # Plot 8: closed-loop disturbance
    plt.figure()
    plt.plot(time_cl, d_cl, label="Disturbance")
    plt.axvline(x=2.0, linestyle="--", label="Step Starts")
    plt.xlabel("Time (s)")
    plt.ylabel("Disturbance")
    plt.title("Disturbance During Closed-Loop PID Control")
    plt.legend()
    plt.grid(True)
    plt.savefig("plot_pid_disturbance.png", dpi=300, bbox_inches="tight")

    # Plot 9: open-loop disturbed vs closed-loop PID
    plt.figure()
    plt.plot(time_dist, x_dist, label="Open-Loop with Disturbance")
    plt.plot(time_cl, x_cl, label="Closed-Loop PID")
    plt.plot(time_cl, setpoint_cl, linestyle="--", label="Setpoint")
    plt.xlabel("Time (s)")
    plt.ylabel("Output x")
    plt.title("Open-Loop vs Closed-Loop Response")
    plt.legend()
    plt.grid(True)
    plt.savefig("plot_open_vs_closed_loop.png", dpi=300, bbox_inches="tight")

    plt.show()


if __name__ == "__main__":
    main()