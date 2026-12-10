# Linear trend analysis and sales forecast for 2024

years = [2019, 2020, 2021, 2022, 2023]
sales = [10, 12, 15, 14, 19]

# Use 2021 as the origin (x = 0).
x = [-2, -1, 0, 1, 2]

n = len(sales)
sum_y = sum(sales)
sum_x = sum(x)
sum_xy = sum(x[i] * sales[i] for i in range(n))
sum_x2 = sum(value ** 2 for value in x)

# Since sum_x = 0, a = sum_y / n and b = sum_xy / sum_x2.
a = sum_y / n
b = sum_xy / sum_x2

print("Sales Trend Analysis")
print(f"Sum Y = {sum_y}")
print(f"Sum x = {sum_x}")
print(f"Sum xY = {sum_xy}")
print(f"Sum x^2 = {sum_x2}")
print(f"a = {a:.2f}")
print(f"b = {b:.2f}")
print(f"Trend equation: Y = {a:.2f} + {b:.2f}x")

# For 2024, x = 2024 - 2021 = 3.
forecast_x = 2024 - 2021
forecast = a + b * forecast_x

print(f"Forecast sales for 2024 = {forecast:.2f} crores")
