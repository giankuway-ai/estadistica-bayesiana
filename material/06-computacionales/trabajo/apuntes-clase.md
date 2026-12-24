# Métodos computacionales: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Familias no conjugadas (Ejemplo 22)

### 1. Ejemplo 22: Distribución fundamental binomial y familias conjugadas

![foto 1](../fotos/01-261210-WA0078.jpg)

Dist. fundamental: $y|\theta \sim f(y|\theta)$

Dist. a priori: $\theta \sim f(\theta)$

Dist. posterior: $\theta|y \sim f(\theta|y) \begin{cases} f(\theta|y) \text{ pertenece a alguna familia conjugada (MC)} \\ f(\theta|y) \text{ no pertenece a ninguna familia conjugada (MR)} \end{cases}$

$\int f(\theta|y) d\theta = \int k \cdot f(y|\theta) f(\theta) d\theta = 1$

Ejemplo 22: $y = \text{número de componentes que fallan durante el turno de inspección}$

Dist. fund: $y|n \sim BI(n, 0.50) \quad y = 0, 1, 2, \dots, n$

$f(y|n) = \binom{n}{y} 0.50^y (0.50)^{n-y}$

$f(y|n) = \frac{n!}{y!(n-y)!} (0.50)^n \quad \text{entonces } f(y|n) = \frac{n!}{(n-y)!} (0.50)^n, \quad y = 0, 1, 2, \dots, n$

### 2. Ejemplo de distribución a priori geométrica, cálculo de constante k, esperanza y varianza a posteriori

![foto 2](../fotos/02-261210-WA0065.jpg)

Dist a priori: 
$n \sim GE(0.25)$
$f(n) = 0.25 (0.75)^{n-1}, \quad n = 1, 2, 3, \dots$
$f(n) \propto (0.75)^n$

$f(n|y) \propto f(y|n) f(n)$
$\propto \frac{n!}{(n-y)!} (0.50)^n (0.75)^{n-1}$
$f(n|y) \propto \frac{n!}{(n-y)!} (0.375)^n$
$f(n|y) = k \frac{n!}{(n-y)!} (0.375)^n, \quad n \ge y$
$f(n|y=5) = k \frac{n!}{(n-5)!} (0.375)^n, \quad n \ge 5$

$k = \frac{1}{\sum_{n=5}^{\infty} \frac{n!}{(n-5)!} (0.375)^n} = \frac{1}{14.92992} = 0.0669796$

$f(n|y=5) = 0.0669796 \frac{n!}{(n-5)!} (0.375)^n, \quad n \ge 5$

$E[n|y=5] = \sum_{n=5}^{\infty} n f(n|y=5) = 8.6 \text{ componentes inspeccionados}$

$E[n^2|y=5] = \sum_{n=5}^{\infty} n^2 f(n|y=5) = 79.72$

$V[n|y=5] = 79.72 - (8.6)^2 = 5.76 \text{ (componentes inspeccionados)}^2$

**Código R (pantalla derecha):**
```R
Pregunta 1
y <- c(1.61, 3.72, ...)
n <- length(y)
suma.y <- sum(y)
f <- function(theta) ...
k <- 1 / integrate(...)
posterior <- function(...)
for (n in 5:50) {
  p <- k * (factorial(...)
  suma <- suma + p
}
```

### 3. Estimadores puntuales e intervalos de credibilidad

![foto 3](../fotos/03-261210-WA0041.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$$f(\theta|y) = k \frac{(0.5)^{58} (0.6048)^\theta \cdot \theta \cdot \exp\left\{-\left(\frac{\theta}{3}\right)^2\right\}}{\Gamma(\theta)^5}$$

$$f(\theta|y) = k \frac{\theta (0.0189)^\theta \exp\left\{-\left(\frac{\theta}{3}\right)^2\right\}}{\Gamma(\theta)^5}$$

$$f(\theta|y) = k (74.2627) \frac{\theta (0.0189)^\theta \exp\left\{-\left(\frac{\theta}{3}\right)^2\right\}}{\Gamma(\theta)^5} ; \theta > 0$$

b. Función pérdida cuadrática:
$$\hat{\theta} = E[\theta|y] = 1.046119 \text{ segundos?}$$

Función pérdida valor absoluto:
$$\hat{\theta} = \text{Mediana}[\theta|y] = 1.02066 \text{ segundos?}$$

Función pérdida 0-1:
$$\hat{\theta} = \text{Moda}[\theta|y] = 0.9685003 \text{ segundos?}$$

c. 
$$q_1(0.025) = 0.4942254$$

$$q_2(0.975) = 1.742615$$

$$\Pr(0.4942254 \leqslant \theta \leqslant 1.742615 | \underline{y}) = 0.95$$

d. 
$$Q_3 = q(0.75) = 1.248132$$

6. [ilegible]

### 4. Ejemplo 23: Modelo exponencial y distribución posterior con priori Cauchy

![foto 4](../fotos/04-261210-WA0086.jpg)

3. Mediana $[n \mid y=5] = 8$ componentes inspeccionados
   Moda $[n \mid y=5] = 7$ u $8$ componentes inspeccionados

4. $Q_3 [n \mid y=5] = 10$ componentes inspeccionados

Ejemplo 23: $y = \text{tiempo de respuesta de un servidor (segundos)}$

Dist. fund. $y \mid \theta \sim E(\theta)$

$f(y \mid \theta) = \theta \exp\{-\theta y\} \quad ; \quad y > 0$

$\underline{y} = (y_1, y_2, \dots, y_n)$

F.V. $L(\theta \mid \underline{y}) = \theta^5 \exp\left\{-\theta \sum_{i=1}^{5} y_i\right\}$

Dist. a priori. $f(\theta) = \frac{2}{\pi(1+\theta^2)} \quad ; \quad \theta > 0$

Dist. posterior: $f(\theta \mid \underline{y}) = k \frac{\theta^5 \exp\{-9.29\theta\}}{1+\theta^2} \quad ; \quad \theta > 0$

$k = \frac{1}{\int_{\theta=0}^{\infty} \frac{\theta^5 \exp\{-9.29\theta\}}{1+\theta^2} d\theta}$

### 5. Ejercicio 4: Modelo Gamma con parámetro de forma desconocido (prior Rayleigh) y estimación por pérdida absoluta

![foto 5](../fotos/05-261211-WA0010.jpg)

4. Una empresa de envases metálicos estudia los tiempos (horas) requeridos para calibrar una prensa hidráulica al inicio de cada turno. Estudios anteriores muestran que los tiempos de calibración pueden modelarse mediante una distribución gamma con parámetro de escala inversa $\beta = 2$ minutos. El parámetro de forma está relacionado con la estabilidad del proceso de calibración y se asume que su distribución a priori es Rayleigh con parámetro de escala $\sigma = 3$. Se registran los tiempos de calibración, en horas, de ocho turnos seleccionados aleatoriamente: 0.9667, 0.1213, 0.1075, 0.1354, 0.1257, 0.1153, 0.0958 y 0.1233.
a. Obtener la distribución posterior. Presentar el procedimiento que justifica los resultados obtenidos. Para hallar la constante integrar desde 0 hasta 4. 2.5 ptos

$y = \text{tiempo requerido para calibrar una prensa hidráulica (minutos)}$

$\text{Dist. fund. } y \mid \alpha \sim G(\alpha, \beta=2)$

$$f(y \mid \alpha) = \frac{2^\alpha}{\Gamma(\alpha)} y^{\alpha - 1} \exp\{-2y\}$$

$\text{Función de verosimilitud:}$

$$L(\alpha \mid y) \propto \frac{2^{n\alpha}}{\Gamma(\alpha)^n} \left[ \prod_{i=1}^n y_i \right]^{\alpha}$$

$\text{Dist. a priori: } \alpha \sim R(\sigma=3) \text{ ent. } f(\alpha) \propto \alpha \exp\left\{ -\frac{\alpha^2}{18} \right\}$

$\text{Dist. post.:}$

$$f(\alpha \mid y) \propto \frac{2^{n\alpha}}{\Gamma(\alpha)^n} \left[ \prod_{i=1}^n y_i \right]^\alpha \exp \left\{ - \frac{\alpha^2}{18} \right\}, \quad \alpha > 0$$

$$k = 15987.9$$

b. Estimar el parámetro usando la función pérdida valor absoluto. Presentar los códigos en R usados para obtener su respuesta. 1.0 pto

$$\text{Med}[\theta \mid y] = 0.802223$$

## Monte Carlo y rechazo

### 6. Método de Monte Carlo, estimación y simulación

![foto 6](../fotos/06-261210-WA0014.jpg)

Método de Monte Carlo

Dist. fnd: $f(y|\theta)$
$\llcorner \ \underline{y} = (y_1, y_2, \dots, y_n)$

Dist. a priori: $f(\theta)$

Dist. posterior: $f(\theta|\underline{y}) \propto L(\theta|\underline{y})f(\theta)$

Objetivo: Estimar $h(\theta)$

$$\hat{h(\theta)} = E[h(\theta)|\underline{y}] = \int_{\Theta} h(\theta) f(\theta|\underline{y}) d\theta$$
Monte Carlo

$$f(\theta|\underline{y}) \xrightarrow{\text{simulación}} \theta^{(1)}, \theta^{(2)}, \dots, \theta^{(m)}$$

$$\hat{h(\theta)} = \bar{h} = \frac{1}{m} \sum_{j=1}^m h(\theta^{(j)})$$
Estimador de Monte Carlo

### 7. Cronograma y métodos computacionales (Monte Carlo y Muestreo de Rechazo)

![foto 7](../fotos/07-261203-WA0254.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$$\frac{(0.0189)^\theta \exp\left\{-\left(\frac{\theta}{3}\right)^2\right\}}{\Gamma(\theta^5)}; \quad \theta > 0$$

$$P_r(0.4942254 \leqslant \theta \leqslant 1.742615) = \dots$$

d. $Q_3 = q(0.75) = 1.248132$

1. Método de Monte Carlo.
2. Muestreo de Rechazo [MR]

Semana 15 : 

Semana 16 : EC2 [Función pérdida continua $\rightarrow$ MR]
LES1. [Por confirmar]

Semana 17 : Exposición Sábado

[ilegible] $\theta | y] = 1.046119$ segundos?

Absoluto:
media $[\theta | y] = 1.02066$ segundos?

[ilegible] $[\theta | y] = 0.9685003$ segundos?

6. E...
7. L...
8. L... t...

(*) La [ilegible] escrit... posib...

### 8. Método de Monte Carlo y estimador de Monte Carlo

![foto 8](../fotos/08-261210-WA0084.jpg)

Dist. posterior:
$$f(\theta | \underline{y}) = k \cdot \frac{\exp\{-1.25(\theta - 5.51)^2\}}{1 + \theta^2} \quad ; \quad -\infty < \theta < \infty$$

$$f(\theta | \underline{y}) = 19.03967 \cdot \frac{\exp\{-1.25(\theta - 5.51)^2\}}{1 + \theta^2} \quad ; \quad -\infty < \theta < \infty$$

OBSV: Método de Monte Carlo

1. Dist. conjugadas:

P.6: Dist. fund: $y | \theta \sim \mathcal{E}(\theta)$
Dist. a priori: $\theta \sim \mathcal{G}(\alpha, \beta)$ (conjugada)
Dist. post: $\theta | \underline{y} \sim \mathcal{G}(\alpha_n, \beta_n) \longrightarrow$ Existe función en R: `rgamma` que permite simular valores de la dist. post. 
$\theta^{(1)}, \theta^{(2)}, \dots, \theta^{(m)}$

Estimador de Monte Carlo para $h(\theta)$:
$$\hat{h}(\theta) = \frac{1}{m} \sum_{i=1}^m h(\theta^{(i)})$$

## Ejemplo 23: tiempo de respuesta

### 9. Ejemplo 23: modelo exponencial para el tiempo de respuesta de un servidor

![foto 9](../fotos/09-260611-WA0030.jpg)

Ejemplo 23

$y = \text{tiempo de respuesta (segundos) de un servidor}$

Dist. fnd: $y \mid \theta \sim \text{E}(\theta)$

$f(y \mid \theta) = \theta \exp\{-\theta y\}$

$\llcorner \quad \underline{y} = (y_1, y_2, \dots, y_n)$

F.V.: $L(\theta \mid \underline{y}) = \theta^n \exp\left\{-\theta \sum_{i=1}^n y_i\right\}$

Dist. a priori: $f(\theta) = \frac{2}{\pi(1+\theta^2)}, \quad \theta \ge 0$

Dist. posterior:

$f(\theta \mid \underline{y}) \propto L(\theta \mid \underline{y}) f(\theta)$

$f(\theta \mid \underline{y}) = k \frac{\theta^n \exp\left\{-\theta \sum_{i=1}^n y_i\right\}}{1+\theta^2}$

$f(\theta \mid \underline{y}) = k \frac{\theta^5 \exp\{-9.29\theta\}}{1+\theta^2}, \quad \theta > 0$

$k \int_0^\infty \frac{\theta^5 \exp\{-9.29\theta\}}{1+\theta^2} d\theta = 1$

$f(\theta \mid \underline{y}) = 7527.968 \frac{\theta^5 \exp\{-9.29\theta\}}{1+\theta^2}, \quad \theta > 0$

### 10. Ejemplo 23: Modelo exponencial para tiempo de respuesta de un servidor con distribución a priori

![foto 10](../fotos/10-260615-WA0060.jpg)

Ejemplo 23 :
$y = \text{tiempo de respuesta (segundos) de un servidor}$

Dist. fnd: $y \mid \theta \sim E(\theta)$
$f(y \mid \theta) = \theta \exp\{-\theta y\}$
$\underline{y} = (y_1, y_2, \dots, y_n)$

F.V: $L(\theta \mid \underline{y}) = \theta^n \exp\left\{-\theta \sum_{i=1}^n y_i\right\}$

Dist. a priori: $f(\theta) = \frac{2}{\pi(1+\theta^2)} \quad, \quad \theta \ge 0$

Dist. posterior:

$f(\theta \mid \underline{y}) \propto L(\theta \mid \underline{y}) f(\theta)$

$\propto \frac{\theta^n \exp\left\{-\theta \sum_{i=1}^n y_i\right\}}{1+\theta^2}$

$f(\theta \mid \underline{y}) = k \frac{\theta^n \exp\left\{-\theta \sum_{i=1}^n y_i\right\}}{1+\theta^2}$

$f(\theta \mid \underline{y}) = k \frac{\theta^5 \exp\{-9.29\theta\}}{1+\theta^2} \quad, \quad \theta \ge 0$

$k \int_{\theta=0}^{\infty} \frac{\theta^5 \exp\{-9.29\theta\}}{1+\theta^2} d\theta = 1$

$f(\theta \mid \underline{y}) = 7527.968 \cdot \frac{\theta^5 \exp\{-9.29\theta\}}{1+\theta^2} \quad, \quad \theta \ge 0$

### 11. Cálculo de esperanza y varianza posterior (Pregunta 2)

![foto 11](../fotos/11-260611-WA0031.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

2. $E[\theta|\underline{y}] = \int_{\theta=0}^{\infty} \theta \cdot f(\theta|\underline{y}) d\theta = 0.5905763 \text{ segundos}$

$V[\theta|\underline{y}] = E[\theta^2|\underline{y}] - (E[\theta|\underline{y}])^2$

$= \int_{\theta=0}^{\infty} \theta^2 \cdot f(\theta|\underline{y}) d\theta - (0.5905763)^2 = 0.05650573 \text{ (segundos})^2$

3. [ilegible]

### 12. Cálculo de estimadores a posteriori (esperanza, varianza, mediana y moda, ejercicios 2 y 3)

![foto 12](../fotos/12-260615-WA0061.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

2. $E[\theta|\underline{y}] = \int_{\theta=0}^{\infty} \theta \cdot f(\theta|\underline{y}) d\theta = 0.5905763 \text{ segundos}$

$V[\theta|\underline{y}] = E[\theta^2|\underline{y}] - \left(E[\theta|\underline{y}]\right)^2$

$= \int_{\theta=0}^{\infty} \theta^2 \cdot f(\theta|\underline{y}) d\theta - (0.5905763)^2 = 0.05650573 \text{ (segundos)}^2$

3. $\int_{\theta=0}^{\theta_0} 7527.968 \frac{\theta^5 \exp\{-9.29\theta\}}{[ilegible] + \theta^2} d\theta - 0.5 = 0$

$f(x) = 0$

$\text{Mediana}[\theta|\underline{y}] = 0.5590202 \text{ segundos}$

$\text{Moda}[\theta|\underline{y}] = 0.4957732 \text{ segundos}$

### 13. Intervalos de credibilidad y función de pérdida posterior (Ejemplo 23)

![foto 13](../fotos/13-260615-WA0054.jpg)

Ejemplo 23 :

4. $\Pr(q_4 \le \theta \le q_{96} \mid \underline{y}) = 0.92$

$\Pr(0.2469338 \le \theta \le 1.064617 \mid \underline{y}) = 0.92$

5. 

$\rho(a, \underline{y}) = \int_{\theta=0}^{\infty} l(\theta, a) f(\theta \mid \underline{y}) d\theta \quad\quad a = \hat{\theta} = 0.495 \text{ segundos}$

$\rho(a, \underline{y}) = \int_{\theta=0}^{\infty} \left[ \frac{(\theta - a)^2}{\theta} \cdot \frac{(7527.968) \theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} \right] d\theta$

$= 7527.968 \int_{\theta=0}^{\infty} \frac{(\theta - a)^2}{\theta} \cdot \frac{\theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} d\theta = 7527.968 \int_{\theta=0}^{\infty} \frac{(\theta - a)^2 \theta^4 \exp\{-9.29\theta\}}{1 + \theta^2} d\theta$

### 14. Ejemplo 23: Intervalos de credibilidad y función de pérdida posterior esperada

![foto 14](../fotos/14-260615-WA0062.jpg)

Ejemplo 23:

4. 
$$\Pr(q_4 \le \theta \le q_{96} \mid \underline{y}) = 0.92$$
$$\Pr(0.2469338 \le \theta \le 1.064617 \mid \underline{y}) = 0.92$$

5. 
$$\rho(a, \underline{y}) = \int_{\theta=0}^{\infty} l(\theta, a) f(\theta \mid \underline{y}) \, d\theta$$

$$\rho(a, \underline{y}) = \int_{\theta=0}^{\infty} \left( \frac{(\theta - a)^2}{\theta} \cdot \frac{(7527.968) \, \theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} \right) d\theta$$

$$= 7527.968 \int_{\theta=0}^{\infty} \frac{(\theta - a)^2}{\theta} \cdot \frac{\theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} \, d\theta = 7527.968 \int_{\theta=0}^{\infty} \frac{(\theta - a)^2 \, \theta^4 \exp\{-9.29\theta\}}{1 + \theta^2} \, d\theta$$

*(Nota al margen derecho: $a = \hat{\theta} = 0.495 \text{ segundos}$)*

### 15. Inferencia bayesiana: esperanza, varianza, mediana, moda, intervalos de credibilidad y función de pérdida

![foto 15](../fotos/15-261210-WA0073.jpg)

$$f(\theta | \underline{y}) = 7527.968 \frac{\theta^5 \exp\{-9.29 \theta\}}{1 + \theta^2} \quad ; \quad \theta > 0$$

$$E[\theta | \underline{y}] = \int_0^\infty \theta f(\theta | \underline{y}) d\theta = 0.5905763$$

$$E[\theta^2 | \underline{y}] = \int_0^\infty \theta^2 f(\theta | \underline{y}) d\theta = 0.4052861$$

$$V[\theta | \underline{y}] = 0.4052861 - (0.5905763)^2 = 0.05650573$$

OBSV
$$\int_0^{\theta^*} f(\theta | \underline{y}) d\theta = q \quad \text{ent} \quad \int_0^{\theta^*} f(\theta | \underline{y}) d\theta - q = 0$$

$$\text{Mediana}[\theta | \underline{y}] = 0.5590197$$

$$\text{Moda}[\theta | \underline{y}] = 0.4957732$$

5.
*(Gráfico de la densidad posterior indicando probabilidad central del $0.92$, colas de $0.04$ y cuantiles $q_1(0.04)$, $q_2(0.96)$)*

$$P(0.2469338 \leq \theta \leq 1.064617 | \underline{y}) = 0.92$$

6.
$$l(a, y) = \int_0^\infty \frac{(\theta - a)^2}{\theta} f(\theta | \underline{y}) d\theta$$

$$\hat{\theta} = 0.495$$

### 16. Ejemplo 23: Inferencia bayesiana para el tiempo de respuesta con modelo exponencial

![foto 16](../fotos/16-261211-WA0015.jpg)

Ejemplo 23.

$y = \text{tiempo de respuesta (segundos) de un servidor}$

$\text{Dist. fund.} \quad y | \theta \sim E(\theta)$

$f(y | \theta) = \theta \exp\{-\theta y\}$

$\underline{y} = (y_1, y_2, \dots, y_n)$

$\text{F. V.} \quad L(\theta | \underline{y}) = \theta^n \exp \left\{ -\theta \sum_{i=1}^n y_i \right\}$

$\text{Dist. a priori:} \quad f(\theta) = \frac{2}{\pi(1+\theta^2)}, \quad \theta > 0$

$\text{Dist. posterior}$

$f(\theta | \underline{y}) \propto L(\theta | \underline{y}) f(\theta)$

$\propto \frac{\theta^n \exp \left\{ -\theta \sum_{i=1}^n y_i \right\}}{1 + \theta^2}$

$f(\theta | \underline{y}) = k \frac{\theta^n \exp \left\{ -\theta \sum_{i=1}^n y_i \right\}}{1 + \theta^2}$

$\int_0^\infty k \frac{\theta^n \exp \left\{ -\theta \sum_{i=1}^n y_i \right\}}{1 + \theta^2} d\theta = 1$

$f(\theta | \underline{y}) = 75.279469 \frac{\theta^n \exp \left\{ -\theta \sum_{i=1}^n y_i \right\}}{1 + \theta^2}, \quad \theta > 0$

### 17. Estimación puntual y descriptiva a posteriori (esperanza, varianza, mediana y moda)

![foto 17](../fotos/17-261211-WA0029.jpg)

2. $E[\theta | \underline{y}] = \int_{0}^{\infty} \theta \cdot f(\theta | \underline{y}) d\theta = 0.5905763 \text{ segundos}$

$V[\theta | \underline{y}] = E[\theta^2 | \underline{y}] - \left(E[\theta | \underline{y}]\right)^2$

$= \int_{0}^{\infty} \theta^2 \cdot f(\theta | \underline{y}) d\theta - (0.5905763)^2 = 0.05650573 \text{ (segundos)}^2$

1. $\int_{\theta=0}^{\theta_0} \frac{7527.968 \cdot \theta^5 \exp(-9.29 \theta)}{1 + \theta^2} d\theta - 0.5 = 0 \quad\quad f(x) = 0$

$\text{Mediana}[\theta | \underline{y}] = 0.5590202 \text{ segundos}$

$\text{Moda}[\theta | \underline{y}] = 0.4957732 \text{ segundos}$

### 18. Ejemplo 23: Intervalo de credibilidad y riesgo posterior (función de pérdida)

![foto 18](../fotos/18-261211-WA0013.jpg)

Ejemplo 23.

4. $\Pr(q_4 \le \theta \le q_{96} | \underline{y}) = 0.92$

$\Pr(0.2469338 \le \theta \le 1.064617 | \underline{y}) = 0.92$

5. 
$\rho(a, \underline{y}) = \int_{0}^{\infty} l(\theta, a) f(\theta | \underline{y}) d\theta$

$a = \hat{\theta} = 0.495 \text{ segundos}$

$\rho(a, \underline{y}) = \int_{0}^{\infty} \frac{(\theta - a)^2}{\theta} (7527.968) \frac{\theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} d\theta$

$= 7527.968 \int_{0}^{\infty} \frac{(\theta - a)^2}{\theta} \frac{\theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} d\theta$

### 19. Ejemplo 23: Función de pérdida y riesgo posterior

![foto 19](../fotos/19-261211-WA0022.jpg)

Ejemplo 23

$P(q_1 = \theta \le q_{\alpha} \mid y) = 0.92$

$P(0.2469138 \le \theta \le 1.064613 \mid y) = 0.92$

$\rho(a, y) = \int_{0}^{\infty} l(\theta, a) f(\theta \mid y) d\theta$

$\rho(a, y) = \int_{0}^{\infty} \frac{(\theta - a)^2}{\theta} (25.27968) \theta^8 \exp\{-10\theta\} d\theta$

Código en R (pantalla):

```R
from = 0, to = 2, 
p(0, length(a))
1:length(a)
and <- function(theta)
meta <- a[i])^2)
<- integrate(...)
rho, type = 'l'
in(rho)
_min(rho)
```

### 20. Cálculo numérico del estimador Bayesiano y función de pérdida en R

![foto 20](../fotos/20-261211-WA0023.jpg)

```R
a <- seq(from = 0, to = 2, by = 0.001)
rho <- rep(0, length(a))
for (i in 1:length(a)){
    integrand <- function(theta) {
        (((theta - a[i])^2)/theta)^k * (theta^n * exp(-theta * suma.y)) / (1 + theta^2)
    }
    rho[i] <- integrate(integrand, lower = 0, upper = Inf)$value
}

plot(a, rho, type = 'l')

which.min(rho)
a[which.min(rho)]
```

Consola:
```R
> rho[i] <- integrate(integrand, lower = 0, upper = Inf)$value
+ }
> plot(a, rho, type = 'l')
> which.min(rho)
[1] 496
> a[which.min(rho)]
[1] 0.495
```

### 21. Estimación puntual a posteriori (esperanza, varianza, mediana y moda)

![foto 21](../fotos/21-261211-WA0025.jpg)

2. $E[\theta | \underline{y}] = \int_{0}^{\infty} \theta \cdot f(\theta | \underline{y}) d\theta = 0.5905763 \text{ segundos}$

$V[\theta | \underline{y}] = E[\theta^2 | \underline{y}] - (E[\theta | \underline{y}])^2$

$\quad\quad\quad= \int_{0}^{\infty} \theta^2 \cdot f(\theta | \underline{y}) d\theta - (0.5905763)^2 = 0.05650573 \text{ segundos}^2$

3. $\int_{0}^{\theta = \theta_0} \frac{7527.968 \, \theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} d\theta - 0.5 = 0$

$f(x) = 0$

$\text{Mediana}[\theta | \underline{y}] = 0.5590202 \text{ segundos}$

$\text{Moda}[\theta | \underline{y}] = 0.4957732 \text{ segundos}$

### 22. Minimización numérica de la función de pérdida esperada en R

![foto 22](../fotos/22-261211-WA0026.jpg)

```r
a <- seq(from = 0, to = 2, by = 0.001)
rho <- rep(0, length(a))
for (i in 1:length(a)){
   integrand <- function(theta) {
     (((theta - a[i])^2)/theta)*k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
   }
   rho[i] <- integrate(integrand, lower = 0, upper = Inf)$value
}

plot(a, rho, type = 'l')

which.min(rho)
a[which.min(rho)]
```

Salida en consola:
```r
> plot(a, rho, type = 'l')
> which.min(rho)
[1] 496
```

Pizarra:
$P(\theta_L \le \theta \le \theta_U \mid y) = 0.92$

$\rho(a) = \int_0^\infty L(a, \theta) f(\theta \mid y) d\theta$

$\rho(a) = \int_0^\infty \frac{(\theta - a)^2}{\theta} k \theta^n e^{-\theta \sum y} (1 + \theta^2)^{-1} d\theta$

## Ejemplo 24: reacción a un antibiótico

### 23. Ejemplo 24: Estimación Monte Carlo y muestreo de rechazo para proporción

![foto 23](../fotos/23-261203-WA0253.jpg)

Ejemplo 24: $y = \text{tipo de reacción}$

$y = \begin{cases} 0 & \text{positiva} \\ 1 & \text{negativa} \end{cases}$

$\text{Dist. fam.: } y|\theta \sim B(\theta)$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_{16}), \quad \sum_{i=1}^{16} y_i = 7$

$\text{Dist. a priori: } \theta \sim \text{Be}(\alpha = 2, \beta = 4)$

$\text{Dist. posterior: } \theta|\underline{y} \sim \text{Be}(\alpha_{16} = 9, \beta_{16} = 13)$

$\text{Se desea estimar: } h(\theta) = \log \theta$

$\text{El estimador de Monte Carlo:}$
$\hat{h(\theta)} = \bar{h} = -0.930016$

---
**Muestreo de rechazo:**
(Gráfico que muestra las funciones $2g(\theta)$, $1.5 g(\theta)$, $g(\theta)$ y $f(\theta|y)$ en función de $\theta$).

## Ejemplo 25: incendios

### 24. Ejemplo 25: Modelo Poisson con distribución a priori y estimación por Monte Carlo

![foto 24](../fotos/24-261210-WA0053.jpg)

Ejemplo 25:
$y = \text{número de incendios semanales}$

$\text{Dist. fund.} : y \mid \theta \sim P(\theta)$
$f(y \mid \theta) = \frac{\theta^y \exp\{-\theta\}}{y!}, \quad y = 0, 1, 2, \dots$
$\underline{y} = (y_1, y_2, \dots, y_5), \quad \sum_{i=1}^5 y_i = 2$

$\text{Dist. a priori} : \theta \sim R(\varsigma=2)$
$f(\theta) = \frac{\theta}{2^2} \exp\left\{-\frac{\theta^2}{8}\right\}, \quad \theta > 0$

1. $\text{Dist. posterior.}$
$f(\theta \mid \underline{y}) \propto \theta^{\sum_{i=1}^5 y_i} \exp\{-n\theta\} \cdot \theta \exp\left\{-\frac{\theta^2}{8}\right\}$

$f(\theta \mid \underline{y}) = k \theta^3 \exp\left\{-5\theta - \frac{\theta^2}{8}\right\}, \quad \theta > 0$

2. $h(\theta) = \sqrt{\theta}$

$\text{Estimar } h(\theta) \text{ usando el Método de Monte Carlo}$

$\hat{h}(\theta) = 0.8461398$

$f(\theta \mid \underline{y}) = 114.5456 \, \theta^3 \exp\left\{-5\theta - \frac{\theta^2}{8}\right\}, \quad \theta > 0$

### 25. Ejemplo 25: Modelo Poisson y distribución a priori Rayleigh

![foto 25](../fotos/25-261210-WA0054.jpg)

Ejemplo 25:
$y =$ número de incendios semanales

Dist. fnd: $y|\theta \sim P(\theta)$

$$f(y|\theta) = \frac{\theta^y \exp\{-\theta\}}{y!}, \quad y = 0, 1, 2, \dots$$

$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_5), \quad \sum_{i=1}^5 y_i = 2$

Dist. a priori: $\theta \sim R(\alpha=2)$

$$f(\theta) = \frac{\theta}{2^2} \exp\left\{-\frac{\theta^2}{8}\right\}, \quad \theta > 0$$

1. Dist. posterior.

$$f(\theta|\underline{y}) \propto \theta^{\sum_{i=1}^5 y_i} \exp\{-n\theta\} \cdot \theta \exp\left\{-\frac{\theta^2}{8}\right\}$$

$$f(\theta|\underline{y}) = k \theta^3 \exp\left\{-5\theta - \frac{\theta^2}{8}\right\}, \quad \theta > 0$$

$$f(\theta|\underline{y}) = 114.5456 \theta^3 \exp\left\{-5\theta - \frac{\theta^2}{8}\right\}, \quad \theta > 0$$

## Práctica 6

### 26. Problema 6: Inferencia para N con distribución uniforme discreta y priori geométrica

![foto 26](../fotos/26-261210-WA0010.jpg)

PD6:
P1: $y = \text{Número observado del telefónico}$

a. 
- Dist. cond: $y | N \sim \text{UD}(N)$
  $f(y|N) = \frac{1}{N}, \quad y = 1, 2, 3, \dots, N$

- Dist. a priori: $N \sim G(0.01)$
  $f(N) = 0.01 (0.99)^{N-1}, \quad N = 1, 2, 3, \dots$

- Dist. post: $f(N|y) \propto \frac{(0.99)^N}{N}, \quad N \ge y$
  $f(N|y=203) = k \frac{(0.99)^N}{N}$
  $N = 203, 204, 205, \dots$
  $k = \left( \sum_{N=203}^{\infty} \frac{(0.99)^N}{N} \right)^{-1} = 21.46929$

$f(N|y=203) = 21.46929 \frac{(0.99)^N}{N}, \quad N = 203, 204, 205, \dots$

b. 
$E[N|y=203] = 279.0885$

$V[N|y=203] = 6394.336$

c. 
$\text{Mediana}[N|y=203] = 254$

$\text{Moda}[N|y=203] = 203$

### 27. P.2: Inferencia y función de pérdida por valor absoluto para un modelo con parámetro N

![foto 27](../fotos/27-261210-WA0011.jpg)

P.2: $y = \text{número de errores observados al } 80\% \text{ de ejecución del programa de software}$

a. $\text{Dist. fund: } y/N \sim \text{UD}(N), \quad f(y|N) = \frac{1}{N+1}, \quad y = 0, 1, 2, \dots, N, \quad y \le N$

$\text{Dist. a priori: } N \sim \text{BN}(\alpha=8, \beta=2)$

$\text{Dist. posterior: } f(N|y) \propto \frac{1}{N+1} \cdot \binom{N+7}{7} \cdot \left(\frac{1}{3}\right)^N$

$= \frac{1}{N+1} \cdot \frac{(N+7)!}{N! \, 7!} \cdot \frac{1}{3^N}$

$f(N|y=5) = k \cdot \frac{(N+7)!}{(N+1)!} \cdot \frac{1}{3^N}, \quad N \ge 5$

$\text{OBSV: } f(N|y=5) = k^* \frac{(N+7)(N+6)(N+5)(N+4)(N+3)(N+2)}{3^N}$

b. $\underline{\text{Función pérdida valor absoluto}}$:

$\hat{N} = \text{Mediana}[N|y=5] = 6$

### 28. Problema 3 - Distribución condicional binomial con $N$ Poisson a priori

![foto 28](../fotos/28-261210-WA0005.jpg)

P.3: $y =$ Número de transacciones fallidas ocurridas hasta el mediodía.

$$\text{Dist. cond:} \quad y | N \sim \text{BI}(N, 0.4) \quad ; \quad y = 0, 1, 2, \dots, N \quad (\text{con } y \le N)$$

$$\text{Dist. a priori:} \quad N \sim \mathcal{P}(\lambda = 3) \quad ; \quad N = 0, 1, 2, \dots$$

a. $f(N | y) \propto \binom{N}{y} (0.4)^y (0.6)^{N-y} \cdot \frac{3^N}{N!}$

$= \frac{N!}{(N-y)! y!} (0.6)^N (0.6)^{-y} \cdot \frac{3^N}{N!}$

$= k \cdot \frac{(1.8)^N}{(N-y)!}$

$f(N | y=2) = k \cdot \frac{(1.8)^N}{(N-2)!} \quad ; \quad N \ge 2$

TAREA: 3 personas

### 29. Problema 4: Modelo Gamma con parámetro de forma desconocido

![foto 29](../fotos/29-261203-WA0249.jpg)

P.4. $y = \text{tiempo de respuesta (segundos) de un microservicio crítico.}$

a. Dist. fund: $y|\theta \sim G(\theta, \beta=0.5)$

$$f(y|\theta) = \frac{(0.5)^\theta}{\Gamma(\theta)} y^{\theta-1} \exp\{-0.5y\}$$

$$\llcorner \ \underline{y} = (y_1, y_2, \dots, y_n)$$

F.V.: $L(\theta|\underline{y}) \propto \frac{(0.5)^{n\theta}}{[\Gamma(\theta)]^n} \left[ \prod_{i=1}^n y_i \right]^{\theta-1}$

Dist. a priori: $\theta \sim W(\alpha=2, \beta=3)$

$$f(\theta) \propto \theta^{2-1} \exp\left\{-\left(\frac{\theta}{3}\right)^2\right\}$$

Dist. posterior:

$$f(\theta|\underline{y}) = k \frac{(0.5)^{n\theta}}{[\Gamma(\theta)]^n} \left[ \prod_{i=1}^n y_i \right]^{\theta-1} \theta \exp\left\{-\left(\frac{\theta}{3}\right)^2\right\} \quad, \theta > 0$$

### 30. Problema 5: Modelo normal con varianza conocida y priori Cauchy

![foto 30](../fotos/30-261210-WA0019.jpg)

P.5: $y = \text{resistencia a la compresión (MPa) de un nuevo tipo de concreto}$, $-\infty < y < \infty$, $-\infty < \theta < \infty$

Dist. fred: $y|\theta \sim N(\theta, \sigma^2=4)$, $-\infty < y < \infty$
$\underline{y} = (y_1, y_2, \dots, y_n)$

F.V.: $L(\theta|\underline{y}) \propto \exp\left\{-\frac{1}{8} \sum_{i=1}^n (y_i - \theta)^2\right\}$

$\sum_{i=1}^n (y_i - \theta)^2 = \sum_{i=1}^n (y_i^2 - 2\theta y_i + \theta^2) = \sum_{i=1}^n y_i^2 - 2\theta \sum_{i=1}^n y_i + n\theta^2$

$\sum_{i=1}^n (y_i - \theta)^2 = \sum_{i=1}^n (y_i^2 - 2\theta y_i + \theta^2)$

$L(\theta|\underline{y}) \propto \exp\left\{-\frac{1}{8} (n\theta^2 - 2\theta \sum_{i=1}^n y_i)\right\}$

$\propto \exp\left\{-\frac{n}{8} (\theta^2 - 2\theta \bar{y})\right\}$

$L(\theta|\underline{y}) \propto \exp\left\{-\frac{n}{8} (\theta - \bar{y})^2\right\}$

Dist. a priori: $\theta \sim C(0, 1)$

$f(\theta) \propto \frac{1}{1 + \theta^2} \quad , \quad -\infty < \theta < \infty$
