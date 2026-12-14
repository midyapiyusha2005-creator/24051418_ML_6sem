import numpy as np
import matplotlib.pyplot as plt

# Dataset
x = np.array([1, 2, 3], dtype=float)
y = np.array([3, 5, 7], dtype=float)
m = len(x)

# Start with zero weights
w0 = 0.0
w1 = 0.0
learning_rate = 0.1
epochs = 1000

cost_history = []
w0_history = []
w1_history = []

for epoch in range(epochs):
    y_pred = w0 + w1 * x
    error = y_pred - y

    # Cost function: J = sum(error^2) / (2m)
    cost = np.sum(error ** 2) / (2 * m)
    cost_history.append(cost)
    w0_history.append(w0)
    w1_history.append(w1)

    # Partial derivatives
    dw0 = np.sum(error) / m
    dw1 = np.sum(error * x) / m

    # Update weights
    w0 = w0 - learning_rate * dw0
    w1 = w1 - learning_rate * dw1

final_error = w0 + w1 * x - y
final_cost = np.sum(final_error ** 2) / (2 * m)

print("Final w0:", round(w0, 6))
print("Final w1:", round(w1, 6))
print("Final cost:", final_cost)
print(f"Regression equation: y = {w0:.4f} + {w1:.4f}x")

# Calculate cost for different combinations of w0 and w1
w0_values = np.linspace(-1, 3, 150)
w1_values = np.linspace(0, 4, 150)
W0, W1 = np.meshgrid(w0_values, w1_values)

J = np.zeros_like(W0)
for xi, yi in zip(x, y):
    J += (W0 + W1 * xi - yi) ** 2
J = J / (2 * m)

# Plot error contours and the gradient descent path
plt.figure(figsize=(9, 6))
contours = plt.contourf(W0, W1, J, levels=35, cmap="viridis")
plt.colorbar(contours, label="Cost J(w0, w1)")
plt.plot(w0_history, w1_history, "r-", linewidth=2,
         label="Gradient descent path")
plt.scatter(0, 0, color="white", edgecolor="black",
            s=80, label="Starting point")
plt.scatter(w0, w1, color="red", edgecolor="black",
            s=80, label="Final point")
plt.xlabel("w0 (intercept)")
plt.ylabel("w1 (slope)")
plt.title("Error with Respect to w0 and w1")
plt.legend()
plt.tight_layout()
plt.savefig("gradient_descent_error_contour.png", dpi=200)
plt.show()

# Plot how the cost decreases during iterations
plt.figure(figsize=(8, 5))
plt.plot(cost_history)
plt.xlabel("Iteration")
plt.ylabel("Cost")
plt.title("Cost Reduction During Gradient Descent")
plt.grid(True)
plt.tight_layout()
plt.savefig("gradient_descent_cost.png", dpi=200)
plt.show()
