# Linear Regression: Least Squares Method

Fit the straight line **y = a + bx** to the observations:

| x | y |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 5 |
| 4 | 4 |
| 5 | 5 |

## 1. Calculation table

| x | y | x² | xy |
|---:|---:|---:|---:|
| 1 | 2 | 1 | 2 |
| 2 | 4 | 4 | 8 |
| 3 | 5 | 9 | 15 |
| 4 | 4 | 16 | 16 |
| 5 | 5 | 25 | 25 |
| **Total** | **20** | **55** | **66** |

n = 5, Σx = 15, Σy = 20, Σx² = 55, Σxy = 66.

**Note:** Σx = 15, not zero, so use both full normal equations.

## 2. Full normal equations

For y = a + bx:

Σy = na + bΣx  
Σxy = aΣx + bΣx²

Substitute the values:

20 = 5a + 15b  ...(1)  
66 = 15a + 55b ...(2)

Multiply equation (1) by 3:

60 = 15a + 45b

Subtract this from equation (2):

6 = 10b, therefore **b = 0.6**.

Substitute b = 0.6 into equation (1):

20 = 5a + 15(0.6)  
20 = 5a + 9  
**a = 2.2**

## 3. Fitted regression equation

**y = 2.2 + 0.6x**

## 4. Actual and predicted values

| x | Actual y | Predicted y = 2.2 + 0.6x |
|---:|---:|---:|
| 1 | 2 | 2.8 |
| 2 | 4 | 3.4 |
| 3 | 5 | 4.0 |
| 4 | 4 | 4.6 |
| 5 | 5 | 5.2 |

## 5. Graphs

### Original dataset (dots only)

![Original dataset scatter plot](dataset_graph.svg)

### Fitted regression line

![Fitted regression line](regression_line.svg)

## 6. Run the Python program

Install Matplotlib if needed:

    python -m pip install matplotlib

Run:

    python linear_regression.py

The program calculates the coefficients using the full normal equations and saves both graphs as PNG files.

## Result

- Intercept (a): **2.2**
- Slope (b): **0.6**
- Regression line: **y = 2.2 + 0.6x**


---

# Question 2: Sales Trend and Forecast for 2024

Sales (in crores) from 2019 to 2023 are 10, 12, 15, 14, and 19. Fit a linear trend and forecast sales for 2024.

## 1. Assign coded time values

Take 2021 as the origin, so x = 0 for 2021.

| Year | Sales (Y) | x | xY | x² |
|---:|---:|---:|---:|---:|
| 2019 | 10 | -2 | -20 | 4 |
| 2020 | 12 | -1 | -12 | 1 |
| 2021 | 15 | 0 | 0 | 0 |
| 2022 | 14 | 1 | 14 | 1 |
| 2023 | 19 | 2 | 38 | 4 |
| **Total** | **70** | **0** | **20** | **10** |

## 2. Calculate the trend equation

The linear trend equation is:

**Y = a + bx**

Since Σx = 0:

a = ΣY / n = 70 / 5 = 14

b = ΣxY / Σx² = 20 / 10 = 2

Therefore:

**Y = 14 + 2x**

## 3. Forecast for 2024

For 2024, x = 3.

Y = 14 + 2(3)  
Y = 14 + 6  
**Y = 20 crores**

## Result

The estimated sales for 2024 are **₹20 crores**.

| Year | Actual sales / forecast (₹ crores) |
|---:|---:|
| 2019 | 10 |
| 2020 | 12 |
| 2021 | 15 |
| 2022 | 14 |
| 2023 | 19 |
| **2024 (forecast)** | **20** |



## 4. Sales graphs

### Scatter plot of actual sales (2019–2023)

![Sales scatter plot](sales_scatter_plot.svg)

### Trend line and 2024 forecast

![Sales trend and forecast graph](sales_forecast_graph.svg)

The red line shows the fitted trend **Y = 14 + 2x**. The green point marks the forecast for 2024: **₹20 crores**.

