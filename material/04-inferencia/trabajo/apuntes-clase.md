# Inferencia bayesiana: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Teoría de decisión (Ejemplo 18)

### 1. Teoría de decisión bayesiana y cálculo de riesgo esperado

![foto 1](../fotos/01-261203-WA0218.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

PD4:

PI:

$$p(a, y)$$

| | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $\theta_1$ | 22.58075 | 8.065 | 12.7737 |
| $\theta_2$ | 5.8062 | 40.644 | 29.3430 |
| | $a_2$ | $a_1$ | $a_1$ |

Regla de Bayes:

| $y$ | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $d(y)$ | $a_2$ | $a_1$ | $a_1$ |

b. $\mathbb{E}R(d) = 5.8062(0.403) + 8.065(0.186) + 12.7737(0.411) = 10.74$ [ilegible]

---

$f(y|\theta)$

| |
|---|
| $\theta_1$ |
| $\theta_2$ |

a. Dist. posterior

$f(y, \theta) = f(y|\theta)f(\theta)$

| |
|---|
| $\theta_1$ |
| $\theta_2$ |

$f(y)$

$f(\theta|y)$

| |
|---|
| $\theta_1$ |
| $\theta_2$ |

### 2. Pregunta 3: Teoría de decisión, regla de Bayes y riesgo de Bayes

![foto 2](../fotos/02-261203-WA0267.jpg)

$\underline{\text{P3}}$:

$\theta_1 = \text{óptimo}$   $y_1 = \text{normal}$   $a_1 = \text{implementar}$  
$\theta_2 = \text{degradado}$   $y_2 = \text{restringido}$   $a_2 = \text{no implementar}$  
$\theta_3 = \text{crítico}$   $y_3 = \text{bloqueado}$  

| $l(a,y)$ | $y_1$ | $y_2$ | $y_3$ |
| :---: | :---: | :---: | :---: |
| $a_1$ | 9 | 10.5 | 10.5 |
| $a_2$ | 16 | 23 | 31 |
| | $a_1$ | $a_1$ | $a_1$ |

Regla de Bayes:

| $y$ | $y_1$ | $y_2$ | $y_3$ |
| :---: | :---: | :---: | :---: |
| $d(y)$ | $a_1$ | $a_1$ | $a_1$ |

Riesgo de Bayes:

$$R(d) = 9.9 \text{ soles}$$

### 3. Ejemplo de distribución posterior y regla de decisión

![foto 3](../fotos/03-261210-WA0036.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

En la pizarra se muestra un ejemplo numérico de inferencia bayesiana con espacios discretos para $\theta$ y $y$.

### 1. Verosimilitud $f(y|\theta)$

| $f(y|\theta)$ | $y_1 = \text{Baja}$ | $y_2 = \text{Media}$ | $y_3 = \text{Alta}$ |
| :---: | :---: | :---: | :---: |
| $\theta_1$ | $0.13$ | $0.20$ | $0.67$ |
| $\theta_2$ | $0.52$ | $0.18$ | $0.30$ |

---

### 2. Distribución conjunta $f(y, \theta) = f(y|\theta) f(\theta)$ y marginal $f(y)$

$\text{Dist. posterior: } f(\theta|y) \propto f(y|\theta)f(\theta)$

| $f(y, \theta) = f(y|\theta)f(\theta)$ | $y_1$ | $y_2$ | $y_3$ |
| :---: | :---: | :---: | :---: |
| $\theta_1$ | $0.039$ | $0.06$ | $0.201$ |
| $\theta_2$ | $0.364$ | $0.126$ | $0.21$ |
| **$f(y)$** | **$0.403$** | **$0.186$** | **$0.411$** |

---

### 3. Distribución posterior $f(\theta|y)$

| $f(\theta|y)$ | $y_1$ | $y_2$ | $y_3$ |
| :---: | :---: | :---: | :---: |
| $\theta_1$ | $0.09677$ | $0.3226$ | $0.48905$ |
| $\theta_2$ | $0.90323$ | $0.6774$ | $0.51095$ |

---

### Proyector (Pantalla)
Se visualiza una presentación con el título:
> Regla de d[ecisión]
> - [ilegible]
> - [ilegible]
> - [ilegible]
> - [ilegible]

### 4. Teoría de decisiones y función de pérdida esperada

![foto 4](../fotos/04-261210-WA0056.jpg)

Cuadro de distribución a posteriori $f(\theta|y)$:

| $f(\theta|y)$ | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
| :---: | :---: | :---: | :---: | :---: |
| $\theta_1$ | $0.8536$ | $0.7258$ | $0.5575$ | $0.30$ |
| $\theta_2$ | $0.1464$ | $0.2742$ | $0.4425$ | $0.70$ |

Fórmula de pérdida esperada:
$$p(a, y) = \sum_{\theta} L(\theta, a) f(\theta|y)$$

Cálculos detallados:

$$p(a_1, y_1) = \sum_{\theta} L(\theta, a_1) f(\theta|y_1) = L(\theta_1, a_1) f(\theta_1|y_1) + L(\theta_2, a_1) f(\theta_2|y_1)$$
$$= 8 \cdot (0.8536) = 6.8288 \text{ soles}$$

$$p(a_2, y_1) = \sum_{\theta} L(\theta, a_2) f(\theta|y_1) = L(\theta_1, a_2) f(\theta_1|y_1) + L(\theta_2, a_2) f(\theta_2|y_1)$$
$$= 20 \cdot (0.1464) = 2.928 \text{ soles}$$

$$p(a_1, y_2) = \sum_{\theta} L(\theta, a_1) f(\theta|y_2) = L(\theta_1, a_1) f(\theta_1|y_2) + L(\theta_2, a_1) f(\theta_2|y_2)$$
$$= 8 \cdot (0.7258) = 5.8064 \text{ soles}$$

$$p(a_2, y_2) = L(\theta_1, a_2) f(\theta_1|y_2) + L(\theta_2, a_2) f(\theta_2|y_2)$$
$$= 20 \cdot (0.2742) = 5.484 \text{ soles}$$

$$p(a_1, y_3) = L(\theta_1, a_1) f(\theta_1|y_3) + L(\theta_2, a_1) f(\theta_2|y_3)$$
$$= 8 \cdot (0.5575) = 4.46 \text{ soles}$$

$$p(a_2, y_3) = L(\theta_1, a_2) f(\theta_1|y_3) + L(\theta_2, a_2) f(\theta_2|y_3)$$
$$= 20 \cdot (0.4425) = 8.85 \text{ soles}$$

$$p(a_1, y_4) = L(\theta_1, a_1) f(\theta_1|y_4) + L(\theta_2, a_1) f(\theta_2|y_4)$$
$$= 8 \cdot (0.30) = 2.4 \text{ soles}$$

$$p(a_2, y_4) = L(\theta_1, a_2) f(\theta_1|y_4) + L(\theta_2, a_2) f(\theta_2|y_4)$$
$$= 20 \cdot (0.70) = 14 \text{ soles}$$

Regla de Bayes

Cuadro resumen de decisiones $p(a, y)$:

| $p(a, y)$ | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
| :---: | :---: | :---: | :---: | :---: |
| $a_1$ | $6.8288$ | $5.8064$ | $4.46$ | $2.4$ |
| $a_2$ | $2.928$ | $5.484$ | $8.85$ | $14$ |
| Decisión | $a_2$ | $a_2$ | $a_1$ | $a_1$ |

### 5. Inferencia y decisión bayesiana: Ejemplo 18

![foto 5](../fotos/05-261210-WA0039.jpg)

Ejemplo 18:

Estados de la naturaleza:
$$\theta_1 = \text{Inmune}$$
$$\theta_2 = \text{Vulnerable}$$

Conjunto de acciones:
$$A = \begin{cases} a_1 = \text{Vacunar} \\ a_2 = \text{No vacunar} \end{cases}$$

Función pérdida:

| $L(\theta, a)$ | $\theta_1$ | $\theta_2$ |
| :---: | :---: | :---: |
| $a_1$ | $8$ | $0$ |
| $a_2$ | $0$ | $20$ |

$$f(y|\theta)$$

| | $y_1 = \text{Insiq.}$ | $y_2 = \text{Suave}$ | $y_3 = \text{Moderada}$ | $y_4 = \text{Fuerte}$ |
| :---: | :---: | :---: | :---: | :---: |
| $\theta_1$ | $0.35$ | $0.30$ | $0.21$ | $0.14$ |
| $\theta_2$ | $0.09$ | $0.17$ | $0.25$ | $0.49$ |

Dist. a priori: 
$$f(\theta) = \begin{cases} 0.60 & \text{si } \theta = \theta_1 \\ 0.40 & \text{si } \theta = \theta_2 \\ 0 & \text{en otro caso} \end{cases}$$

1. Dist. posterior: $f(\theta|y) \propto f(y|\theta)f(\theta)$

$$f(y|\theta)f(\theta)$$

| | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
| :---: | :---: | :---: | :---: | :---: |
| $\theta_1$ | $0.21$ | $0.18$ | $0.126$ | $0.084$ |
| $\theta_2$ | $0.036$ | $0.068$ | $0.1$ | $0.196$ |
| $f(y)$ | $0.246$ | $0.248$ | $0.226$ | $0.280$ |

### 6. Ejemplo 18: Regla de decisión de Bayes y cálculo del riesgo de Bayes

![foto 6](../fotos/06-261210-WA0040.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Ejemplo 18:

| $y$ | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
|---|---|---|---|---|
| $d(y)$ | $a_2$ | $a_2$ | $a_1$ | $a_1$ |

Regla de decisión de Bayes

3.

$RB(d) = \sum_{y} \rho(d(y), y) f(y)$

$= \rho(d(y_1), y_1) f(y_1) + \dots + \rho(d(y_4), y_4) f(y_4)$

$= 2.928(0.246) + 5.484(0.248) + 4.46(0.226) + 2.4(0.280)$

$RB(d) = 3.76028 \text{ soles}$

Tablas auxiliares:

| $f(y|\theta)$ | |
|---|---|
| $\theta_1$ | [ilegible] |
| $\theta_2$ | [ilegible] |

| $f(y|\theta)$ | |
|---|---|
| $\theta_1$ | [ilegible] |
| $\theta_2$ | [ilegible] |

| $f(y)$ | $0.246$ | $0.248$ | $0.226$ | $0.280$ |
|---|---|---|---|---|

### 7. Pérdidas esperadas posteriores y teoría de decisión

![foto 7](../fotos/07-261210-WA0081.jpg)

Pérdidas esperadas posteriores

$$\rho(a \mid y) = \sum_{\theta} L(\theta, a) f(\theta \mid y)$$

$$L(\theta_2, a_1) = 25$$

$$L(\theta_1, a_2) = 60$$

| $\sum_{\theta} L(\theta, a) f(\theta \mid y)$ | $a_1$ | $a_2$ |
| :--- | :--- | :--- |
| **$y_1$** | $L(\theta_1, a_1)f(\theta_1 \mid y_1) + L(\theta_2, a_1)f(\theta_2 \mid y_1) = 25 \times 0.090323 = 2.258075$ | $L(\theta_1, a_2)f(\theta_1 \mid y_1) + L(\theta_2, a_2)f(\theta_2 \mid y_1) = 60 \times 0.04677 = 5.8062$ |
| **$y_2$** | $25 \times 0.3226 = 8.065$ | $60 \times 0.6774 = 40.644$ |
| **$y_3$** | $25 \times 0.51095 = 12.77375$ | $60 \times 0.48905 = 29.3430$ |

## Ejemplo 19

### 8. Ejemplo 19: Distribución posterior con modelo exponencial y a priori exponencial

![foto 8](../fotos/08-261210-WA0062.jpg)

Ejemplo 19

Dist. fundamental: $y =$ resultado obtenido al someter el material a una prueba.

$$f(y|\theta) = \exp\{-y + \theta\} \quad, y > \theta$$

Dist. a priori: $\theta \sim E(1)$

$$f(\theta) = \exp\{-\theta\} \quad, \theta > 0$$

Dist. posterior: 

$$f(\theta|y) \propto f(y|\theta) f(\theta)$$

$$\propto \exp\{-y+\theta\} \exp\{-\theta\}$$

$$\propto \exp\{-y\}$$

$$f(\theta|y) \propto 1 \quad, 0 < \theta < y \quad \text{ent. } \theta|y \sim U(0, y)$$

## Estimación puntual y funciones de pérdida

### 9. Inferencia puntual y función pérdida cuadrática

![foto 9](../fotos/09-261210-WA0071.jpg)

Se clasifica la etapa de la enfermedad del paciente como crítica.

**Estimación puntual:**

1. **Función pérdida cuadrática:** $L(\theta, a) = (\theta - a)^2$

$$\rho(a, y) = \int_{\Theta} L(\theta, a) f(\theta|y) d\theta = \int_{\Theta} (\theta - a)^2 f(\theta|y) d\theta$$

$$\frac{d\rho(a, y)}{da} = \frac{d}{da} \int_{\Theta} (\theta - a)^2 f(\theta|y) d\theta = 0$$

$$\int_{\Theta} \frac{d}{da} [(\theta - a)^2 f(\theta|y)] d\theta = 0$$

$$\int_{\Theta} -2(\theta - a) f(\theta|y) d\theta = 0$$

$$-2 \underbrace{\int_{\Theta} \theta f(\theta|y) d\theta}_{E[\theta|y]} + 2a \underbrace{\int_{\Theta} f(\theta|y) d\theta}_{1} = 0$$

$$2a = 2 E[\theta|y]$$

$$a = E[\theta|y]$$

El estimador para $\theta$ cuando la función pérdida es cuadrática:

$$a = \hat{\theta} = E[\theta|y]$$

*(En la pantalla superior se observa parcialmente:)*
$$\text{Teorema: El estimador para } \theta \text{ bajo la función } L(\theta, a) \text{ es la media de la distribución posterior}$$

### 10. Función de pérdida por valor absoluto y derivación de la mediana a posteriori

![foto 10](../fotos/10-261210-WA0066.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Función pérdida valor absoluto: $L(\theta, a) = |\theta - a|$

$$
L(\theta, a) = \begin{cases} 
\theta - a & \text{si } \theta - a > 0 \implies \theta > a \\ 
a - \theta & \text{si } \theta - a < 0 \implies \theta < a 
\end{cases}
$$

$$p(a, y) = \int_\Theta L(\theta, a) f(\theta|y) d\theta = \int_\Theta |\theta - a| f(\theta|y) d\theta$$

$$p(a, y) = \int_{\theta \ge a} (\theta - a) f(\theta|y) d\theta + \int_{\theta < a} (a - \theta) f(\theta|y) d\theta$$

$$\frac{d p(a, y)}{da} = \int_{\theta \ge a} \frac{d}{da} [(\theta - a) f(\theta|y)] d\theta + \int_{\theta < a} \frac{d}{da} [(a - \theta) f(\theta|y)] d\theta = 0$$

$$-\int_{\theta \ge a} f(\theta|y) d\theta + \int_{\theta < a} f(\theta|y) d\theta = 0$$

$$-(1 - F_{\theta|y}(a)) + F_{\theta|y}(a) = 0$$

$$-1 + F_{\theta|y}(a) + F_{\theta|y}(a) = 0$$

$$2 F_{\theta|y}(a) = 1$$

$$F_{\theta|y}(a) = 0.5$$

ent. $a = \text{Med}[\theta|y]$

---
*Código en pantalla (R):*
```r
3 * [ilegible]
pgamma(200, 2, 0. [ilegible])
2 * pgamma(400, 2, 0. [ilegible])
6/11
qgamma(0.5, 6, 11)
```

### 11. Función pérdida 0-1 y estimador por moda a posteriori

![foto 11](../fotos/11-261210-WA0064.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

## Función pérdida 0-1

$$L(\theta, a) = \begin{cases} 0 & \text{si } |a-\theta| \le \epsilon \\ 1 & \text{si } |a-\theta| > \epsilon \end{cases}$$

$$P(a, y) = 0 \cdot \Pr(|a-\theta| \le \epsilon \mid y) + 1 \cdot \Pr(|a-\theta| > \epsilon \mid y)$$

$$= 1 - \Pr(|a-\theta| \le \epsilon \mid y)$$

$$= 1 - \Pr(-\epsilon \le a-\theta \le \epsilon \mid y)$$

$$= 1 - \Pr(-\epsilon \le \theta-a \le \epsilon \mid y)$$

$$P(a, y) = 1 - \Pr(a-\epsilon \le \theta \le a+\epsilon \mid y)$$

$$a = \hat{\theta} = \text{Moda}[\theta \mid y]$$

---

*(En la pantalla lateral derecha se visualiza)*:
- Archivo PDF: `Inferencia_Bayesiana.pdf` (Página 13 / 17)
- **Ejemplo 20**: [ilegible]
  - Suponga [ilegible] una ciudac[ilegible]
  - Se decide [ilegible]
  - Suponga [ilegible] muestra d[ilegible]
  - Hallar la [ilegible] de incendic[ilegible], valor [ilegible]

## Intervalos de credibilidad (Ejemplo 20)

### 12. Intervalos de credibilidad central y HPD (Ejemplo 20)

![foto 12](../fotos/12-261210-WA0048.jpg)

Intervalos de credibilidad

$f(\theta|y)$

"central"

$0.02$
$0.96$
$0.02$
$q_1$
$q_2$
$\theta$

$f(\theta|y)$

"máxima densidad posterior" (hpd)

$0.96$
$q_1$
$q_2$
$\theta$

Ejemplo 20:
$y = \text{número de incendios semanales}$

Dist. fnd: $y|\theta \sim P(\theta)$
$\underline{y} = (y_1, y_2, \dots, y_{10}) \quad \sum_{i=1}^{10} y_i = 4$

Dist. a priori: $\theta \sim G(\alpha = 2, \beta = 1)$

Dist. posterior: $\theta|\underline{y} \sim G(\alpha_{10} = 6, \beta_{10} = 11)$

Intervalo de credibilidad central posterior al 98%
$\Pr(0.1622986 \le \theta \le 1.19168 | \underline{y}) = 0.98$

Intervalo de máxima densidad posterior al 98%
$\Pr(0.1262341 \le \theta \le 1.1174434 | \underline{y}) = 0.98$

### 13. Ejemplo 20 - Modelo Poisson con distribución a priori Gamma y función de pérdida cuadrática

![foto 13](../fotos/13-261210-WA0059.jpg)

Ejemplo 20 $\quad y = \text{número de incendios semanales ocurridos en una ciudad.}$

Dist. fnd $\quad y | \theta \sim \mathcal{P}(\theta)$
$\lfloor n = 10 \quad \sum_{i=1}^{10} y_i = 4 \quad \underline{y} = (y_1, y_2, \dots, y_{10})$

Dist. a priori $\quad \theta \sim G(\alpha = 2, \beta = 1)$

Dist. posterior $\quad \theta | \underline{y} \sim G(\alpha_{10} = 6, \beta_{10} = 11)$

Función pérdida cuadrática: $\quad a = \hat{\theta} = \mathbb{E}[\theta | \underline{y}] = \frac{\alpha_{10}}{\beta_{10}} = \frac{6}{11} = 0.5454545$

### 14. Ejemplo 20: Inferencia con funciones de pérdida cuadrática, valor absoluto y 0-1 (modelo Poisson-Gamma)

![foto 14](../fotos/14-261210-WA0063.jpg)

Ejemplo 20. $y = $ número de incendios semanales ocurridos en una ciudad (tasa).

Dist. fund.: $y \mid \theta \sim \text{P}(\theta)$, $n = 10$, $\sum_{i=1}^{10} y_i = 4$, $\underline{y} = (y_1, y_2, \dots, y_{10})$

Dist. a priori: $\theta \sim \text{G}(\alpha = 2, \beta = 1)$

Dist. posterior: $\theta \mid \underline{y} \sim \text{G}(\alpha_{10} = 6, \beta_{10} = 11)$

1. Función pérdida cuadrática: $a = \hat{\theta} = \mathbb{E}[\theta \mid \underline{y}] = \frac{\alpha_{10}}{\beta_{10}} = \frac{6}{11} = 0.5454545$

2. Función pérdida valor absoluto: $a = \hat{\theta} = \text{Med}[\theta \mid \underline{y}] = 0.5154692$

3. Función pérdida 0-1: $a = \hat{\theta} = \text{Moda}[\theta \mid \underline{y}] = \frac{\alpha_{10}-1}{\beta_{10}} = \frac{5}{11} = 0.454545$

## Pruebas de hipótesis (Ejemplo 20)

### 15. Pruebas de hipótesis y factor de Bayes (Ejemplo 20)

![foto 15](../fotos/15-261203-WA0268.jpg)

Pruebas de hipótesis:

$$H_0: \theta \in \Omega_0$$
$$H_1: \theta \in \Omega_1$$

$$\frac{\pi_1}{\pi_0}: \text{odds a priori}$$

$$\frac{\alpha_1}{\alpha_0}: \text{odds posterior}$$

$$B = \frac{\text{odds posterior}}{\text{odds a priori}}$$

Ejemplo 20: ¿$\theta < 1$?

$$H_0: \theta \ge 1$$
$$H_1: \theta < 1$$

$$\text{odds a priori} = 0.3591409 \quad [\text{A favor de } H_0]$$

$$\text{odds posterior} = 25.65258 \quad [\text{A favor de } H_1]$$

Factor de Bayes:

$$B = 71.42763$$

La muestra proporciona evidencia muy fuerte a favor de $H_1$.

## Práctica 4

### 16. Ejercicio P4: Modelo normal con varianza conocida, distribución a priori normal y predictiva posterior

![foto 16](../fotos/16-261203-WA0150.jpg)

P4

a) $y = \text{Peso de las bolsas de arroz (gramos)}$

$\text{Dist. fmd:} \quad y \mid \theta \sim N(\theta, \sigma^2 = 10^2)$  
$\hookrightarrow n = 10, \quad \underline{y} = (y_1, y_2, \dots, y_{10})$

$\text{Dist. a priori:} \quad \theta \sim N(\mu_0 = 1000, \tau_0^2 = 10^2)$

$\text{Dist. posterior:} \quad \theta \mid \underline{y} \sim N(\mu_{10} = 1006.182, \tau_{10}^2 = 9.090909)$

b) $\Pr(\theta < 1008 \mid \underline{y}) = 0.7267532$

c) $\tilde{y} = \sum_{i=1}^5 \tilde{y}_i \quad \text{Dist. pred. posterior: } \tilde{y} \mid \underline{y} \sim N(5\mu_{10}, 25\tau_{10}^2 + 5(100))$

$\Pr\left(\frac{1}{5} \sum_{i=1}^5 \tilde{y}_i > 1005 \mid \underline{y}\right) = \Pr\left(\sum_{i=1}^5 \tilde{y}_i > 5025 \mid \underline{y}\right) = 1 - \Pr(\tilde{y} \le 5025 \mid \underline{y})$

$= 0.5867197$

### 17. Problema 15: Modelo uniparamétrico con distribución fundante y priori Gamma Inversa

![foto 17](../fotos/17-261210-WA0003.jpg)

P15. $y = \text{tiempo de respuesta de un microservicio crítico (segundos)}$

Dist. fund: 
$$f(y|\theta) \propto \theta^{-\frac{1}{2}} \exp\left\{-\frac{y^2}{2\theta}\right\}$$
$$\underline{y} = (y_1, y_2, \dots, y_n)$$

F.V.: 
$$L(\theta|\underline{y}) \propto \theta^{-\frac{n}{2}} \exp\left\{-\frac{\sum_{i=1}^n y_i^2}{2\theta}\right\}$$

Dist. apriori: 
$$\theta \sim GI(\alpha, \beta)$$
$$f(\theta) \propto \theta^{-(\alpha+1)} \exp\left\{-\frac{\beta}{\theta}\right\}$$

Dist. posterior: 
$$\theta|\underline{y} \sim GI\left(\alpha_n = \alpha + \frac{n}{2}, \beta_n = \beta + \sum_{i=1}^n y_i^2\right)$$

$$\theta|\underline{y} \sim GI(\alpha_5 = 5.5, \beta_5 = 27.2514)$$

c. hpd al 90% para $\theta$
$$\Pr(1.743203 \le \theta \le 8.170592 | \underline{y}) = 0.9$$

d. 
$$H_0: \theta \le 2$$
$$H_1: 2 < \theta \le 4$$

### 18. Pregunta 7: Modelo normal con varianza desconocida, distribución a priori, posterior y predictiva (longitud de tornillos)

![foto 18](../fotos/18-261210-WA0015.jpg)

P.7: $y = \text{longitud de los tornillos (cm)}$

a. 
$\text{Dist. fund:} \quad y \mid \sigma^2 \sim N(\theta = 5, \sigma^2) \quad [\text{Caso } 2]$

$\hookrightarrow n = 12 \quad \underline{y} = (y_1, y_2, \dots, y_{12})$

$\text{Dist. a priori:} \quad \sigma^2 \sim \chi^2_{ie}(\nu_0 = 2, \sigma_0^2 = 0.065)$

$\text{Dist. posterior:} \quad \sigma^2 \mid \underline{y} \sim \chi^2_{ie}(\nu_{12} = 14, \sigma_{12}^2 = 0.009463857)$

$\Pr(\sigma^2 \le 0.1^2 \mid \underline{y}) = 0.5069865$

b. 
$\tilde{y} = \tilde{y}_* \quad \text{Dist. predict. post:} \quad \tilde{y} \mid \underline{y} \sim \mathcal{T}_{\nu_{12}}(\theta = 5, \sigma_{12}^2)$

$\Pr(\tilde{y} > 5.05 \mid \underline{y}) = 1 - \Pr(\tilde{y} \le 5.05 \mid \underline{y}) = 0.3076454$

### 19. Práctica Dirigida 4, Pregunta 1: Teoría de decisión bayesiana, función de pérdida y pérdidas esperadas posteriores

![foto 19](../fotos/19-261210-WA0072.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

**PD4 P1**

**Estados de la naturaleza:**
$\theta_1 = \text{Supera el ECA}$
$\theta_2 = \text{No supera el ECA}$

**Dist. a priori:**
$f(\theta) = \begin{cases} 0.30 & \text{si } \theta = \theta_1 \\ 0.70 & \text{si } \theta = \theta_2 \\ 0 & \text{de otro modo} \end{cases}$

**Acciones:**
$a_1 = \text{Invertir en una campaña de sensibilización}$
$a_2 = \text{No invertir en una campaña}$

**Función pérdida $L(\theta, a)$:**
| $L(\theta, a)$ | $\theta_1$ | $\theta_2$ |
| --- | --- | --- |
| $a_1$ | 0 | 25 |
| $a_2$ | 60 | 0 |

---

**Distribución de probabilidad $f(y|\theta)$:**
| $f(y|\theta)$ | $y_1 = \text{Baja}$ | $y_2 = \text{Media}$ | $y_3 = \text{Alta}$ |
| --- | --- | --- | --- |
| $\theta_1$ | 0.13 | 0.20 | 0.67 |
| $\theta_2$ | 0.52 | 0.18 | 0.30 |

**a. Dist. posterior:** $f(\theta|y) \propto f(y|\theta)f(\theta)$

$f(y, \theta) = f(y|\theta)f(\theta)$

| $f(y, \theta)$ | $y_1$ | $y_2$ | $y_3$ |
| --- | --- | --- | --- |
| $\theta_1$ | 0.039 | 0.06 | 0.201 |
| $\theta_2$ | 0.364 | 0.126 | 0.21 |
| $f(y)$ | 0.403 | 0.186 | 0.411 |

| $f(\theta|y)$ | $y_1$ | $y_2$ | $y_3$ |
| --- | --- | --- | --- |
| $\theta_1$ | 0.09677 | 0.01116 | 0.48905 |
| $\theta_2$ | 0.90323 | 0.98884 | 0.51095 |

---

**Enunciado en proyección (Cuarta Práctica Dirigida de Estadística Bayesiana):**

1. Suponga que el ministro del Ambiente está interesado en realizar [ilegible] en los distritos de Lima que poseen una concentración de Polvo [ilegible] que supere el estándar de calidad ambiental (ECA). Para ello se mide este parámetro y se evalúo una estación de cada distrito [ilegible] herramienta haya asignado un nivel de concentración a un distrito [ilegible] de calidad ambiental (ECA), se muestran a continuación:

| Evaluación | Baja | Media | Alta |
| --- | --- | --- | --- |
| Supera el ECA | 0.13 | 0.20 | 0.67 |
| No supera el ECA | 0.52 | 0.18 | 0.30 |

Se sabe que la pérdida por invertir en una campaña de [ilegible] el ECA es 25 soles y que la pérdida por no invertir en una campaña [ilegible] el ECA es 60 soles. Por otro lado, el 30% de distritos superan el ECA.

a. Hallar las pérdidas esperadas posteriores y la regla de decisión [ilegible] concentración es baja e invertir cuando la concentración es [ilegible].
b. Calcular el riesgo de Bayes. **Respuesta:** 10.74

### 20. Teoría de la decisión y riesgo posterior, PD4 P4

![foto 20](../fotos/20-261210-WA0057.jpg)

PD4

P4: Dist. fundamental: $y = \text{concentración de linfocitos por microlitro}$
$$y|\theta \sim E(\theta)$$

Dist a priori: $\theta \sim G(\alpha = 1, \beta = 0.004)$

Dist posterior: $\theta|y \sim G(\alpha + 1, \beta + y)$
$$\theta|y = 0.005 \sim G(2, 0.009)$$

| $L(\theta, a)$ | $a_1$ | $a_2$ | $a_3$ |
| :--- | :---: | :---: | :---: |
| $\theta_1$ | 0 | 1 | 2 |
| $\theta_2$ | 1 | 0 | 2 |
| $\theta_3$ | 3 | 2 | 0 |

$a_1 = \text{Etapa clasificada como crítica}$  
$a_2 = '' \quad '' \quad '' \text{moderada}$  
$a_3 = '' \quad '' \quad '' \text{inicial}$  

$\theta_1 = \text{Etapa crítica: } [\theta \le 200]$  
$\theta_2 = '' \quad \text{moderada} \quad [200 < \theta \le 400]$  
$\theta_3 = '' \quad \text{inicial.} \quad [\theta > 400]$  

$$\rho(a_1, y=0.005) = \int_{\theta=200}^{400} 1 \cdot f(\theta|y=0.005)d\theta + \int_{\theta=400}^{\infty} 3 \cdot f(\theta|y=0.005)d\theta$$

$$= P_r(200 \le \theta \le 400 | y = 0.005)$$
$$+ 3 \cdot P_r(\theta > 400 | y = 0.005)$$

$$= 0.7142151 \text{ soles } \checkmark$$

### 21. Ejercicio 2 de teoría de decisión bayesiana (función de pérdida y pérdida esperada)

![foto 21](../fotos/21-261210-WA0058.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

2. $\text{Dist. posterior: } \theta | y = 4 \sim U(0, 4)$
$f(\theta | y = 4) = \frac{1}{4}, \quad 0 < \theta < 4$

$a_1 = \text{Clasificar el material como tipo A}$
$a_2 = \text{"} \quad \text{"} \quad \text{"} \quad \text{"} \quad \text{"} \quad B$
$a_3 = \text{"} \quad \text{"} \quad \text{"} \quad \text{"} \quad \text{"} \quad C$

$\theta_1 = \text{Material tipo A. } [0 < \theta \le 1]$
$\theta_2 = \text{"} \quad \text{"} \quad B. \quad [1 < \theta \le 2]$
$\theta_3 = \text{"} \quad \text{"} \quad C. \quad [\theta > 2]$

$L(\theta, a)$ table:

| $L(\theta, a)$ | $a_1$ | $a_2$ | $a_3$ |
| :--- | :---: | :---: | :---: |
| $\theta_1$ | 0 | 2 | 4 |
| $\theta_2$ | 1 | 0 | 1 |
| $\theta_3$ | 2 | 1 | 0 |

$\rho(a_1, y = 4) = \int_{\theta=0}^{4} l(\theta, a_1) f(\theta | y = 4) d\theta$

$= \int_{\theta=0}^{1} 0 \cdot f(\theta | y = 4) d\theta + \int_{\theta=1}^{2} 1 \cdot f(\theta | y = 4) d\theta + \int_{\theta=2}^{4} 2 \cdot f(\theta | y = 4) d\theta$

$= \int_{\theta=1}^{2} \frac{1}{4} d\theta + \int_{\theta=2}^{4} 2 \frac{1}{4} d\theta = 1.25 \text{ soles}$

$\rho(a_2, y = 4) = 1.0 \text{ sol } \checkmark$

$\rho(a_3, y = 4) = 1.25 \text{ soles}$

$\text{El material se clasifica de tipo } B.$

---
*(Proyección en pantalla lateral)*
4. Un dispositivo ha sido [ilegible] correspondiente de la [ilegible] concentración de linfo [ilegible] parámetro $\theta$, además s[ilegible] catalogado en una eta[ilegible] mientras que si $\theta > 40$ [ilegible] soles) de una clasifica[ilegible] la siguiente tabla:
[ilegible]
Hallar la distribución [ilegible] clasificaría la etapa [ilegible] crítica.
5. En una fábrica de pa[ilegible]

## Exámenes

### 22. Examen - Estimación y funciones de pérdida (gamma inversa)

![foto 22](../fotos/22-260615-WA0098.jpg)

Universidad Nacional Agraria La Molina
Departamento de Estadística Informática
Ciclo 2025 - 1
Grupo H

1. Para obtener una medida de calidad particular se toman 5 observaciones independientes desde la distribución:
$$f(y|\theta) = \frac{y}{\theta}\exp\left\{-\frac{y^2}{2\theta}\right\} \propto \theta^{-1}\exp\left\{-\frac{y^2}{2\theta}\right\}$$

De experiencias pasadas se sabe que la distribución de $\theta$ es sesgada hacia la derecha cuya media y varianza son tres y nueve respectivamente. Suponga que se decide utilizar una distribución gamma inversa $(\alpha, \beta)$ para $\theta$.

a. Obtener la distribución posterior si las observaciones obtenidas en la muestra fueron: $1.31, 2.16, 1.82, 3.21$ y $2.81$. [3.0 ptos.]
- $L(\theta|y) \propto \theta^{-n}\exp\left\{-\frac{\sum y_i^2}{2\theta}\right\}$
- $f(\theta) \propto \theta^{-(\alpha+1)}\exp\left\{-\frac{\beta}{\theta}\right\}$
- $f(\theta|y) \propto \theta^{-n}\exp\left\{-\frac{\sum y_i^2}{2\theta}\right\} \cdot \theta^{-(\alpha+1)}\exp\left\{-\frac{\beta}{\theta}\right\}$
- $f(\theta|y) \propto \theta^{-(n+\alpha+1)}\exp\left\{-\frac{\sum y_i^2 / 2 + \beta}{\theta}\right\}$
- $\theta|y \sim \text{GI}(\alpha_n = \alpha + n; \beta_n = \frac{\sum y_i^2}{2} + \beta)$
- $\frac{\beta}{\alpha-1} = 3$
- $\frac{\beta^2}{(\alpha-1)^2(\alpha-2)} = 9 \rightarrow \alpha = 3 \,;\, \beta = 6$
- $n = 5, \quad \sum y_i^2 = 27.8943$
- $\theta|y \sim \text{GI}(\alpha_5 = 8 \,;\,\, \beta_5 = 19.94715)$

b. Hallar el estimador de $\theta$ para las funciones pérdida valor absoluto y $0-1$. Presentar los códigos usados en R. [1.0 pto.]
- Valor absoluto: $\text{mediana} = \text{qinvgamma}(0.5, 8, 19.94715) = 2.600926$
- $0-1$: $\text{moda} = \frac{\beta_5}{\alpha_5+1} = \frac{19.94715}{8+1} = 2.21635$

### 23. Pregunta 2 de examen sobre clasificación de pacientes y teoría de decisión

![foto 23](../fotos/23-260615-WA0099.jpg)

c. Obtener un intervalo de de máxima densidad posterior del $90\%$ para $\theta$. Presentar los códigos utilizados en la obtención de su respuesta. Sugerencia: Usar la función `qinvgamma(q = , alpha = , beta = )` dentro de la librería `extraDistr`. 1.0 pto.

$\text{library (Teaching Demos)}$
$\text{hpd(qinvgamma, alfa = } n\text{, beta = } n\text{, conf = 0.90)}$
$P(0.03585067 \le \theta \le 0.07369119) = 0.90$

2. Se desea clasificar a un paciente con insuficiencia renal en una de las tres etapas de la enfermedad según la tasa de filtración glomerular (TFG), medida por un dispositivo que introduce error en la medición. El valor observado del dispositivo tiene distribución $\text{normal}(\theta, \sigma^2 = 25)$, siendo $\theta$ la verdadera TFG cuya distribución es $\text{normal}(\mu_0 = 60, \tau_0^2 = 100)$. Cada etapa de la enfermedad se clasifica de la siguiente manera: etapa crítica: si $\theta < 40$, etapa moderada: si $40 \le \theta < 50$ y etapa inicial: si $\theta \ge 50$. La pérdida asociada a una clasificación incorrecta está dada en la siguiente tabla: 4.0 ptos.

| Verdadera Etapa | Etapa clasificada como | | |
| :--- | :---: | :---: | :---: |
| | Critica | Moderada | Inicial |
| Critica ($\theta < 40$) | 0 | 2 | 3 |
| Moderada ($40 \le \theta < 50$) | 1 | 0 | 1 |
| Inicial ($\theta \ge 50$) | 3 | 2 | 0 |

Se ha obtenido una lectura del dispositivo en un paciente obteniéndose $y = 40$. ¿Cómo clasificaría la etapa de la enfermedad del paciente?

$y \mid \theta \sim \text{Normal}(\theta, \sigma^2 = 25) \quad ; \quad \theta \sim \text{Normal}(\mu_0 = 60, \tau_0^2 = 100)$

$\theta \mid y \sim \text{Normal}(\mu_1 = 44, \tau_1^2 = 20)$

$p(a_1, y = 40) = 0 \cdot \int_{-\infty}^{40} f(\theta \mid y) d\theta + 1 \cdot \int_{40}^{50} f(\theta \mid y) d\theta + 3 \cdot \int_{50}^{+\infty} f(\theta \mid y) d\theta = 0.9941658$

$p(a_2, y = 40) = 2 \cdot \int_{-\infty}^{40} f(\theta \mid y) d\theta + 0 \cdot \int_{40}^{50} f(\theta \mid y) d\theta + 2 \cdot \int_{50}^{+\infty} f(\theta \mid y) d\theta = 0.5508059$

$p(a_3, y = 40) = 3 \cdot \int_{-\infty}^{40} f(\theta \mid y) d\theta + 1 \cdot \int_{40}^{50} f(\theta \mid y) d\theta + 0 \cdot \int_{50}^{+\infty} f(\theta \mid y) d\theta = 1.281237$

$\hat{c} = 0.7245971\ ?$

$\therefore \text{Se clasificaría al paciente como etapa moderada.}$

### 24. Examen final - Regresión lineal bayesiana y estimador por función de pérdida lineal (Preguntas 4 y 5)

![foto 24](../fotos/24-260615-WA0100.jpg)

a. Presentar el modelo de regresión lineal usando una muestra de tamaño 8000 a partir de la distribución posterior conjunta de $(\beta, \sigma^2)$ considerando una distribución a priori no informativa. Usar `set.seed(7543)`. **1.5 ptos.**

Por muestra de tamaño 8000

$$\text{Resistencia } y = -37.2975931 + 0.2087827 X_1 + 0.4967260 X_2 + 0.1284838 X_3 + 0.2576800 X_4$$
*(Fuerza, Potencia, Temperatura, Tiempo)*

b. Estimar la resistencia de un cable que fue sometido a 32 g de fuerza, 70 mW de potencia, $200^\circ\text{C}$ de temperatura y un tiempo 18 años. Usar `set.seed(8291)`. **1.5 ptos.**

---

5. Hallar el estimador para $\theta$ considerando la función pérdida definida por: **3.0 ptos.**

$$L(\theta, a) = \begin{cases} k_0(\theta - a) & \text{si } \theta \ge a \\ k_1(a - \theta) & \text{si } \theta < a \end{cases}$$

donde $k_0 > 0$ y $k_1 > 0$.

* $P(a, y) = \int_{-\infty}^{a} k_1(a - \theta) f(\theta|y) d\theta + \int_{a}^{+\infty} k_0(\theta - a) f(\theta|y) d\theta$

* $\frac{dP(a, y)}{da} = k_1 \int_{-\infty}^{a} f(\theta|y) d\theta - k_0 \int_{a}^{+\infty} f(\theta|y) d\theta = 0$

* $\to k_1 \int_{-\infty}^{a} f(\theta|y) d\theta = k_0 \int_{a}^{+\infty} f(\theta|y) d\theta$

* $k_1 \cdot F_{\theta|y}(a) = k_0 (1 - F_{\theta|y}(a))$

* $k_1 F_{\theta|y}(a) = k_0 - k_0 F_{\theta|y}(a)$

* $F_{\theta|y}(a) = \frac{k_0}{k_0 + k_1}$

* $a = \hat{\theta} = F_{\theta|y}^{-1}\left(\frac{k_0}{k_0 + k_1}\right)$

---

La Molina, 3 de julio del 2025  
4

### 25. Ejercicio 3: Prueba de hipótesis, factor de Bayes y función de pérdida (modelo Beta-Binomial) y Ejercicio 4

![foto 25](../fotos/25-260615-WA0101.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$$\frac{\alpha-1}{3\alpha-2} = \frac{4}{13}$$
$$3\alpha - 1 = 12\alpha - 8 \implies \alpha = 5$$
$$\frac{\alpha}{\alpha+\beta} = \frac{1}{3} \implies \beta = 2\alpha \implies \beta = 10$$

3. Se desea evaluar el efecto de un lubricante sobre el rendimiento de los automóviles. En una muestra aleatoria de veinte vehículos que usaron el lubricante, doce tuvieron un rendimiento por encima del promedio. Sea $\theta$ la proporción de vehículos que tienen un rendimiento por encima del promedio luego de usar el lubricante. Se asume que $\theta$ tiene distribución a priori conjugada con media $\frac{1}{3}$ y moda $\frac{4}{13}$. $n = 20$ ; $\sum y_i = 12$. $\theta \sim \text{Beta}(\alpha = 5, \beta = 10)$

a. El fabricante afirma que la proporción de vehículos que usaron su lubricante y tienen un rendimiento por encima del promedio es superior al 45%. Presentar las hipótesis, calcular el odds a priori, el odds posterior y el factor de Bayes. Interpretar el valor obtenido. **3.0 ptos.**

* $\theta|y \sim \text{Beta}(\alpha_n = \alpha + \sum y_i, \beta_n = \beta + n - \sum y_i)$
* $\theta|y \sim \text{Beta}(\alpha_{20} = 17, \beta_{20} = 18)$
* $H_0: \theta < 0.45$
* $H_1: \theta > 0.45$
* $\pi_0 = \text{pbeta}(0.45, 5, 10) = 0.004192455$ , $\pi_1 = 1 - \pi_0 = 0.9958075$
* $\text{odds a priori} = \frac{\alpha_1}{\alpha_0} = \frac{0.5321036}{0.4678964} = 1.1372225$
* $\text{odds posterior} = \frac{\pi_1}{\pi_0} = 255.5233$
* $\text{Factor de Bayes} = \frac{255.5233}{1.137225} = 208.8025$

Existe una fuerte evidencia para afirmar que la proporción de vehículos [ilegible] tienen un rendimiento superior al $45\%$ (Evidencia extrema).

b. Calcule el estimador para $\theta$ usando la función pérdida: **2.0 ptos.**
$$L(\theta, a) = \theta^{-4} + a(a - 2\theta)\theta^{-6}$$
$$p(a, y) = \int (\theta^{-4} + a(a - 2\theta) \theta^{-6}) \cdot \theta^{16}(1-\theta)^{17} d\theta$$
$$\frac{d p(a, y)}{da} = \int (2a - 2\theta) \theta^{16} (1-\theta)^{17} d\theta = 0 \implies 2a \int \theta^{16}(1-\theta)^{17} d\theta = 2 \int \theta^{17} (1-\theta)^{17} d\theta$$
$$\implies a \cdot \frac{\Gamma(17)\Gamma(18)}{\Gamma(29)} = \frac{\Gamma(18)\Gamma(18)}{\Gamma(30)} \implies a = \frac{11}{29} = 0.37931034$$

4. Se realizó un experimento para evaluar el impacto de las variables: fuerza (g), potencia (mW), temperatura (°C) y tiempo (años) sobre la resistencia de un cable (gm). Los datos se encuentran en el archivo ResistenciaCable. Presentar sus resultados usando todos los decimales obtenidos en su resolución.

### 26. Ejercicio sobre riesgo de Bayes y decisión en perforación petrolera

![foto 26](../fotos/26-260615-WA0106.jpg)

b. Mostrar las operaciones necesarias para calcular el riesgo de Bayes. Presentar la distribución marginal. 2.0 ptos.

$$RB(d) = 3.89189189 (0.2775) + 4.68613139 (0.3425) + 4.65789474 (0.38)$$

$$RB(d) = 1.635 + 1.605 + 1.77$$

$$= 5.01$$

4. Un empresario petrolero debe decidir cómo financiar la perforación de un pozo cuyo costo es 100000 dólares. El empresario tiene tres opciones disponibles: financiar la perforación con recursos propios (reteniendo todas las ganancias), aceptar 70000 dólares de inversionistas y pagarles el 50% de todas las utilidades y aceptar 120000 dólares de inversionistas y pagarles el 90% de las ganancias. Las ganancias serán $3\theta$ dólares, donde $\theta$ es el número de barriles de petróleo. De experiencia pasada se sabe que $\theta = 0$ con probabilidad $0.9$, y para $\theta > 0$ se tiene la función de densidad:

$$f(\theta) = \frac{0.1}{300000} \exp\left\{ - \frac{\theta}{30000} \right\}$$

Una prueba geológica es ejecutada para evaluar la presencia de petróleo en el área dada. La prueba indica el tipo de estructura geológica, $y_1, y_2$ o $y_3$, que está presente en el área. Se sabe que:

$$f(y|\theta) = \begin{cases} 0.8 \exp\left\{ - \frac{\theta}{100000} \right\} & y = y_1 \\ 0.2 & y = y_2 \\ 0.8 \left( 1 - \exp\left\{ - \frac{\theta}{100000} \right\} \right) & y = y_3 \end{cases}$$

Hallar la distribución posterior y la función pérdida. 4.0 ptos.

### 27. Pregunta de simulación en R y teoría de decisión bayesiana con pérdida

![foto 27](../fotos/27-260615-WA0107.jpg)

c. Usar un proceso de simulación sobre la distribución posterior con $5000$ números pseudoaleatorios y `set.seed(2763)` para calcular aproximadamente $\Pr\left(\frac{\theta_5}{1-\theta_5} > 0.28\right)$. Presentar los códigos utilizados en R. 1.5 ptos.

```R
library(LaplacesDemon)
RNGkind(Sample.Kind = "Rejection")
set.seed(2763)
theta <- rdirichlet(5000, alpha = c(alpha.post.1, alpha.post.2, alpha.post.3, alpha.post.4, alpha.post.5))
head(theta)
mean(theta[, 5] / (1 - theta[, 5]) > 0.28)
= 0.5708
```

3. Se realizó un estudio sobre el estado de desgaste de máquinas industriales en una planta de manufactura. Las probabilidades asociadas a la antigüedad de la máquina (en años) según su nivel de desgaste se presentan en la siguiente tabla:

| Desgaste | Antigüedad (años) | | |
|---|---|---|---|
| | Menos de 5 | De 5 a 10 | Más de 10 |
| Alto | 0.15 | 0.35 | 0.50 |
| Medio | 0.30 | 0.40 | 0.30 |
| Bajo | 0.45 | 0.25 | 0.30 |

Un ingeniero industrial debe decidir si realiza o no un mantenimiento preventivo a una máquina seleccionada al azar. Las pérdidas (en soles) asociadas a la decisión son:

| Desgaste | Realizar mantenimiento preventivo | |
|---|---|---|
| | No | Sí |
| Alto | 15 | 3 |
| Medio | 7 | 4 |
| Bajo | 0 | 10 |

Se sabe además que en la planta el $40\%$ de las máquinas tiene alto desgaste, el $35\%$ tiene desgaste medio y el resto tiene bajo desgaste.

a. Hallar la distribución posterior. Mostrar las operaciones necesarias para calcular las pérdidas esperadas posteriores. 3.0 ptos.

$a_1 = \text{No realizar mantenimiento}$
$a_2 = \text{Sí realizar mantenimiento}$

$\theta_1 = \text{Alto}$
$\theta_2 = \text{Medio}$
$\theta_3 = \text{Bajo}$

$$f(\theta) = \begin{cases} 0.4 & \text{si } \theta = \theta_1 \\ 0.35 & \text{si } \theta = \theta_2 \\ 0.25 & \text{si } \theta = \theta_3 \end{cases}$$

Como $\theta$ es discreto.

Para $f(\theta, y)$:
- $\theta_1: 0.15 \cdot 0.4 = 0.06$
- $\theta_2: 0.3 \cdot 0.35 = 0.105$
- $\theta_3: 0.45 \cdot 0.25 = 0.1125$

Tiene que sumar $1$ por lo que normalizamos.

$\theta_1: \frac{0.06}{0.6 + 0.105 + 0.1125} = \frac{0.06}{0.2775} = 0.21621622$
$\theta_2: \frac{0.105}{0.2775} = 0.37837838$
$\theta_3: \frac{0.1125}{0.2775} = 0.40540541$

Y así en todos los casos.

$f(\theta | y) \propto f(y | \theta) f(\theta)$

| $f(\theta | y)$ | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $\theta_1$ | 0.21621622 | 0.40875912 | 0.52631579 |
| $\theta_2$ | 0.37837838 | 0.40875912 | 0.27631579 |
| $\theta_3$ | 0.40540541 | 0.18248175 | 0.19736842 |

Sumas $1$ (Normalizado) con Excel.

| $f(y)$ | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| | 0.2775 | 0.3425 | 0.38 |

$$\rho(a, y) = \sum L(\theta, a) \cdot f(\theta | y)$$
Ejemplo: $\rho(a_1, y_1) = L(\theta_1, a_1) \cdot f(\theta_1 | y_1) + L(\theta_2, a_1) \cdot f(\theta_2 | y_1) + L(\theta_3, a_1) \cdot f(\theta_3 | y_1)$

$\rho(a_1, y_1) = 15 \cdot (0.21621622) + 7 \cdot (0.37837838) + 0 \cdot (0.40540541) = 5.89189189$

De esta manera armamos nuestro cuadro:

| | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $a_1$ | 5.89189189 | 8.99270873 | 9.62894737 |
| $a_2$ | 6.21621622 | 4.68613139 | 4.65789474 |
| | $a_1$ | $a_2$ | $a_2$ |

### 28. Pregunta de examen sobre probabilidad posterior en intervalo C y distribuciones de referencia (Rayleigh y Uniforme)

![foto 28](../fotos/28-261211-WA0008.jpg)

b. Probar que la probabilidad posterior de que $\theta$ se encuentre en el intervalo $C$, esta dada por:

$$(1 + y_{(1)} - y_{(n)})^{-1} \int_{C} I_A(\theta) d\theta$$

donde $y_{(1)} = \min\{y_i\}$, $y_{(n)} = \max\{y_i\}$, $A = \left(y_{(n)} - \frac{1}{2}, y_{(1)} + \frac{1}{2}\right)$ e $I$ es una función indicadora. 1.5 ptos

La Molina, 25 de junio del 2026

La distribución de Rayleigh con parámetro de escala $\sigma$:

$$f(\alpha) = \frac{\alpha}{\sigma^2} \exp\left\{-\frac{\alpha^2}{2\sigma^2}\right\} \quad \alpha > 0$$

La distribución uniforme con parámetros $\alpha$ y $\beta$:

$$f(y) = \frac{1}{\beta - \alpha} \quad \alpha \le y \le \beta$$

### 29. Examen - Prueba de hipótesis bayesiana y clasificación de riesgo de infección posoperatoria

![foto 29](../fotos/29-261211-WA0017.jpg)

b. La gerencia clasifica el desempeño del sistema automatizado en tres categorías: insuficiente si $\theta \le 50$, adecuado si $50 < \theta < 80$ y excepcional si $\theta \ge 80$. Presentar las hipótesis y el odds posterior para la prueba de hipótesis que compara un desempeño insuficiente versus un desempeño adecuado. ¿Cuál es su conclusión? $1.5\text{ ptos}$

$$H_0: \theta \le 50$$
$$H_1: 50 < \theta < 80$$

$$\alpha_0 = 0.03680263$$
$$\alpha_1 = 0.740311$$

$$\text{odds posterior} = 20.11571$$

2. Se desea clasificar el riesgo de infección posoperatoria de un paciente, según la probabilidad de infección por procedimiento $\theta$, en tres niveles: bajo ($\theta < 0.30$), moderado ($0.30 \le \theta < 0.50$) y alto ($\theta \ge 0.50$). No se conoce el valor de $\theta$, por lo que se realizan 10 pruebas sobre condiciones susceptibles a infección en cada paciente. Se considera que el número de resultados positivos obtenidos en estas pruebas tiene distribución $\text{binomial}(10, \theta)$ y que a priori $\theta$ tiene distribución $\text{beta}(5, 2)$. La pérdida asociada a una clasificación incorrecta se presenta a continuación:

| Verdadero Riesgo | Riesgo clasificado como: Bajo | Riesgo clasificado como: Moderado | Riesgo clasificado como: Alto |
| :--- | :---: | :---: | :---: |
| **Bajo** | 0 | 2 | 3 |
| **Moderado** | 1 | 0 | 1 |
| **Alto** | 3 | 4 | 0 |

a. Hallar la distribución posterior para un paciente que obtuvo cuatro resultados positivos en las diez pruebas realizadas. Presentar el procedimiento que justifica los resultados obtenidos. $2.5\text{ ptos}$

$$y = \text{número de resultados positivos obtenidos en las 10 pruebas.}$$

$$\text{Dist. fwd:} \quad y|\theta \sim B(\theta) \implies f(y|\theta) = \binom{n}{y} \theta^y (1-\theta)^{n-y}$$

$$\text{Dist. a priori:} \quad \theta \sim \text{BE}(\alpha, \beta) \implies f(\theta) \propto \theta^{\alpha-1} (1-\theta)^{\beta-1}$$

$$\text{Dist. post.} \quad f(\theta|y) \propto \theta^y (1-\theta)^{n-y} \theta^{\alpha-1} (1-\theta)^{\beta-1} = \theta^{y+\alpha-1} (1-\theta)^{n-y+\beta-1}$$

$$\theta|y \sim \text{BE}(\alpha_n = y+\alpha, \beta_n = n-y+\beta) \sim \text{BE}(\alpha_n = 9, \beta_n = 8)$$

### 30. Examen: Pérdidas esperadas posteriores y distribución posterior Poisson-Binomial (Pregunta 3)

![foto 30](../fotos/30-261211-WA0019.jpg)

b. ¿Cómo clasificaría al paciente de la pregunta anterior? Presentar las pérdidas esperadas posteriores y el procedimiento que justifica los resultados obtenidos. 1.5 ptos

$p(a_1, y=4) = 2.170707$

$p(a_2, y=4) = 2.444108$

$p(a_3, y=4) = 0.4531568$

El paciente se clasifica como de riesgo alto.

3. En una plataforma de comercio electrónico, el número total $N$ de transacciones fallidas que ocurren durante un día tiene, a priori, una distribución Poisson con parámetro $\lambda = 5$. El sistema de monitoreo solo registra las transacciones fallidas que ocurren durante el día. Sea $Y$ el número de transacciones fallidas observadas hasta ese momento. Se asume que $y|N$ tiene distribución binomial$(N, 0.6)$. Hallar la distribución posterior para $N$ considerando que el sistema de monitoreo registró, en un día, $y=3$ transacciones fallidas. Presentar el procedimiento que justifica los resultados obtenidos. 2.5 ptos

$y = \text{número de transacciones fallidas}$

Dist. fund.:
$y|N \sim \text{Bin}(N, 0.6)$

$f(y|N) = \binom{N}{y} 0.6^y (0.4)^{N-y} = \frac{N!}{y!(N-y)!} 0.6^y (0.4)^{N-y}$

$y \le N$

Dist. a priori:
$N \sim \mathcal{P}(\lambda)$

$f(N) = \frac{\exp\{-\lambda\} \lambda^N}{N!}$

$f(N) = \frac{5^N}{N!}$

Dist. posterior:
$f(N|y) \propto \frac{2^N}{(N-y)!}, \quad N \ge y$

$f(N|y=3) \propto \frac{2^N}{(N-3)!}, \quad N \ge 3$

$k = 59.11245$

$f(N|y=3) = 0.01691691 \frac{2^N}{(N-3)!}, \quad N \ge 3$

### 31. Problema de decisión y riesgo de Bayes en perforación petrolera

![foto 31](../fotos/31-261211-WA0021.jpg)

b. Mostrar las operaciones necesarias para calcular el riesgo de Bayes. Presentar la distribución marginal. 2.0 ptos.

$$RB(d) = 5.89189189 (0.2775) + 4.68613139 (0.3425) + 4.65789474 (0.38)$$

$$RB(d) = 1.635 + 1.605 + 1.77$$

$$= 5.01$$

4. Un empresario petrolero debe decidir cómo financiar la perforación de un pozo cuyo costo es 100000 dólares. El empresario tiene tres opciones disponibles: financiar la perforación con recursos propios (reteniendo todas las ganancias), aceptar 70000 dólares de inversionistas y pagarles el 50% de todas las utilidades y aceptar 120000 dólares de inversionistas y pagarles el 90% de las ganancias. Las ganancias serán $3\theta$ dólares, donde $\theta$ es el número de barriles de petróleo. De experiencia pasada se sabe que $\theta = 0$ con probabilidad $0.9$, y para $\theta > 0$ se tiene la función de densidad:

$$f(\theta) = \frac{0.1}{300000} \exp\left\{-\frac{\theta}{300000}\right\}$$

Una prueba geológica es ejecutada para evaluar la presencia de petróleo en el área dada. La prueba indica el tipo de estructura geológica, $y_1$, $y_2$ o $y_3$, que está presente en el área. Se sabe que:

$$f(y|\theta) = \begin{cases} 
0.8 \exp\left\{-\frac{\theta}{100000}\right\} & y = y_1 \\ 
0.2 & y = y_2 \\ 
0.8 \left(1 - \exp\left\{-\frac{\theta}{100000}\right\}\right) & y = y_3 
\end{cases}$$

Hallar la distribución posterior y la función pérdida. 4.0 ptos.

### 32. Inferencia bayesiana: intervalos de credibilidad y teoría de decisión con función de pérdida (modelo normal-normal)

![foto 32](../fotos/32-261211-WA0032.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

c. Obtener un intervalo de de máxima densidad posterior del 90% para $\theta$. Presentar los códigos utilizados en la obtención de su respuesta. Sugerencia: Usar la función $\text{qinvgamma}(q, \text{alpha}, \text{beta})$ dentro de la librería `extraDistr`. $1.0 \text{ pto.}$
- `library(TeachingDemos)`
- `hpd(qinvgamma, alpha, beta, conf = 0.90)`
$P(0.03505067 \le \theta \le 0.07369119) = 0.90$

2. Se desea clasificar a un paciente con insuficiencia renal en una de las tres etapas de la enfermedad según la tasa de filtración glomerular (TFG), medida por un dispositivo que introduce error en la medición. El valor observado del dispositivo tiene distribución $\text{normal}(\theta, \sigma^2 = 25)$, siendo $\theta$ la verdadera TFG cuya distribución es $\text{normal}(\mu_0 = 60, \tau_0^2 = 100)$. Cada etapa de la enfermedad se clasifica de la siguiente manera: etapa crítica: si $\theta < 40$, etapa moderada: si $40 \le \theta < 50$ y etapa inicial: si $\theta \ge 50$. La pérdida asociada a una clasificación incorrecta está dada en la siguiente tabla:

| Verdadera Etapa | Etapa clasificada como | | |
|---|---|---|---|
| | Critica | Moderada | Inicial |
| Critica ($\theta < 40$) | 0 | 2 | 3 |
| Moderada ($40 \le \theta < 50$) | 1 | 0 | 1 |
| Inicial ($\theta \ge 50$) | 3 | 2 | 0 |

Se ha obtenido una lectura del dispositivo en un paciente obteniéndose $y = 40$. ¿Cómo clasificaría la etapa de la enfermedad del paciente? $4.0 \text{ ptos.}$
- $y \mid \theta \sim \text{Normal}(\theta, \sigma^2 = 25) \quad ; \quad \theta \sim \text{Normal}(\mu_0 = 60, \tau_0^2 = 100)$
  $\theta \mid y \sim \text{Normal}(\mu_1 = 44, \tau_1^2 = 20)$
- $\rho(a_1, y=40) = 0 \cdot \int_{-\infty}^{40} f(\theta \mid y) d\theta + 1 \cdot \int_{40}^{50} f(\theta \mid y) d\theta + 3 \cdot \int_{50}^{+\infty} f(\theta \mid y) d\theta = 0.9941658$
- $\rho(a_2, y=40) = 2 \cdot \int_{-\infty}^{40} f(\theta \mid y) d\theta + 0 \cdot \int_{40}^{50} f(\theta \mid y) d\theta + 2 \cdot \int_{50}^{+\infty} f(\theta \mid y) d\theta = 0.5508059$
- $\rho(a_3, y=40) = 3 \cdot \int_{-\infty}^{40} f(\theta \mid y) d\theta + 1 \cdot \int_{40}^{50} f(\theta \mid y) d\theta + 0 \cdot \int_{50}^{+\infty} f(\theta \mid y) d\theta = 1.281237$

$\hat{c} = 0.7245971 \text{ [ilegible]}$

$\therefore \text{ Clasificaría al paciente como etapa moderada.}$

### 33. Factor de Bayes y función de pérdida (Pregunta 3)

![foto 33](../fotos/33-261211-WA0033.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$$\frac{\alpha-1}{3\alpha-1} = \frac{4}{13}$$
$$\quad 3\alpha = \alpha + \beta \quad \implies \beta = 2\alpha$$
$$\alpha = 5, \, \beta = 10$$

3. Se desea evaluar el efecto de un lubricante sobre el rendimiento de los automóviles. En una muestra aleatoria de veinte vehículos que usaron el lubricante, doce tuvieron un rendimiento por encima del promedio. Sea $\theta$ la proporción de vehículos que tienen un rendimiento por encima del promedio luego de usar el lubricante. Se asume que $\theta$ tiene distribución a priori conjugada con media $\frac{1}{3}$ y moda $\frac{4}{13}$. $n = 20 \quad ; \quad \sum y_i = 12 \quad \theta \sim \text{Beta}(\alpha=5, \beta=10)$

a. El fabricante afirma que la proporción de vehículos que usaron su lubricante y tienen un rendimiento por encima del promedio es superior al $45\%$. Presentar las hipótesis, calcular el *odds* a priori, el *odds* posterior y el factor de Bayes. Interpretar el valor obtenido. 3.0 ptos.
- $\theta \mid y \sim \text{Beta}(\alpha_n = \alpha + \sum y_i, \, \beta_n = \beta + n - \sum y_i)$
- $\theta \mid y \sim \text{Beta}(\alpha_{20} = 17, \, \beta_{20} = 18)$
- $H_0: \theta \le 0.45 \quad H_1: \theta > 0.45$
- $\alpha_0 = \text{pbeta}(0.45, 5, 10) \quad \alpha_1 = 1 - \alpha_0$
- $\text{odds a priori} = \frac{\alpha_1}{\alpha_0} = \frac{0.5321036}{0.4678964} = 1.132225$
- $\pi_0 = \text{pbeta}(0.45, 17, 18) = 0.004192455 \quad \pi_1 = 1 - \pi_0 = 0.9958075$
- $\text{odds posterior} = \frac{\pi_1}{\pi_0} = \frac{255.5237}{1} = 255.5237$
- $\text{Factor de Bayes} = \frac{255.5237}{1.132225} = 208.8025$

Existe una fuerte evidencia para afirmar que la proporción de vehículos y tienen un rendimiento superior al $45\%$ (Evidencia extrema).

b. Calcule el estimador para $\theta$ usando la función pérdida: 2.0 ptos.
$$L(\theta, a) = \theta^{-4} + a(a - 2\theta)\theta^{-6}$$
- $p(a, y) = \int (\theta^{-4} + a(a - 2\theta)\theta^{-6}) \cdot \theta^{16} (1-\theta)^{18} d\theta$
- $p(a, y) = \int [ilegible] + \int \theta^{12}(1-\theta)^{n} d\theta + \int (a^2 - 2\theta a)\theta^{10}(1-\theta)^{18} d\theta$
- $\frac{dP(a, y)}{da} = \int (2a - 2\theta) \theta^{10} (1-\theta)^{17} d\theta = 0 \implies 2a \int \theta^{10} (1-\theta)^{17} d\theta = 2 \int \theta^{11} (1-\theta)^{17} d\theta$
- $\to a \cdot \frac{\Gamma(11)\Gamma(18)}{\Gamma(29)} = \frac{\Gamma(12)\Gamma(18)}{\Gamma(30)} \implies a \cdot \frac{1}{\Gamma(29)} = \frac{11!}{29 \cdot \Gamma(29)}$
- $\to a = \frac{11}{29} = 0.37931034$

4. Se realizó un experimento para evaluar el impacto de las variables: fuerza (g), potencia (mW), temperatura (°C) y tiempo (años) sobre la resistencia de un cable (gm). Los datos se encuentran en el archivo `ResistenciaCable`. Presentar sus resultados usando todos los decimales obtenidos en su resolución.
