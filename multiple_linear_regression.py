"""Multiple linear regression using the 20-row classroom dataset.

Install NumPy: python -m pip install numpy
Run: python multiple_linear_regression.py
"""
import numpy as np

# Columns: Y, X1, X2, X3
data = np.array([
    [35, 8.4, 8.0, 1.0],
    [10, 2.0, 6.5, 8.5],
    [9, 3.5, 6.2, 6.5],
    [30, 10.4, 5.0, 1.5],
    [20, 6.5, 6.5, 7.5],
    [23, 6.2, 7.3, 4.5],
    [28, 12.4, 6.4, 4.0],
    [8, 7.0, 6.0, 10.0],
    [29, 5.8, 6.1, 3.0],
    [4, 3.0, 5.4, 11.0],
    [18, 6.0, 7.3, 4.5],
    [14, 5.5, 6.6, 5.5],
    [32, 9.0, 6.5, 2.5],
    [6, 1.1, 5.8, 7.0],
    [8, 2.1, 7.1, 9.0],
    [37, 10.0, 8.5, 2.0],
    [25, 7.0, 5.5, 3.0],
    [15, 5.0, 5.0, 4.5],
    [30, 9.3, 7.9, 3.0],
    [10, 4.4, 4.5, 7.9],
], dtype=float)

y = data[:, 0]
predictors = data[:, 1:]
X = np.column_stack((np.ones(len(y)), predictors))

# Solve the least-squares normal equations.
beta = np.linalg.solve(X.T @ X, X.T @ y)
predicted = X @ beta

rss = np.sum((y - predicted) ** 2)
tss = np.sum((y - np.mean(y)) ** 2)
r_squared = 1 - rss / tss

b0, b1, b2, b3 = beta
print("MULTIPLE LINEAR REGRESSION")
print(f"b0 (intercept) = {b0:.8f}")
print(f"b1 (X1) = {b1:.8f}")
print(f"b2 (X2) = {b2:.8f}")
print(f"b3 (X3) = {b3:.8f}")
print(f"Equation: Y = {b0:.4f} + {b1:.4f}X1 + {b2:.4f}X2 {b3:+.4f}X3")
print(f"R-squared = {r_squared:.4f} ({r_squared * 100:.2f}%)")

print("\nActual vs predicted:")
for row, actual, estimate in zip(range(1, len(y) + 1), y, predicted):
    print(f"{row:2d}: actual={actual:5.1f}, predicted={estimate:8.4f}")
