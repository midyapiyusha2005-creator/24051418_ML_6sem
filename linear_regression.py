"""
Linear regression using the full normal equations.

Dataset:
x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 5]

The fitted model is y = a + bx.
"""
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 5]

n = len(x)
sum_x = sum(x)
sum_y = sum(y)
sum_x2 = sum(value ** 2 for value in x)
sum_xy = sum(x[i] * y[i] for i in range(n))

# Full normal equations:
# sum_y  = n*a + b*sum_x
# sum_xy = a*sum_x + b*sum_x2
denominator = n * sum_x2 - sum_x ** 2
b = (n * sum_xy - sum_x * sum_y) / denominator
a = (sum_y - b * sum_x) / n

print("Full normal equation values")
print(f"n = {n}")
print(f"Sum x = {sum_x}")
print(f"Sum y = {sum_y}")
print(f"Sum x^2 = {sum_x2}")
print(f"Sum xy = {sum_xy}")
print(f"Intercept (a) = {a:.2f}")
print(f"Slope (b) = {b:.2f}")
print(f"Regression equation: y = {a:.2f} + {b:.2f}x")

predicted_y = [a + b * value for value in x]
print("\nPredicted values:")
for x_value, actual, predicted in zip(x, y, predicted_y):
    print(f"x={x_value}, actual y={actual}, predicted y={predicted:.2f}")

# Graph 1: original observations only
plt.figure(figsize=(7, 5))
plt.scatter(x, y, label="Observed data")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Original Dataset")
plt.xticks(x)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("dataset_graph.png", dpi=200)
plt.show()

# Graph 2: observations and fitted regression line
line_x = [i / 10 for i in range(10, 51)]
line_y = [a + b * value for value in line_x]

plt.figure(figsize=(7, 5))
plt.scatter(x, y, label="Observed data")
plt.plot(line_x, line_y, label=f"Regression line: y = {a:.1f} + {b:.1f}x")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Linear Regression Fit")
plt.xticks(x)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("regression_line.png", dpi=200)
plt.show()
