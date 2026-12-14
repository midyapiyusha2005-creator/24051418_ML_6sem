# Heart Disease Analysis

Data inspection, cleaning and exploratory data analysis (EDA) of the UCI Heart Disease dataset (Cleveland, 303 patients).

## Files
- `heart_disease_inspection.ipynb`: the full notebook
- `heart_disease_clean.csv`: the cleaned dataset

## What was done
- Loaded and inspected the data (shape, types, missing values, duplicates, statistics)
- Cleaned it: filled missing values in `ca` and `thal`, removed duplicates, fixed data types, created a binary target
- EDA: histograms, box plots, count plots, correlation heatmap and scatter plots

## Source
Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). Heart Disease. UCI Machine Learning Repository. https://doi.org/10.24432/C52P4X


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



---

# Question 3: Multiple Linear Regression — Real Dataset

This question uses the 20 observations transcribed from the classroom slide. The dependent variable is Y, and the independent variables are X1, X2, and X3.

## 1. Dataset

| No. | Y | X1 | X2 | X3 |
|---:|---:|---:|---:|---:|
| 1 | 35 | 8.4 | 8.0 | 1.0 |
| 2 | 10 | 2.0 | 6.5 | 8.5 |
| 3 | 9 | 3.5 | 6.2 | 6.5 |
| 4 | 30 | 10.4 | 5.0 | 1.5 |
| 5 | 20 | 6.5 | 6.5 | 7.5 |
| 6 | 23 | 6.2 | 7.3 | 4.5 |
| 7 | 28 | 12.4 | 6.4 | 4.0 |
| 8 | 8 | 7.0 | 6.0 | 10.0 |
| 9 | 29 | 5.8 | 6.1 | 3.0 |
| 10 | 4 | 3.0 | 5.4 | 11.0 |
| 11 | 18 | 6.0 | 7.3 | 4.5 |
| 12 | 14 | 5.5 | 6.6 | 5.5 |
| 13 | 32 | 9.0 | 6.5 | 2.5 |
| 14 | 6 | 1.1 | 5.8 | 7.0 |
| 15 | 8 | 2.1 | 7.1 | 9.0 |
| 16 | 37 | 10.0 | 8.5 | 2.0 |
| 17 | 25 | 7.0 | 5.5 | 3.0 |
| 18 | 15 | 5.0 | 5.0 | 4.5 |
| 19 | 30 | 9.3 | 7.9 | 3.0 |
| 20 | 10 | 4.4 | 4.5 | 7.9 |

## 2. Multiple linear regression model

For three independent variables, the model is:

\[
\hat{Y}=b_0+b_1X_1+b_2X_2+b_3X_3
\]

In matrix form, the least-squares normal equations are:

\[
(X^TX)B=X^TY
\]

where B contains the four unknown coefficients: the intercept and the three slopes.

## 3. Normal equations

\[
X^TX=
\begin{bmatrix}
20&124.6&128.1&106.4\\
124.6&953.78&816.01&542.91\\
128.1&816.01&841.87&661.10\\
106.4&542.91&661.10&731.66
\end{bmatrix}
\]

\[
X^TY=
\begin{bmatrix}
391\\2952.9\\2606.8\\1537.5
\end{bmatrix}
\]

Solving these simultaneous equations gives:

| Coefficient | Value |
|---|---:|
| Intercept (b0) | 12.01139276 |
| b1 (X1) | 1.30894082 |
| b2 (X2) | 1.66720160 |
| b3 (X3) | -2.12303013 |

## 4. Final regression equation

\[
\boxed{\hat{Y}=12.0114+1.3089X_1+1.6672X_2-2.1230X_3}
\]

## 5. Goodness of fit

\[
R^2=0.9261
\]

The model explains approximately **92.61%** of the variation in Y for these 20 observations.

## 6. Python program

The Python implementation is in the file multiple_linear_regression.py, and the dataset is also available in multiple_regression_data.csv.

Install NumPy if required:

    python -m pip install numpy

Run the program:

    python multiple_linear_regression.py

The program solves the least-squares normal equations, prints the four coefficients, calculates R-squared, and displays actual and predicted Y values.

## Result

\[
\boxed{\hat{Y}=12.0114+1.3089X_1+1.6672X_2-2.1230X_3}
\]

---

# Question 4: Simple Linear Regression Using Gradient Descent

Given the observations:

| x | y |
|---:|---:|
| 1 | 3 |
| 2 | 5 |
| 3 | 7 |

## 1. Model

The prediction equation is:

\[
\hat y = w_0 + w_1x
\]

Here, \(w_0\) is the intercept and \(w_1\) is the slope.

## 2. Cost function (error)

For \(m=3\) observations, use the mean squared error cost with the \(1/(2m)\) convention:

\[
J(w_0,w_1)=\frac{1}{2m}\sum_{i=1}^{m}(w_0+w_1x_i-y_i)^2
\]

The partial derivatives are:

\[
\frac{\partial J}{\partial w_0}=\frac{1}{m}\sum(\hat y_i-y_i)
\]

\[
\frac{\partial J}{\partial w_1}=\frac{1}{m}\sum(\hat y_i-y_i)x_i
\]

## 3. Gradient descent updates

Start with \(w_0=0\), \(w_1=0\), and learning rate \(\alpha=0.1\). At each iteration, calculate both gradients using the current weights, then update:

\[
w_0 \leftarrow w_0-\alpha\frac{\partial J}{\partial w_0}
\qquad
w_1 \leftarrow w_1-\alpha\frac{\partial J}{\partial w_1}
\]

The Python program performs 1000 iterations and prints the final weights and cost.

## 4. Final result

The data follows the line exactly:

\[
\boxed{w_0=1,\quad w_1=2}
\]

Therefore, the fitted equation is:

\[
\boxed{\hat y=1+2x}
\]

The minimum cost is zero (up to floating-point rounding).

## 5. Error graph

The contour graph shows the cost for different combinations of \(w_0\) and \(w_1\), together with the gradient descent path toward the minimum at (1, 2).

![Gradient descent error contour](gradient_descent_error_contour.svg)

The Python program also generates a cost-versus-iteration graph named `gradient_descent_cost.png` when it is run.

## 6. Python implementation

File: `gradient_descent.py`

Install the required libraries:

    python -m pip install numpy matplotlib

Run:

    python gradient_descent.py
