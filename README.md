## linear lls

$$a = \frac{\text{Cov}(x,y)}{\text{Var}(x)} = \frac{\sum_{i=1}^{n} x_i y_i - n\bar{x}\bar{y}}{\sum_{i=1}^{n} x_i^2 - n\bar{x}^2}$$

$$a = \frac{n\sum_{i=1}^{n} x_i y_i - \sum_{i=1}^{n} x_i \sum_{i=1}^{n} y_i}{n\sum_{i=1}^{n} x_i^2 - \left(\sum_{i=1}^{n} x_i\right)^2}$$

$$b = \bar{y} - a\bar{x}$$

$$b = \frac{\sum_{i=1}^{n} y_i - a\sum_{i=1}^{n} x_i}{n}$$


## higher-order lls

$$y = a_n x^n + a_{n-1} x^{n-1} + \cdots + a_1 x + a_0$$

$$y = \sum_{i=0}^{n} a_i x^i$$

$$\mathbf{A} = \begin{bmatrix}
\sum x_j^0 & \sum x_j^1 & \sum x_j^2 & \cdots & \sum x_j^n \\
\sum x_j^1 & \sum x_j^2 & \sum x_j^3 & \cdots & \sum x_j^{n+1} \\
\sum x_j^2 & \sum x_j^3 & \sum x_j^4 & \cdots & \sum x_j^{n+2} \\
\vdots & \vdots & \vdots & \ddots & \vdots \\
\sum x_j^n & \sum x_j^{n+1} & \sum x_j^{n+2} & \cdots & \sum x_j^{2n}
\end{bmatrix}$$

$$\mathbf{a} = \begin{bmatrix} a_0 \\ a_1 \\ a_2 \\ \vdots \\ a_n \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} \sum y_j \\ \sum x_j y_j \\ \sum x_j^2 y_j \\ \vdots \\ \sum x_j^n y_j \end{bmatrix}$$

### Ex:)  $y = a_2 x^2 + a_1 x + a_0$

$$\begin{bmatrix}
\sum x_j^4 & \sum x_j^3 & \sum x_j^2 \\
\sum x_j^3 & \sum x_j^2 & \sum x_j \\
\sum x_j^2 & \sum x_j & m
\end{bmatrix}
\begin{bmatrix} a_2 \\ a_1 \\ a_0 \end{bmatrix} = 
\begin{bmatrix} \sum x_j^2 y_j \\ \sum x_j y_j \\ \sum y_j \end{bmatrix}$$

