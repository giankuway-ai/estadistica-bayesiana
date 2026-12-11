# Inferencia bayesiana: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Teoría de decisión

### 1. Teoría de decisión bayesiana y cálculo de riesgo esperado

![foto 1](fotos/01-261203-WA0218.jpg)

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

![foto 2](fotos/02-261203-WA0267.jpg)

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

## Pruebas de hipótesis (Ejemplo 20)

### 3. Pruebas de hipótesis y factor de Bayes (Ejemplo 20)

![foto 3](fotos/03-261203-WA0268.jpg)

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

### 4. Ejercicio P4: Modelo normal con varianza conocida, distribución a priori normal y predictiva posterior

![foto 4](fotos/04-261203-WA0150.jpg)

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

### 5. Problema 15: Modelo uniparamétrico con distribución fundante y priori Gamma Inversa

![foto 5](fotos/05-261210-WA0003.jpg)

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

### 6. Pregunta 7: Modelo normal con varianza desconocida, distribución a priori, posterior y predictiva (longitud de tornillos)

![foto 6](fotos/06-261210-WA0015.jpg)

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

## Exámenes

### 7. Examen - Estimación y funciones de pérdida (gamma inversa)

![foto 7](fotos/07-260615-WA0098.jpg)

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

### 8. Pregunta 2 de examen sobre clasificación de pacientes y teoría de decisión

![foto 8](fotos/08-260615-WA0099.jpg)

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

### 9. Examen final - Regresión lineal bayesiana y estimador por función de pérdida lineal (Preguntas 4 y 5)

![foto 9](fotos/09-260615-WA0100.jpg)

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

### 10. Ejercicio 3: Prueba de hipótesis, factor de Bayes y función de pérdida (modelo Beta-Binomial) y Ejercicio 4

![foto 10](fotos/10-260615-WA0101.jpg)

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

### 11. Ejercicio sobre riesgo de Bayes y decisión en perforación petrolera

![foto 11](fotos/11-260615-WA0106.jpg)

b. Mostrar las operaciones necesarias para calcular el riesgo de Bayes. Presentar la distribución marginal. 2.0 ptos.

$$RB(d) = 3.89189189 (0.2775) + 4.68613139 (0.3425) + 4.65789474 (0.38)$$

$$RB(d) = 1.635 + 1.605 + 1.77$$

$$= 5.01$$

4. Un empresario petrolero debe decidir cómo financiar la perforación de un pozo cuyo costo es 100000 dólares. El empresario tiene tres opciones disponibles: financiar la perforación con recursos propios (reteniendo todas las ganancias), aceptar 70000 dólares de inversionistas y pagarles el 50% de todas las utilidades y aceptar 120000 dólares de inversionistas y pagarles el 90% de las ganancias. Las ganancias serán $3\theta$ dólares, donde $\theta$ es el número de barriles de petróleo. De experiencia pasada se sabe que $\theta = 0$ con probabilidad $0.9$, y para $\theta > 0$ se tiene la función de densidad:

$$f(\theta) = \frac{0.1}{300000} \exp\left\{ - \frac{\theta}{30000} \right\}$$

Una prueba geológica es ejecutada para evaluar la presencia de petróleo en el área dada. La prueba indica el tipo de estructura geológica, $y_1, y_2$ o $y_3$, que está presente en el área. Se sabe que:

$$f(y|\theta) = \begin{cases} 0.8 \exp\left\{ - \frac{\theta}{100000} \right\} & y = y_1 \\ 0.2 & y = y_2 \\ 0.8 \left( 1 - \exp\left\{ - \frac{\theta}{100000} \right\} \right) & y = y_3 \end{cases}$$

Hallar la distribución posterior y la función pérdida. 4.0 ptos.

### 12. Pregunta de simulación en R y teoría de decisión bayesiana con pérdida

![foto 12](fotos/12-260615-WA0107.jpg)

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
