import matplotlib.pyplot as plt
from simulation import run_simulation
from ml_model import build_ml_dataset, split_data, train_next_step_model, evaluate_model


def main():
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

    plt.show()


if __name__ == "__main__":
    main()