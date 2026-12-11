# Multiple Linear Regression — Real Dataset

The 20 observations in this dataset were transcribed from the uploaded classroom slide.

## Model

\[
\hat{Y}=b_0+b_1X_1+b_2X_2+b_3X_3
\]

## Dataset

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

## Normal equations

With an intercept, the least-squares normal equations are:

\[
(X^TX)B=X^TY
\]

For this dataset:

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

Solving gives:

- Intercept \(b_0=12.01139276\)
- \(b_1=1.30894082\)
- \(b_2=1.66720160\)
- \(b_3=-2.12303013\)

## Final regression equation

\[
\boxed{\hat{Y}=12.0114+1.3089X_1+1.6672X_2-2.1230X_3}
\]

## Goodness of fit

\[
R^2=0.9261
\]

The fitted model explains approximately 92.61% of the variation in Y for these 20 observations.

## Run the Python program

Install NumPy:

    python -m pip install numpy

Run:

    python multiple_linear_regression.py
