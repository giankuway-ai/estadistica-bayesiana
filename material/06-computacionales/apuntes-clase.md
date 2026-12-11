# Métodos computacionales: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Monte Carlo y rechazo

### 1. Método de Monte Carlo, estimación y simulación

![foto 1](fotos/01-261210-WA0014.jpg)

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

### 2. Cronograma y métodos computacionales (Monte Carlo y Muestreo de Rechazo)

![foto 2](fotos/02-261203-WA0254.jpg)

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

## Ejemplo 23: tiempo de respuesta

### 3. Ejemplo 23: modelo exponencial para el tiempo de respuesta de un servidor

![foto 3](fotos/03-260611-WA0030.jpg)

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

### 4. Ejemplo 23: Modelo exponencial para tiempo de respuesta de un servidor con distribución a priori

![foto 4](fotos/04-260615-WA0060.jpg)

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

### 5. Cálculo de esperanza y varianza posterior (Pregunta 2)

![foto 5](fotos/05-260611-WA0031.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

2. $E[\theta|\underline{y}] = \int_{\theta=0}^{\infty} \theta \cdot f(\theta|\underline{y}) d\theta = 0.5905763 \text{ segundos}$

$V[\theta|\underline{y}] = E[\theta^2|\underline{y}] - (E[\theta|\underline{y}])^2$

$= \int_{\theta=0}^{\infty} \theta^2 \cdot f(\theta|\underline{y}) d\theta - (0.5905763)^2 = 0.05650573 \text{ (segundos})^2$

3. [ilegible]

### 6. Cálculo de estimadores a posteriori (esperanza, varianza, mediana y moda, ejercicios 2 y 3)

![foto 6](fotos/06-260615-WA0061.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

2. $E[\theta|\underline{y}] = \int_{\theta=0}^{\infty} \theta \cdot f(\theta|\underline{y}) d\theta = 0.5905763 \text{ segundos}$

$V[\theta|\underline{y}] = E[\theta^2|\underline{y}] - \left(E[\theta|\underline{y}]\right)^2$

$= \int_{\theta=0}^{\infty} \theta^2 \cdot f(\theta|\underline{y}) d\theta - (0.5905763)^2 = 0.05650573 \text{ (segundos)}^2$

3. $\int_{\theta=0}^{\theta_0} 7527.968 \frac{\theta^5 \exp\{-9.29\theta\}}{[ilegible] + \theta^2} d\theta - 0.5 = 0$

$f(x) = 0$

$\text{Mediana}[\theta|\underline{y}] = 0.5590202 \text{ segundos}$

$\text{Moda}[\theta|\underline{y}] = 0.4957732 \text{ segundos}$

### 7. Intervalos de credibilidad y función de pérdida posterior (Ejemplo 23)

![foto 7](fotos/07-260615-WA0054.jpg)

Ejemplo 23 :

4. $\Pr(q_4 \le \theta \le q_{96} \mid \underline{y}) = 0.92$

$\Pr(0.2469338 \le \theta \le 1.064617 \mid \underline{y}) = 0.92$

5. 

$\rho(a, \underline{y}) = \int_{\theta=0}^{\infty} l(\theta, a) f(\theta \mid \underline{y}) d\theta \quad\quad a = \hat{\theta} = 0.495 \text{ segundos}$

$\rho(a, \underline{y}) = \int_{\theta=0}^{\infty} \left[ \frac{(\theta - a)^2}{\theta} \cdot \frac{(7527.968) \theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} \right] d\theta$

$= 7527.968 \int_{\theta=0}^{\infty} \frac{(\theta - a)^2}{\theta} \cdot \frac{\theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} d\theta = 7527.968 \int_{\theta=0}^{\infty} \frac{(\theta - a)^2 \theta^4 \exp\{-9.29\theta\}}{1 + \theta^2} d\theta$

### 8. Ejemplo 23: Intervalos de credibilidad y función de pérdida posterior esperada

![foto 8](fotos/08-260615-WA0062.jpg)

Ejemplo 23:

4. 
$$\Pr(q_4 \le \theta \le q_{96} \mid \underline{y}) = 0.92$$
$$\Pr(0.2469338 \le \theta \le 1.064617 \mid \underline{y}) = 0.92$$

5. 
$$\rho(a, \underline{y}) = \int_{\theta=0}^{\infty} l(\theta, a) f(\theta \mid \underline{y}) \, d\theta$$

$$\rho(a, \underline{y}) = \int_{\theta=0}^{\infty} \left( \frac{(\theta - a)^2}{\theta} \cdot \frac{(7527.968) \, \theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} \right) d\theta$$

$$= 7527.968 \int_{\theta=0}^{\infty} \frac{(\theta - a)^2}{\theta} \cdot \frac{\theta^5 \exp\{-9.29\theta\}}{1 + \theta^2} \, d\theta = 7527.968 \int_{\theta=0}^{\infty} \frac{(\theta - a)^2 \, \theta^4 \exp\{-9.29\theta\}}{1 + \theta^2} \, d\theta$$

*(Nota al margen derecho: $a = \hat{\theta} = 0.495 \text{ segundos}$)*

## Ejemplo 24: reacción a un antibiótico

### 9. Ejemplo 24: Estimación Monte Carlo y muestreo de rechazo para proporción

![foto 9](fotos/09-261203-WA0253.jpg)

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

## Práctica 6

### 10. Problema 6: Inferencia para N con distribución uniforme discreta y priori geométrica

![foto 10](fotos/10-261210-WA0010.jpg)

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

### 11. P.2: Inferencia y función de pérdida por valor absoluto para un modelo con parámetro N

![foto 11](fotos/11-261210-WA0011.jpg)

P.2: $y = \text{número de errores observados al } 80\% \text{ de ejecución del programa de software}$

a. $\text{Dist. fund: } y/N \sim \text{UD}(N), \quad f(y|N) = \frac{1}{N+1}, \quad y = 0, 1, 2, \dots, N, \quad y \le N$

$\text{Dist. a priori: } N \sim \text{BN}(\alpha=8, \beta=2)$

$\text{Dist. posterior: } f(N|y) \propto \frac{1}{N+1} \cdot \binom{N+7}{7} \cdot \left(\frac{1}{3}\right)^N$

$= \frac{1}{N+1} \cdot \frac{(N+7)!}{N! \, 7!} \cdot \frac{1}{3^N}$

$f(N|y=5) = k \cdot \frac{(N+7)!}{(N+1)!} \cdot \frac{1}{3^N}, \quad N \ge 5$

$\text{OBSV: } f(N|y=5) = k^* \frac{(N+7)(N+6)(N+5)(N+4)(N+3)(N+2)}{3^N}$

b. $\underline{\text{Función pérdida valor absoluto}}$:

$\hat{N} = \text{Mediana}[N|y=5] = 6$

### 12. Problema 3 - Distribución condicional binomial con $N$ Poisson a priori

![foto 12](fotos/12-261210-WA0005.jpg)

P.3: $y =$ Número de transacciones fallidas ocurridas hasta el mediodía.

$$\text{Dist. cond:} \quad y | N \sim \text{BI}(N, 0.4) \quad ; \quad y = 0, 1, 2, \dots, N \quad (\text{con } y \le N)$$

$$\text{Dist. a priori:} \quad N \sim \mathcal{P}(\lambda = 3) \quad ; \quad N = 0, 1, 2, \dots$$

a. $f(N | y) \propto \binom{N}{y} (0.4)^y (0.6)^{N-y} \cdot \frac{3^N}{N!}$

$= \frac{N!}{(N-y)! y!} (0.6)^N (0.6)^{-y} \cdot \frac{3^N}{N!}$

$= k \cdot \frac{(1.8)^N}{(N-y)!}$

$f(N | y=2) = k \cdot \frac{(1.8)^N}{(N-2)!} \quad ; \quad N \ge 2$

TAREA: 3 personas

### 13. Problema 4: Modelo Gamma con parámetro de forma desconocido

![foto 13](fotos/13-261203-WA0249.jpg)

P.4. $y = \text{tiempo de respuesta (segundos) de un microservicio crítico.}$

a. Dist. fund: $y|\theta \sim G(\theta, \beta=0.5)$

$$f(y|\theta) = \frac{(0.5)^\theta}{\Gamma(\theta)} y^{\theta-1} \exp\{-0.5y\}$$

$$\llcorner \ \underline{y} = (y_1, y_2, \dots, y_n)$$

F.V.: $L(\theta|\underline{y}) \propto \frac{(0.5)^{n\theta}}{[\Gamma(\theta)]^n} \left[ \prod_{i=1}^n y_i \right]^{\theta-1}$

Dist. a priori: $\theta \sim W(\alpha=2, \beta=3)$

$$f(\theta) \propto \theta^{2-1} \exp\left\{-\left(\frac{\theta}{3}\right)^2\right\}$$

Dist. posterior:

$$f(\theta|\underline{y}) = k \frac{(0.5)^{n\theta}}{[\Gamma(\theta)]^n} \left[ \prod_{i=1}^n y_i \right]^{\theta-1} \theta \exp\left\{-\left(\frac{\theta}{3}\right)^2\right\} \quad, \theta > 0$$

### 14. Problema 5: Modelo normal con varianza conocida y priori Cauchy

![foto 14](fotos/14-261210-WA0019.jpg)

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
