# Regresión bayesiana: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Modelo de regresión lineal bayesiana (Ejemplo 21)

### 1. Modelo de regresión lineal Bayesiano y Ejemplo 21

![foto 1](../fotos/01-261210-WA0023.jpg)

Modelo de regresión lineal Bayesiana

$y$ : variable respuesta.
$x_1, x_2, \ldots, x_k$ : variables predictoras

$y = \text{Precio de los departamentos (miles de dólares)}$
$x_1 = \text{Área } (m^2)$
$x_2 = \text{Distancia (cientos de m)}$
$x_3 = \text{Antigüedad (años)}$

$f(\beta, \sigma^2) \propto \frac{1}{\sigma^2} \quad (\text{dist. a priori})$

$f(\beta, \sigma^2 \mid y) \quad (\text{dist. posterior})$

$f(\beta \mid \sigma^2, y) \sim N(\hat{\beta}, \sigma^2 V_\beta) \quad (\text{dist. post condicional})$

$f(\sigma^2 \mid y) \sim \chi_{ip}^2(n-k-1, s^2) \quad (\text{dist. post marginal})$

$\Phi(0.3) = \Pr(Z \le 0.3)$
$Z \sim N(0, 1)$
$\Phi(0) = 0.5$

$\hat{Y} = X \hat{\beta}$
$\hat{Y} = \underbrace{X (X^T X)^{-1} X^T}_{H} Y$

Ejemplo 21 :

1. OLS : $\hat{y} = 75.7293 + 0.2847 x_1 + 0.9182 x_2 - 3.3766 x_3$

3. Modelo de regresión lineal Bayesiano : $\hat{y} = 75.9717525 + 0.2839617 x_1 + 0.9126838 x_2 - 3.3746104 x_3$

### 2. Modelo de regresión lineal Bayesiano - Ejemplo 21

![foto 2](../fotos/02-261210-WA0055.jpg)

Modelo de regresión lineal Bayesiano

$y$: variable respuesta.
$x_1, x_2, \dots, x_k$: variables predictoras.

$f(\boldsymbol{\beta}, \sigma^2) \propto \frac{1}{\sigma^2}$ (dist. a priori)

$f(\boldsymbol{\beta}, \sigma^2 | \underline{y})$ (dist. posterior)

$f(\boldsymbol{\beta} | \sigma^2, \underline{y}) \sim N(\hat{\boldsymbol{\beta}}, \sigma^2 V_{\beta})$ (dist. post. condicional)

$f(\sigma^2 | \underline{y}) \sim \chi^2_{ie}(n-k-1, s^2)$ (dist. post. marginal)

$y = \text{Precio de la vivienda (miles de dólares)}$
$x_1 = \text{Área } (m^2)$
$x_2 = \text{Distancia (cientos de m)}$
$x_3 = \text{Antigüedad (años)}$

Ejemplo 21:

OLS: $\hat{y} = 75.7293 + 0.2847 x_1 + 0.9182 x_2 - 3.3766 x_3$

### 3. Ejemplo 21: Comparación entre OLS y Modelo de Regresión Lineal Bayesiano

![foto 3](../fotos/03-261210-WA0034.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$x_3 = \text{Antigüedad (años)}$

$f(\underline{\beta}, \sigma^2 \mid \underline{y}) \quad (\text{dist. posterior})$

$f(\underline{\beta} \mid \sigma^2, \underline{y}) \sim N(\underline{\hat{\beta}}, \sigma^2 V_\beta) \quad (\text{dist. post. condicional})$

$f(\sigma^2 \mid \underline{y}) \sim \chi^2_{ie}(n - k - 1, s^2) \quad (\text{dist. post. marginal})$

Ejemplo 21:

1. OLS: $\hat{y} = 75.7293 + 0.2847 x_1 + 0.9182 x_2 - 3.3766 x_3$

2. [ilegible]

3. Modelo de regresión lineal Bayesiano: $\hat{y} = 75.9717525 + 0.2839617 x_1 + 0.9126838 x_2 - 3.3746104 x_3$

### 4. Validación del modelo y distribución predictiva a posteriori

![foto 4](../fotos/04-261210-WA0077.jpg)

## Validación del modelo

| | $y$ | $x_1$ | $x_2$ | $x_3$ | Simular $\tilde{y}$ |
|---|---|---|---|---|---|
| 1 | 48 | 75 | 0.1 | 12 | 5000 valores |
| 2 | 50 | 85 | 8.0 | 10 | 5000 valores |
| $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |

*(Gráfico de histograma con percentiles $p_5$ y $p_{95}$)*

Gráfico de intervalos predictivos para $\tilde{y}$ frente a los índices $1, 2, \dots, 21$:
- Índice 1: valor observado $48$ con intervalo de credibilidad vertical.
- Índice 2: valor observado $50$ con intervalo de credibilidad vertical.
- Índice 21: intervalo predictivo correspondiente.

## Práctica 5

### 5. Regresión lineal - Práctica Dirigida 5, Pregunta 1

![foto 5](../fotos/05-261210-WA0022.jpg)

PD5:

P.1: 
$y = \text{peso del recién nacido (gramos)}$
$x_1 = \text{tiempo de gestación (semanas)}$
$x_2 = \text{género } (0 = \text{masculino}, 1 = \text{femenino})$

a. 
$\hat{y} = -1610.3 + 120.9 x_1 - 163.0 x_2$

b. 
$\hat{y} = -1603.1038 + 120.6177 x_1 - 165.4251 x_2$

c. 
$x_1 = 36$
$x_2 = 0$
$\hat{y} = 2743.448$ gramos

$x_1 = 40$
$x_2 = 1$
$\hat{y} = 3063.292$ gramos

d. 
$x_1 = 35$
$x_2 = 0$
$\tilde{y} = 2615.231$ gramos

$x_1 = 39$
$x_2 = 1$
$\tilde{y} = 2942.815$ gramos

e. 
observación 4: $x_1 = 35, \quad x_2 = 0$

### 6. Práctica 5 - Problema 1: Regresión lineal bayesiana

![foto 6](../fotos/06-261211-WA0012.jpg)

P.P.5:

P1.

a. $\hat{y} = -1610.3 + 120.9x_1 - 163.0x_2$

b. El modelo de regresión lineal Bayesiano:
$\hat{y} = -1603.1038 + 120.6177x_1 - 165.4259x_2$

c. 36 semanas y niño: $\hat{y}_A = 2743.448$ gramos
40 semanas y niña: $\hat{y}_B = 3063.292$ gramos

d. 35 semanas y niño: $\tilde{y}_A = 2615.231$ gramos
39 semanas y niña: $\tilde{y}_B = 2942.815$ gramos

e. Lo más probable post. corresponde a la observación 4:
$$
\begin{array}{cc}
x_1 & x_2 \\
35 & 0
\end{array}
$$

### 7. Práctica Dirigida 5, Pregunta 1: Regresión lineal y regresión lineal bayesiana

![foto 7](../fotos/07-261211-WA0024.jpg)

P.D.5:

1. 

a. $\hat{y} = -1610.3 + 120.9 x_1 - 163.0 x_2$

b. El modelo de regresión lineal Bayesiano:
$$\hat{y} = -1603.1038 + 120.6177 x_1 - 165.4259 x_2$$

### 8. Práctica Dirigida 5, Problema 1: Regresión lineal bayesiana

![foto 8](../fotos/08-261211-WA0027.jpg)

P.D. 5:

P.1

a. $\hat{y} = -1610.3 + 120.9x_1 - 163.0x_2$

b. El modelo de regresión lineal Bayesiana:
$$\hat{y} = -1603.1038 + 120.6177x_1 - 165.4259x_2$$

c. 36 semanas y niño: $\hat{y}_A = 2743.448$ gramos

40 semanas y niña: $\hat{y}_B = 3063.292$ gramos

d. 35 semanas y niño: $\tilde{y}_A = 2615.231$ gramos

39 semanas y niña: $\tilde{y}_B = 2942.815$ gramos

e.

### 9. Regresión lineal bayesiana: análisis de outliers en R

![foto 9](../fotos/09-261211-WA0028.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

### Código en R (Editor)

```R
matplot(ribnd(obsv, obsv), cuanlim.pred.precio.x, type = "l", lty = 1, col = 1,
xlab = "Observaciones", ylab = "Precio")
points(obsv, AlfaroSolano$Precio, pch = 19, col = [ilegible])

plot(databb$Tiempo, prob.outlier)
text(databb$Tiempo, prob.outlier, labels = 1:24, pos = 2)

plot(AlfaroSolano$Distancia, prob.outlier)
text(AlfaroSolano$Distancia, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Antiguedad, prob.outlier)
text(AlfaroSolano$Antiguedad, prob.outlier, labels = 1:21, pos = 1)
```

### Consola de R

```R
> text(databb$Tiempo, prob.outlier, labels = 1:24, pos = 2)
> head(databb)
  Tiempo Peso Genero
1     40 2968      0
2     38 2795      0
3     40 3163      0
4     35 2925      0
5     36 2625      0
6     37 2847      0
```

## Ejercicios y examen

### 10. Práctica Dirigida 5, Pregunta 1: Regresión lineal Bayesiana

![foto 10](../fotos/10-260615-WA0059.jpg)

P.D.5:
P.1

a. $\hat{y} = -1610.3 + 120.9x_1 - 163.0x_2$

b. El modelo de regresión lineal Bayesiano:
$\hat{y} = -1603.1038 + 120.6177x_1 - 165.4259x_2$

c. 36 semanas y niño: $\hat{y}_A = 2743.448$ gramos
40 semanas y niña: $\hat{y}_B = 3063.292$ gramos

d. 35 semanas y niño: $\tilde{y}_A = 2615.231$ gramos
39 semanas y niña: $\tilde{y}_B = 2942.815$ gramos

e. La máx. prob. post. corresponde a la observación 4:

| $x_1$ | $x_2$ |
| :---: | :---: |
| 35 | 0 |

### 11. Regresión lineal bayesiana: precio promedio y predictivo para departamentos

![foto 11](../fotos/11-261210-WA0009.jpg)

P.4 : $\hat{y} = \text{Precio promedio de los departamentos con las características definidas en } x_1, x_2 \text{ y } x_3.$

| | | |
|---|---|---|
| $x_A$ | $140.1029$ | miles de dólares |
| $x_B$ | $125.9378$ | miles de dólares |
| $x_C$ | $138.4646$ | miles de dólares |
| $x_D$ | $124.3300$ | miles de dólares |

P.5 : $\checkmark$

P.6 : $\tilde{y} = \text{Precio de los departamentos}\dots$

| | | |
|---|---|---|
| $x_A$ | $139.9031$ | miles de dólares |
| $x_B$ | $125.2517$ | miles de dólares |
| $x_C$ | $137.8712$ | miles de dólares |
| $x_D$ | $123.7724$ | miles de dólares |

### 12. Examen - Regresión lineal bayesiana y modelo uniforme uniparamétrico

![foto 12](../fotos/12-261211-WA0009.jpg)

5. Una empresa dedicada a la fabricación de adhesivos industriales desea optimizar la resistencia al corte de un nuevo tipo de pegamento utilizado para ensamblaje de componentes plásticos. Dado que la resistencia mecánica del pegamento depende de varios factores durante su formulación y proceso de curado, el equipo de ingeniería decidió realizar un experimento controlado para evaluar cómo influyen ciertas variables de proceso en la calidad final del producto. En particular, se sospecha que la fuerza aplicada durante la unión ($X_1$) en gramos-fuerza, la potencia del equipo de curado ($X_2$) en miliwatts, la temperatura del proceso ($X_3$) en grados Celsius y el tiempo de envejecimiento del pegamento antes de la prueba ($X_4$) en años, pueden modificar significativamente la resistencia al corte ($Y$) medida en gramos-fuerza. Los datos se encuentran en ResistenciaBayes. Para las siguientes preguntas usar donde sea necesario set.seed(4796).

a. Presentar el modelo de regresión lineal estimado, con seis decimales, usando una muestra de tamaño 7000 a partir de la distribución posterior conjunta de $(\beta, \sigma^2)$ considerando una distribución a priori no informativa. **1.5 pto**

$$\hat{y} = -37.5919280 + 0.2077662 \, X_1 + 0.4972081 \, X_2 + 0.1312372 \, X_3 + 0.2597371 \, X_4$$

b. Estimar la resistencia al corte cuando la fuerza aplicada durante la unión es 32 gramos-fuerza, la potencia del equipo de curado es 70 miliwatts, la temperatura del proceso es 200 grados y el tiempo de envejecimiento es de 18 años. **1.5 pto**

$$\tilde{y} = 34.76214 \text{ gramos-fuerza}$$

6. Se tiene una muestra aleatoria $y_1, y_2, \dots, y_n$ desde la distribución $\mathcal{U}\left(\theta - \frac{1}{2}, \theta + \frac{1}{2}\right)$.

a. Hallar la distribución posterior y sus parámetros considerando una distribución a priori no informativa $f(\theta) \propto 1$. **1.5 pto**

Dist. fud: $y|\theta \sim \mathcal{U}\left(\theta-\frac{1}{2}, \theta+\frac{1}{2}\right)$
$$f(y|\theta) = 1, \quad \theta-\frac{1}{2} < y < \theta+\frac{1}{2}$$

F.V. $L(\theta|\underline{y}) = \prod_{i=1}^n I\left(\theta-\frac{1}{2} < y_i < \theta+\frac{1}{2}\right)$

$$\theta - \frac{1}{2} < y_{(1)} \implies \theta < y_{(1)} + \frac{1}{2}$$
$$y_{(n)} < \theta + \frac{1}{2} \implies y_{(n)} - \frac{1}{2} < \theta$$
$$y_{(n)} - \frac{1}{2} < \theta < y_{(1)} + \frac{1}{2}$$

Dist. post: $f(\theta|\underline{y}) \propto f(y|\theta) \cdot f(\theta) = 1$

$$\theta|\underline{y} \sim \mathcal{U}\left(y_{(n)}-\frac{1}{2}, y_{(1)}+\frac{1}{2}\right)$$

### 13. Examen final - Regresión lineal bayesiana y teoría de decisión (función de pérdida)

![foto 13](../fotos/13-261211-WA0016.jpg)

a. Presentar el modelo de regresión lineal usando una muestra de tamaño 8000 a partir de la distribución posterior conjunta de $(\beta, \sigma^2)$ considerando una distribución a priori no informativa. Usar set.seed(7543). $1.5\text{ ptos.}$

Por muestra de tamaño $8000$

Resistencia
$\text{Fuerza} \quad \text{Potencia} \quad \text{Temperatura} \quad \text{Tiempo}$
$y = -37.2775931 + 0.2067827 x_1 + 0.4967260 x_2 + 0.1287838 x_3 + 0.2576800 x_4$

b. Estimar la resistencia de un cable que fue sometido a $32\text{ g}$ de fuerza, $70\text{ mW}$ de potencia, $200\text{ °C}$ de temperatura y un tiempo $18\text{ años}$. Usar set.seed(8291). $1.5\text{ ptos.}$

5. Hallar el estimador para $\theta$ considerando la función pérdida definida por:

$L(\theta, a) = \begin{cases} k_0(\theta - a) & \text{si } \theta \ge a \\ k_1(a - \theta) & \text{si } \theta < a \end{cases}$

donde $k_0 > 0$ y $k_1 > 0$. $3.0\text{ ptos.}$

$P(a, y) = \int_{-\infty}^{a} k_1(a - \theta) f(\theta|y) d\theta + \int_{a}^{+\infty} k_0(\theta - a) f(\theta|y) d\theta$

$\frac{dP(a, y)}{da} = k_1 \int_{-\infty}^{a} f(\theta|y) d\theta - k_0 \int_{a}^{+\infty} f(\theta|y) d\theta = 0$

$\rightarrow k_1 \int_{-\infty}^{a} f(\theta|y) d\theta = k_0 \int_{a}^{+\infty} f(\theta|y) d\theta$

$k_1 F_{\theta|y}(a) = k_0 (1 - F_{\theta|y}(a))$

$k_1 F_{\theta|y}(a) = k_0 - k_0 F_{\theta|y}(a)$

$F_{\theta|y}(a) = \frac{k_0}{k_0 + k_1}$

$a = \hat{\theta} = F_{\theta|y}^{-1} \left( \frac{k_0}{k_0 + k_1} \right)$

La Molina, 3 de julio del 2025
4
