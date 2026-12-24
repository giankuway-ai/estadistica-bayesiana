# Introducción: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Teorema de Bayes (Ejemplo 1)

### 1. Teorema de Bayes y componentes de la distribución posterior

![foto 1](../fotos/01-261203-WA0139.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Teorema de Bayes:

$P(A|B) = \frac{P(B|A) P(A)}{P(B)}$

$f(\theta|y) = \frac{f(y|\theta) f(\theta)}{f(y)}$
↳ $f(\theta|y)$: distribución posterior

$f(y|\theta)$ Distrib. de muestreo / Distrib. fundamental

$f(\theta)$ Distrib. a priori

$f(y)$ Distrib. marginal. Distrib. predictiva a priori (constante para la dist. posterior)

1. $f(\theta|y) \propto f(y|\theta) f(\theta)$
$\hookrightarrow$ "es proporcional"

2. $f(y|\theta)$
$\underline{y} = (y_1, \dots, y_n)$
$L(\theta|y) = \prod f(y_i|\theta)$

$f(\theta|\underline{y}) \propto L(\theta|\underline{y}) f(\theta)$
$\hookrightarrow$ [ilegible]

Ejemplo 1
Dist. muestreo $y|\theta \sim \text{Ber}(\theta)$
Dist. a priori $\theta \sim \text{Beta}(\alpha, \beta)$
Verosimilitud $L(\theta|y) = \theta^{\sum y_i} (1-\theta)^{n - \sum y_i}$

### 2. Introducción a la estadística bayesiana y Teorema de Bayes

![foto 2](../fotos/02-261203-WA0138.jpg)

$$\Pr(A_1 | B_1) = \frac{(0.82)(0.60)}{(0.82)(0.60) + (0.18)(0.40)} = 0.8723$$

representación (dist. de prob) $\quad$ TEOREMA DE BAYES $\quad$ actualización (dist. de prob)

Dist. exponencial:
$$f(y | \theta) = \theta \exp\{-\theta y\}, \quad y > 0$$
$$\theta > 0$$

Estadística clásica: $\theta$ es una constante.

Estadística Bayesiana: $\theta$ es una v.a.

$$f(\theta | y) = \frac{f(y | \theta) f(\theta)}{f(y)} \leftarrow \text{cte}$$

TEOREMA DE BAYES
$$f(\theta | y) \propto f(y | \theta) f(\theta)$$

$$f(\theta) \longrightarrow \text{dist. a priori}$$
(conocimiento inicial antes de observar los datos)

$$+ \text{ datos} \longrightarrow \text{F.V.} \longrightarrow f(\theta | y) \text{ dist. a posteriori}$$
(conocimiento actualizado luego de observar los datos)

### 3. Introducción al Teorema de Bayes y distribución exponencial

![foto 3](../fotos/03-261203-WA0141.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$$Pr(A_1 | B_1) = \frac{(0.82)(0.60)}{(0.82)(0.60) + (0.18)(0.40)} = 0.8723$$

representación (dist. de prob.) $\rightarrow$ TEOREMA DE BAYES $\rightarrow$ actualización (dist. de prob.)

Dist. exponencial:

$$f(y | \theta) = \theta \exp\{-\theta y\}, \quad y > 0, \quad \theta > 0$$

Estadística clásica: $\theta$ es una constante.

Estadística Bayesiana: $\theta$ es una v.a.

$$f(\theta) \xrightarrow{\text{dist. a priori (conocimiento inicial antes de observar los datos)}} \text{datos} \xrightarrow{f(\theta | y) \text{ (conocimiento actualizado luego de observar los datos)}} [ilegible]$$

$$f(\theta | y) = \frac{f(y | \theta) f(\theta)}{f(y)}$$

TEOREMA DE BAYES

### 4. Teorema de Bayes - Ejemplo 1 (transmisión de señales)

![foto 4](../fotos/04-261203-WA0140.jpg)

Ejemplo 1:
$A_0 = \text{transmisor envía } 0$
$A_1 = \text{transmisor envía } 1$
$B_0 = \text{receptor recibe } 0$
$B_1 = \text{receptor recibe } 1$

$T \xrightarrow{?} R_1 \rightarrow R_2 \xrightarrow{1} R$

$$\begin{aligned}
\Pr(A_0) = 0.40 &\longrightarrow \Pr(B_0 \mid A_0) = 0.82 \\
&\longrightarrow \Pr(B_1 \mid A_0) = 0.18 \\
\Pr(A_1) = 0.60 &\longrightarrow \Pr(B_0 \mid A_1) = 0.18 \\
&\longrightarrow \Pr(B_1 \mid A_1) = 0.82
\end{aligned}$$

$$\Pr(A_1 \mid B_1) = \frac{\Pr(B_1 \mid A_1)\Pr(A_1)}{\Pr(B_1)}$$

$I_1 = \text{relevador } 1 \text{ invierte la señal.}$
$I_2 = \text{relevador } 2 \text{ invierte la señal.}$

$T \xrightarrow{0} R_1 \rightarrow R_2 \xrightarrow{1} R$

$$\begin{aligned}
\Pr(B_1 \mid A_0) &= \Pr(I_1 \cap I_2^c) + \Pr(I_1^c \cap I_2) \\
&= \Pr(I_1)\Pr(I_2^c) + \Pr(I_1^c)\Pr(I_2) \\
&= (0.1)(0.9) + (0.9)(0.1) = 0.18
\end{aligned}$$

### 5. Introducción al Teorema de Bayes y distribución a priori/posterior

![foto 5](../fotos/05-261211-WA0007.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$$\Pr(A|B_1) = \frac{(0.82)(0.60)}{(0.82)(0.60) + (0.18)(0.40)} = 0.8723$$

representación (dist. de prob.) 
[ TEOREMA BAYES ] 
actualización (dist. de prob.)

Dist. exponencial:

$$f(y|\theta) = \theta \exp\{-\theta y\} \quad \begin{aligned} y &> 0 \\ \theta &> 0 \end{aligned}$$

Estadística clásica: $\theta$ es una constante.

Estadística Bayesiana: $\theta$ es una v.a.

$$f(\theta) \to \text{dist. a priori} \xrightarrow{+ \text{ datos}} \text{F.V.} \to f(\theta|\underline{y}) \text{ dist. posterior}$$
(conocimiento inicial antes de observar los datos) (conocimiento [ilegible])

## Modelo Bernoulli (Ejemplo 2)

### 6. Modelo Bernoulli con priori Beta y distribución a posteriori

![foto 6](../fotos/06-261203-WA0137.jpg)

Dist. a priori:
$$f(\theta) = \frac{\Gamma(\alpha + \beta)}{\Gamma(\alpha)\Gamma(\beta)} \theta^{\alpha - 1} (1 - \theta)^{\beta - 1}, \quad 0 \le \theta \le 1$$

$$\left[\frac{\Gamma(\alpha + \beta)}{\Gamma(\alpha)\Gamma(\beta)}\right] \longrightarrow \text{constante}$$

$$\theta^{\alpha - 1} (1 - \theta)^{\beta - 1} \longrightarrow \text{Estructura de la dist. Beta (Kernel)}$$

$$f(\theta) \propto \theta^{\alpha - 1} (1 - \theta)^{\beta - 1}$$

Dist. a posteriori:
$$f(\theta | \underline{y}) \propto f(\underline{y} | \theta) f(\theta)$$

$$\propto \theta^{\sum_{i=1}^n y_i} (1 - \theta)^{n - \sum_{i=1}^n y_i} \theta^{\alpha - 1} (1 - \theta)^{\beta - 1}$$

$$\propto \theta^{\sum_{i=1}^n y_i + \alpha - 1} (1 - \theta)^{n - \sum_{i=1}^n y_i + \beta - 1}$$

$$\theta | \underline{y} \sim Be\left(\alpha_n = \sum_{i=1}^n y_i + \alpha, \; \beta_n = n - \sum_{i=1}^n y_i + \beta\right)$$

$$f(\theta | \underline{y}) = \frac{\Gamma(\alpha_n + \beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)} \theta^{\alpha_n - 1} (1 - \theta)^{\beta_n - 1}, \quad 0 \le \theta \le 1$$

### 7. Modelos uniparamétricos: Beta-Binomial y Modelo de Poisson (Ejemplo 3)

![foto 7](../fotos/07-261203-WA0136.jpg)

Dist. a priori:
$$f(\theta) = \left\{ \frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)} \right\} \theta^{\alpha-1} (1-\theta)^{\beta-1} \quad ; \quad 0 \le \theta \le 1$$
$$\lfloor \text{constante} \rfloor \quad \lfloor \text{Estructura de la dist. Beta (Kernel)} \rfloor$$

$$[f(\theta) \propto \theta^{\alpha-1} (1-\theta)^{\beta-1}]$$

Dist. posterior:
$$f(\theta|\underline{y}) \propto L(\theta|\underline{y}) f(\theta)$$
$$\propto \theta^{\sum_{i=1}^n y_i} (1-\theta)^{n - \sum_{i=1}^n y_i} \theta^{\alpha-1} (1-\theta)^{\beta-1}$$
$$[f(\theta|\underline{y}) \propto \theta^{\underbrace{\sum_{i=1}^n y_i + \alpha - 1}_{\alpha_n}} (1-\theta)^{\underbrace{n - \sum_{i=1}^n y_i + \beta - 1}_{\beta_n}}]$$

$$\theta|\underline{y} \sim \text{BE}\left(\alpha_n = \sum_{i=1}^n y_i + \alpha, \, \beta_n = n - \sum_{i=1}^n y_i + \beta\right)$$

$$f(\theta|\underline{y}) = \frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)} \theta^{\alpha_n-1} (1-\theta)^{\beta_n-1} \quad ; \quad 0 \le \theta \le 1$$

Ejemplo 3: Modelo de Poisson

Dist. muestral: $y|\lambda \sim P(\lambda)$
$$\lfloor \underline{y} = (y_1, y_2, \dots, y_n) \rfloor$$

Dist. a priori: $\lambda \sim G(\alpha, \beta)$

Solución:

Dist. muestral: 
$$f(y|\lambda) = \frac{e^{-\lambda} \lambda^y}{y!} = \frac{\exp\{-\lambda\} \lambda^y}{y!} \quad ; \quad y = 0, 1, 2, \dots$$
$$\lfloor \underline{y} = (y_1, y_2, \dots, y_n) \rfloor$$

F.V.: 
$$L(\lambda|\underline{y}) = \frac{\exp\{-\lambda\} \lambda^{y_1}}{y_1!} \dots \frac{\exp\{-\lambda\} \lambda^{y_n}}{y_n!} = \frac{\exp\{-n\lambda\} \lambda^{\sum_{i=1}^n y_i}}{\prod_{i=1}^n y_i!}$$

### 8. Ejemplo 2: Distribución muestral Bernoulli y función de verosimilitud

![foto 8](../fotos/08-261211-WA0004.jpg)

Ejemplo 2:

Dist. muestral: $y|\theta \sim B(\theta)$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

Dist. a priori: $\theta \sim \text{Be}(\alpha, \beta)$

Solución:

Dist. muestral: $f(y|\theta) = \theta^y (1-\theta)^{1-y}, \quad y = 0, 1$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

Función de verosimilitud:

$L(\theta | \underline{y}) = \theta^{y_1} (1-\theta)^{1-y_1} \cdot \dots \cdot \theta^{y_n} (1-\theta)^{1-y_n}$

### 9. Ejemplo 2: Modelo Bernoulli-Beta (función de verosimilitud)

![foto 9](../fotos/09-261211-WA0005.jpg)

Ejemplo 2:

Dist. muestreo: $y|\theta \sim B(\theta)$
$\quad \hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

Dist. a priori: $\theta \sim BE(\alpha, \beta)$

Solución:

Dist. muestreo: $f(y|\theta) = \theta^y (1-\theta)^{1-y}, \quad y = 0, 1$
$\quad \hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

Función de verosimilitud (Fv):

$L(\theta|\underline{y}) = \theta^{y_1} (1-\theta)^{1-y_1} \cdot \dots \cdot \theta^{y_n} (1-\theta)^{1-y_n}$

$L(\theta|\underline{y}) = \theta^{\sum_{i=1}^n y_i} (1-\theta)^{n - \sum_{i=1}^n y_i}$

### 10. Ejemplo 2: Modelo Bernoulli-Beta

![foto 10](../fotos/10-261211-WA0006.jpg)

Ejemplo 2:

Dist. muestral : $\underline{y}|\theta \sim B(\theta)$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

Dist. a priori : $\theta \sim \text{BE}(\alpha, \beta)$

Solución.

Dist. muestral : $f(y|\theta) = \theta^y (1-\theta)^{1-y}, \quad y = 0, 1$

## Modelo Poisson (Ejemplo 3)

### 11. Ejemplo 3: Modelo de Poisson

![foto 11](../fotos/11-261203-WA0135.jpg)

$\theta \mid \underline{y} \sim \text{BE}\left(\alpha_n = \sum_{i=1}^n y_i + \alpha, \beta_n = n - \sum_{i=1}^n y_i + \beta\right)$

$f(\theta \mid \underline{y}) = \frac{\Gamma(\alpha_n + \beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)} \theta^{\alpha_n - 1} (1-\theta)^{\beta_n - 1} \quad ; \quad 0 \le \theta \le 1$

Ejemplo 3 : Modelo de Poisson

Dist. muéstrica: $y \mid \lambda \sim \mathcal{P}(\lambda)$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

Dist. a priori: $\lambda \sim \mathcal{G}(\alpha, \beta)$

Solución:

Dist. muéstrica: $f(y \mid \lambda) = \frac{e^{-\lambda}\lambda^y}{y!} = \frac{\exp\{-\lambda\}\lambda^y}{y!} \quad ; \quad y = 0, 1, 2, \dots$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

F.V. : $L(\lambda \mid \underline{y}) = \frac{\exp\{-\lambda\}\lambda^{y_1}}{y_1!} \cdots \frac{\exp\{-\lambda\}\lambda^{y_n}}{y_n!} = \frac{\exp\{-n\lambda\}\lambda^{\sum_{i=1}^n y_i}}{\prod_{i=1}^n y_i!}$

### 12. Modelo Poisson con distribución a priori Gamma (conjugada)

![foto 12](../fotos/12-261203-WA0132.jpg)

$L(\lambda \mid \underline{y}) \propto \exp\{-n\lambda\} \lambda^{\sum_{i=1}^{n} y_i}$

$\lambda \mid \underline{y} \sim G\left(\alpha_n = \sum_{i=1}^{n} y_i + \alpha, \beta_n = n + \beta\right)$

Dist. a priori:

$f(\lambda) = \left[\frac{\beta^{\alpha}}{\Gamma(\alpha)}\right] \lambda^{\alpha-1} \exp\{-\beta\lambda\}$

*(constante)* *(Kernel)*

$f(\lambda) \propto \lambda^{\alpha-1} \exp\{-\beta\lambda\}$

Dist. posterior:

$f(\lambda \mid \underline{y}) \propto L(\lambda \mid \underline{y}) f(\lambda)$

$\propto \exp\{-n\lambda\} \lambda^{\sum_{i=1}^{n} y_i} \lambda^{\alpha-1} \exp\{-\beta\lambda\}$

$f(\lambda \mid \underline{y}) \propto \lambda^{\sum_{i=1}^{n} y_i + \alpha - 1} \exp\{-(n + \beta)\lambda\}$

$\underbrace{\sum_{i=1}^{n} y_i + \alpha}_{\alpha_n}$

$\underbrace{n + \beta}_{\beta_n}$

## Distribución predictiva (Ejemplos 4 y 5)

### 13. Distribución predictiva posterior

![foto 13](../fotos/13-261210-WA0017.jpg)

Dist predictiva post: $\tilde{y} = \tilde{y}_n$ ant. $f(\tilde{y}|\theta) = f(y|\theta)$

$$f(\tilde{y}|\underline{y}) = \int_0^\infty f(\tilde{y}|\theta) f(\theta|\underline{y}) d\theta = \int_0^\infty \theta \exp\{-\theta \tilde{y}\} \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \theta^{\alpha_n - 1} \exp\{-\beta_n \theta\} d\theta$$

$$= \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \int_0^\infty \theta^{1+\alpha_n-1} \exp\{-(\tilde{y} + \beta_n)\theta\} d\theta$$

$$f(\tilde{y}|\underline{y}) = \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \frac{\Gamma(\alpha_n + 1)}{(\tilde{y} + \beta_n)^{\alpha_n + 1}} \quad , \quad \tilde{y} > 0$$

$$f(\tilde{y}|\underline{y}) = \frac{\alpha_n \beta_n^{\alpha_n}}{(\tilde{y} + \beta_n)^{\alpha_n + 1}} \quad , \quad \tilde{y} > 0$$

Sea $\tilde{\omega} = \tilde{y} + \beta_n$
1. $\tilde{y} = \tilde{\omega} - \beta_n$
2. $J = \frac{d\tilde{y}}{d\tilde{\omega}} = 1$
3. $f(\tilde{\omega}|\underline{y})$

### 14. Ejemplo 5: Distribución predictiva posterior para el modelo Poisson-Gamma

![foto 14](../fotos/14-261203-WA0131.jpg)

Ejemplo 5 (Ejemplo 3)

Dist. muestreo: $f(y|\lambda) = \frac{\exp\{-\lambda\} \lambda^y}{y!} \quad ; \quad y = 0, 1, 2, \dots$

Dist. posterior: $\lambda | \underline{y} \sim G(\alpha_n, \beta_n) \quad ; \quad \lambda > 0$

Dist. predictiva posterior: $\tilde{y} = \sum_{i=1}^m \tilde{y}_i$

$\tilde{y} | \lambda \sim P(m\lambda)$

$f(\tilde{y}|\lambda) = \frac{\exp\{-m\lambda\} (m\lambda)^{\tilde{y}}}{\tilde{y}!} \quad ; \quad \tilde{y} = 0, 1, 2, \dots$

$m$ es un número entero.

$f(\tilde{y} | \underline{y}) = \int_0^\infty f(\tilde{y}|\lambda) f(\lambda | \underline{y}) d\lambda$

$= \int_0^\infty \frac{\exp\{-m\lambda\} (m\lambda)^{\tilde{y}}}{\tilde{y}!} \frac{(\beta_n)^{\alpha_n}}{\Gamma(\alpha_n)} \lambda^{\alpha_n - 1} \exp\{-\beta_n \lambda\} d\lambda$

$= \frac{m^{\tilde{y}} (\beta_n)^{\alpha_n}}{\tilde{y}! \Gamma(\alpha_n)} \int_0^\infty \lambda^{\tilde{y} + \alpha_n - 1} \exp\{-(m + \beta_n)\lambda\} d\lambda$

$f(\tilde{y} | \underline{y}) = \frac{m^{\tilde{y}} (\beta_n)^{\alpha_n}}{\tilde{y}! \Gamma(\alpha_n)} \frac{\Gamma(\tilde{y} + \alpha_n)}{(m + \beta_n)^{\tilde{y} + \alpha_n}} \quad ; \quad \tilde{y} = 0, 1, 2, \dots$

$= \binom{\tilde{y} + \alpha_n - 1}{\alpha_n - 1} \frac{(\beta_n)^{\alpha_n}}{(m + \beta_n)^{\tilde{y} + \alpha_n}} m^{\tilde{y}}$

### 15. Derivación de la distribución predictiva a posteriori (Poisson-Gamma / Binomial Negativa)

![foto 15](../fotos/15-261203-WA0134.jpg)

$$f(\tilde{y} | \underline{y}) = \int_{0}^{\infty} f(\tilde{y} | \lambda) f(\lambda | \underline{y}) d\lambda$$

$$= \int_{0}^{\infty} \frac{\exp\{-m\lambda\} (m\lambda)^{\tilde{y}}}{\tilde{y}!} \frac{(\beta_n)^{\alpha_n}}{\Gamma(\alpha_n)} \lambda^{\alpha_n - 1} \exp\{-\beta_n \lambda\} d\lambda$$

$$= \frac{m^{\tilde{y}} (\beta_n)^{\alpha_n}}{\tilde{y}! \Gamma(\alpha_n)} \cdot \frac{\Gamma(\alpha^*)}{(\beta^*)^{\alpha^*}} \int_{0}^{\infty} \frac{(\beta^*)^{\alpha^*}}{\Gamma(\alpha^*)} \lambda^{\alpha^* - 1} \exp\{-(m + \beta_n)\lambda\} d\lambda$$

$$f(\tilde{y} | \underline{y}) = \frac{m^{\tilde{y}} (\beta_n)^{\alpha_n}}{\tilde{y}! \Gamma(\alpha_n)} \cdot \frac{\Gamma(\tilde{y} + \alpha_n)}{(m + \beta_n)^{\tilde{y} + \alpha_n}} ; \quad \tilde{y} = 0, 1, 2, \dots$$

$$= \binom{\tilde{y} + \alpha_n - 1}{\alpha_n - 1} \cdot \frac{(\beta_n)^{\alpha_n}}{(m + \beta_n)^{\alpha_n}} \cdot \frac{m^{\tilde{y}}}{(m + \beta_n)^{\tilde{y}}}$$

$$= \binom{\tilde{y} + \alpha_n - 1}{\alpha_n - 1} \left(\frac{\beta_n}{m + \beta_n}\right)^{\alpha_n} \left(\frac{m}{m + \beta_n}\right)^{\tilde{y}} = \binom{\tilde{y} + \alpha_n - 1}{\alpha_n - 1} \left(\frac{\frac{\beta_n}{m}}{1 + \frac{\beta_n}{m}}\right)^{\alpha_n} \left(\frac{1}{1 + \frac{\beta_n}{m}}\right)^{\tilde{y}}$$

Dist. Gelman: $\theta \sim BN(\alpha, \beta)$

$$f(\theta) = \binom{\theta + \alpha - 1}{\alpha - 1} \left(\frac{\beta}{\beta + 1}\right)^\alpha \left(\frac{1}{\beta + 1}\right)^\theta, \quad \theta = 0, 1, 2, \dots$$

$$f(\tilde{y} | \underline{y}) = \binom{\tilde{y} + \alpha - 1}{\alpha - 1} \left(\frac{\beta}{\beta + 1}\right)^\alpha \left(\frac{1}{\beta + 1}\right)^{\tilde{y}}, \quad \tilde{y} = 0, 1, 2, \dots$$

$$\binom{\tilde{y} + \alpha - 1}{\alpha - 1} = \frac{(\tilde{y} + \alpha - 1)!}{(\alpha - 1)! \tilde{y}!} = \frac{\Gamma(\tilde{y} + \alpha)}{\Gamma(\alpha) \tilde{y}!}$$

$$\tilde{y} | \underline{y} \sim BN\left(\alpha_n, \frac{\beta_n}{m}\right)$$

### 16. Derivación de la distribución predictiva y transformación de variable a Pareto

![foto 16](../fotos/16-261203-WA0091.jpg)

$f(\tilde{y}|\underline{y}) = \tilde{y} \cdot \frac{B_n^{\alpha_n}}{\Gamma(\alpha_n)} \cdot \frac{\Gamma(\alpha_n+1)}{\left(\frac{\tilde{y}^2}{2} + B_n\right)^{\alpha_n+1}}, \quad \tilde{y} > 0$

$\tilde{w} = \frac{\tilde{y}^2}{2} + B_n, \quad \frac{d\tilde{w}}{d\tilde{y}} = \tilde{y}$

$\tilde{w} > B_n$

$\sqrt{2(\tilde{w}-B_n)} = \tilde{y}$

$\frac{d\tilde{y}}{d\tilde{w}} = \frac{1}{\sqrt{2(\tilde{w}-B_n)}}$

$\Gamma(\alpha_n+1) = \alpha_n \Gamma(\alpha_n)$

$f(\tilde{w}|\underline{y}) = \tilde{y} \cdot \frac{B_n^{\alpha_n}}{\Gamma(\alpha_n)} \cdot \frac{\Gamma(\alpha_n+1)}{\left(\frac{\tilde{y}^2}{2} + B_n\right)^{\alpha_n+1}} \cdot \frac{1}{\sqrt{2(\tilde{w}-B_n)}}$

$= \sqrt{2(\tilde{w}-B_n)} \cdot \frac{B_n^{\alpha_n}}{\Gamma(\alpha_n)} \cdot \frac{\Gamma(\alpha_n+1)}{(\tilde{w})^{\alpha_n+1}} \cdot \frac{1}{\sqrt{2(\tilde{w}-B_n)}}$

$\propto \frac{1}{\sqrt{2(\tilde{w}-B_n)}}$

$f(\tilde{w}|\underline{y}) = \frac{B_n^{\alpha_n}}{\Gamma(\alpha_n)} \cdot \frac{\Gamma(\alpha_n+1)}{(\tilde{w})^{\alpha_n+1}}, \quad \tilde{w} > B_n$

$W|y \sim \text{Pare}(\alpha_n, B_n)$

### 17. Distribución predictiva posterior y Ejemplo 4 (Bernoulli)

![foto 17](../fotos/17-261211-WA0000.jpg)

$$f(\tilde{y}|\underline{y}) = \begin{cases} 
\sum_{\theta} f(\tilde{y}|\theta)f(\theta|\underline{y}) & \theta \text{ es disc.} \\ 
\int_{\Theta} f(\tilde{y}|\theta)f(\theta|\underline{y}) d\theta & \theta \text{ es cont.} 
\end{cases}$$

Ejemplo 4 : (Ejemplo 2)

Dist. muestral: $f(y|\theta) = \theta^y (1-\theta)^{1-y} \quad , \quad y = 0, 1$

Dist. posterior: $\theta|\underline{y} \sim \text{BE}\left(\alpha_n = \sum_{i=1}^n y_i + \alpha, \, \beta_n = n - \sum_{i=1}^n y_i - \beta\right)$

Dist. predictiva posterior: $\tilde{y} = \tilde{y}_i$

$f(\tilde{y}|\theta) = f(y|\theta)$

## Práctica 1

### 18. Función de verosimilitud para un modelo uniparamétrico

![foto 18](../fotos/18-261210-WA0013.jpg)

PD 1:
P 1:

Dist. fundamental (Dist. muestreo):
$$f(y \mid \theta) = \frac{1}{2\theta} \exp\left\{ -\frac{|y_1|}{\theta} \right\}, \quad y \in \mathbb{R}$$
donde $\underline{y} = (y_1, y_2, \dots, y_n)$

F.V.:
$$L(\theta \mid \underline{y}) = \frac{1}{2\theta} \exp\left\{ -\frac{|y_1|}{\theta} \right\} \dots \frac{1}{2\theta} \exp\left\{ -\frac{|y_n|}{\theta} \right\}$$

$$= (2\theta)^{-n} \exp\left\{ -\frac{\sum_{i=1}^n |y_i|}{\theta} \right\}$$

$$L(\theta \mid \underline{y}) \propto \theta^{-n} \exp\left\{ -\frac{\sum_{i=1}^n |y_i|}{\theta} \right\}$$

### 19. Modelo Binomial con priori Beta y distribución a posteriori

![foto 19](../fotos/19-261203-WA0130.jpg)

$y_i \mid \theta \sim \text{BI}(N_i, \theta), \quad f(y_i \mid \theta) = \binom{N_i}{y_i} \theta^{y_i} (1-\theta)^{N_i - y_i}$

$L(\theta \mid \underset{\sim}{y}) = \binom{N_1}{y_1} \theta^{y_1} (1-\theta)^{N_1 - y_1} \cdots \binom{N_n}{y_n} \theta^{y_n} (1-\theta)^{N_n - y_n}$

$L(\theta \mid \underset{\sim}{y}) \propto \theta^{\sum_{i=1}^{n} y_i} (1-\theta)^{\sum_{i=1}^{n} N_i - \sum_{i=1}^{n} y_i}$

$f(\theta) \propto \theta^{\alpha - 1} (1-\theta)^{\beta - 1}$

$f(\theta \mid \underset{\sim}{y}) \propto L(\theta \mid \underset{\sim}{y}) f(\theta)$

$\propto \theta^{\sum_{i=1}^{n} y_i + \alpha - 1} (1-\theta)^{\sum_{i=1}^{n} (N_i - y_i) + \beta - 1}$

$\theta \mid \underset{\sim}{y} \sim \text{BE}(\alpha_n, \beta_n)$

### 20. Modelo Beta-Binomial (P. 15)

![foto 20](../fotos/20-261203-WA0142.jpg)

PD 1
P. 15

$f(y_i \mid \theta) = C_{y_i}^{N_i} \theta^{y_i} (1-\theta)^{N_i - y_i}, \quad y_i = 0, 1, 2, \dots, N_i$

$L(\theta \mid \underline{y}) = C_{y_1}^{N_1} \theta^{y_1} (1-\theta)^{N_1 - y_1} \cdot \dots \cdot C_{y_n}^{N_n} \theta^{y_n} (1-\theta)^{N_n - y_n}$

$L(\theta \mid \underline{y}) \propto \theta^{\sum_{i=1}^n y_i} (1-\theta)^{\sum_{i=1}^n (N_i - y_i)}$

$\theta \mid \underline{y} \sim \text{Be}\left(\alpha_n = \alpha + \sum_{i=1}^n y_i, \beta_n = \beta + \sum_{i=1}^n (N_i - y_i)\right)$

### 21. Modelo Poisson con priori Gamma y distribución predictiva a posteriori

![foto 21](../fotos/21-261203-WA0241.jpg)

Pr.

a. Dist. fund.: $y_i|\theta \sim P(t_i, \theta)$

F.V.: $L(\theta|\underline{y}) = \frac{(t_1 \theta)^{y_1} \exp\{-t_1 \theta\}}{y_1!} \frac{(t_2 \theta)^{y_2} \exp\{-t_2 \theta\}}{y_2!} \dots \frac{(t_n \theta)^{y_n} \exp\{-t_n \theta\}}{y_n!}$

$\propto \theta^{\sum_{i=1}^n y_i} \exp\left\{-\theta \sum_{i=1}^n t_i\right\}$

Dist. a priori: $\theta \sim G(\alpha, \beta)$

Dist. posterior: $\theta|\underline{y} \sim G\left(d_n = \sum_{i=1}^n y_i + \alpha, \beta_n = \sum_{i=1}^n t_i + \beta\right)$

b. 

$f(\tilde{y}|\underline{y}) = \int\limits_{\theta=0}^{\infty} \frac{(\tilde{t}\theta)^{\tilde{y}} \exp\{-\tilde{t}\theta\}}{\tilde{y}!} \theta^{d_n-1} \exp\{-\beta_n \theta\} d\theta$

$= \frac{\tilde{t}^{\tilde{y}}}{\Gamma(d_n)\tilde{y}!} \frac{\Gamma(\alpha^*)}{(\beta^*)^{\alpha^*}} \int\limits_{\theta=0}^{\infty} \underbrace{\frac{(\beta^*)^{\alpha^*}}{\Gamma(\alpha^*)} \theta^{\tilde{y}+d_n-1} \exp\{-(\tilde{t}+\beta_n)\theta\}}_{\text{kernel Gamma}(\alpha^*, \beta^*)} d\theta$

### 22. Pregunta 4: Distribución predictiva para el modelo exponencial

![foto 22](../fotos/22-261203-WA0121.jpg)

P.4: $y|\theta \sim E(\theta)$

a. $\tilde{y} = \sum_{i=1}^{m} \tilde{y}_i \quad [\text{asumiendo que son v.a.i.}] \quad \text{entonces: } \tilde{y}|\theta \sim G(m, \theta)$

$f(\tilde{y}|\theta) = \frac{\theta^m}{\Gamma(m)} \tilde{y}^{m-1} \exp\{-\theta \tilde{y}\} \quad , \quad \tilde{y} > 0$

$f(\tilde{y}|y) = \sum_{\theta=1}^{3} f(\tilde{y}|\theta) f(\theta|y) \quad , \quad \tilde{y} > 0$

### 23. PD1: Distribución predictiva posterior para una distribución Laplace

![foto 23](../fotos/23-261211-WA0001.jpg)

PD1:

c.

Dist. fundamental (Dist. muestral):
$f(y|\theta) = \frac{1}{2\theta} \exp\left\{-\frac{|y|}{\theta}\right\}, \quad y \in \mathbb{R}$

$\tilde{y} = (\tilde{y}_1, \tilde{y}_2, \dots, \tilde{y}_m)$

Dist. predictiva posterior:

$f(\tilde{y}|\underline{y}) = \int_{0}^{\infty} f(\tilde{y}|\theta) f(\theta|\underline{y}) d\theta$

$= \int_{0}^{\infty} \left[ \frac{1}{2\theta} \exp\left\{-\frac{|\tilde{y}|}{\theta}\right\} \right] \left[ \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \theta^{-(\alpha_n+1)} \exp\left\{-\frac{\beta_n}{\theta}\right\} \right] d\theta$

### 24. Distribución predictiva y transformación de variables

![foto 24](../fotos/24-261210-WA0082.jpg)

$$f(\tilde{y} | \underline{y}) = \frac{\beta_n^{\alpha_n}}{2 \Gamma(\alpha_n)} \cdot \frac{\Gamma(\alpha^*)}{(\beta^*)^{\alpha^*}} \int_{\theta=0}^{\infty} \frac{(\beta^*)^{\alpha^*}}{\Gamma(\alpha^*)} \theta^{-(\alpha_n + 1)} \exp\left\{ -\frac{|\tilde{y}| + \beta_n}{\theta} \right\} d\theta$$

$$f(\tilde{y} | \underline{y}) = \frac{\beta_n^{\alpha_n}}{2 \Gamma(\alpha_n)} \cdot \frac{\Gamma(\alpha_n + 1)}{(|\tilde{y}| + \beta_n)^{\alpha_n + 1}} \quad ; \quad \tilde{y} \in \mathbb{R}$$

$$f(\tilde{y} | \underline{y}) = \frac{\alpha_n \beta_n^{\alpha_n}}{2 (|\tilde{y}| + \beta_n)^{\alpha_n + 1}} \quad ; \quad \tilde{y} \in \mathbb{R}$$

d. Dist. de Pareto:
$$f(\theta) = \frac{\alpha_n \beta_n^{\alpha_n}}{\theta^{\alpha_n + 1}} \quad ; \quad \theta > \beta_n$$

1. $\tilde{\omega} = |\tilde{y}| + \beta_n$

2. Región 1: $\tilde{y} < 0$
$\tilde{\omega} = -\tilde{y} + \beta_n$
$\tilde{y} = -\tilde{\omega} + \beta_n$
$J_1 = \frac{d\tilde{y}}{d\tilde{\omega}} = -1$

Región 2: $\tilde{y} \ge 0$
$\tilde{\omega} = \tilde{y} + \beta_n$
$\tilde{y} = \tilde{\omega} - \beta_n$
$J_2 = \frac{d\tilde{y}}{d\tilde{\omega}} = 1$

$\Gamma(\alpha_n + 1) = \alpha_n \Gamma(\alpha_n)$

OBSV:
$$f(\tilde{y} | \underline{y}) = \frac{\alpha_n \beta_n^{\alpha_n}}{2(-\tilde{y} + \beta_n)^{\alpha_n + 1}} I_{(-\infty, 0)}(\tilde{y}) + \frac{\alpha_n \beta_n^{\alpha_n}}{2(\tilde{y} + \beta_n)^{\alpha_n + 1}} I_{(0, \infty)}(\tilde{y})$$

### 25. Distribución predictiva posterior y probabilidad a posteriori (ítems c y d)

![foto 25](../fotos/25-261210-WA0027.jpg)

c. $\Pr(\mu \ge 2 \mid y=3) = 1 - \Pr(\mu < 2 \mid y=3)$
$= 1 - \Pr(\mu = 1 \mid y=3)$
$= 0.69609$

d. DISTRIBUCIÓN PREDICTIVA POSTERIOR $\tilde{y} = \tilde{y}_1$

$f(y \mid \mu) = f(\tilde{y} \mid \mu)$

$f(\tilde{y} \mid \mu) = \frac{1}{4} \exp\left\{ -\frac{|\tilde{y} - \mu|}{2} \right\} ; \tilde{y} \in \mathbb{R}$

$f(\tilde{y} \mid y) = \sum_{\mu} f(\tilde{y} \mid \mu) f(\mu \mid y)$

$= \frac{1}{4} \left[ \exp\left\{ -\frac{|\tilde{y}-1|}{2} \right\} \cdot \frac{\frac{1}{4}\exp\left\{ -\frac{|y-1|}{2} \right\} 0.5}{f(y)} + \exp\left\{ -\frac{|\tilde{y}-2|}{2} \right\} \cdot \frac{\frac{1}{4} \exp\left\{ -\frac{|y-2|}{2} \right\} (0.2)}{f(y)} \right.$
$\left. + \exp\left\{ -\frac{|\tilde{y}-3|}{2} \right\} \cdot \frac{\frac{1}{4} \exp\left\{ -\frac{|y-3|}{2} \right\} (0.3)}{f(y)} \right], \tilde{y} \in \mathbb{R}$

### 26. Pregunta 6: Modelo de mezcla y distribución a posteriori

![foto 26](../fotos/26-261210-WA0083.jpg)

P.6: $f(y|\mu) = \frac{1}{4} \exp\left\{ -\frac{|y-\mu|}{2} \right\} ; y \in \mathbb{R}$

$$f(\mu) = \begin{cases} 0.5, & \mu=1 \\ 0.2, & \mu=2 \\ 0.3, & \mu=3 \end{cases}$$

a. 
$$f(y) = \sum_{\mu=1}^{3} f(y|\mu) f(\mu) = \frac{1}{4} \exp\left\{-\frac{|y-1|}{2}\right\} (0.5) + \frac{1}{4} \exp\left\{-\frac{|y-2|}{2}\right\} (0.2) + \frac{1}{4} \exp\left\{-\frac{|y-3|}{2}\right\} (0.3) ; y \in \mathbb{R}$$

b. 
$$f(\mu|y) = \frac{f(y|\mu) f(\mu)}{f(y)}$$

$$f(\mu|y) = \begin{cases} \frac{\frac{1}{4} \exp\left\{-\frac{|y-1|}{2}\right\} (0.5)}{f(y)}, & \mu=1 \\ \frac{\frac{1}{4} \exp\left\{-\frac{|y-2|}{2}\right\} (0.2)}{f(y)}, & \mu=2 \\ \frac{\frac{1}{4} \exp\left\{-\frac{|y-3|}{2}\right\} (0.3)}{f(y)}, & \mu=3 \end{cases}$$

### 27. Distribución predictiva a posteriori para el modelo Rayleigh

![foto 27](../fotos/27-261210-WA0028.jpg)

(c)

$$\tilde{y} = \tilde{y}_i$$

$$\hookrightarrow \tilde{y}|\sigma \sim \text{Rayleigh}(\sigma)$$

$$f(\tilde{y}|\sigma) = \frac{\tilde{y}}{\sigma} \exp\left\{-\frac{\tilde{y}^2}{2\sigma}\right\}, \quad \tilde{y} > 0$$

$$f(\tilde{y}|y) = \int_0^\infty f(\tilde{y}|\sigma) \cdot p(\sigma|y) \, d\sigma$$

$$= \int_0^\infty \left( \frac{\tilde{y}}{\sigma} \exp\left\{-\frac{\tilde{y}^2}{2\sigma}\right\} \right) \cdot \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \cdot \sigma^{-(\alpha_n+1)} \exp\left(-\frac{\beta_n}{\sigma}\right) \, d\sigma$$

$$= \tilde{y} \cdot \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \int_0^\infty \sigma^{-1} \cdot \sigma^{-(\alpha_n+1)} \cdot \exp\left(-\frac{\tilde{y}^2}{2\sigma}\right) \exp\left(-\frac{\beta_n}{\sigma}\right) \, d\sigma$$

$$= \tilde{y} \cdot \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \int_0^\infty \sigma^{-(\alpha_n+1+1)} \exp\left(-\frac{1}{\sigma} \left(\frac{\tilde{y}^2}{2} + \beta_n\right)\right) \, d\sigma$$

$$= \tilde{y} \cdot \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \cdot \frac{\Gamma(\alpha_*)}{(\beta_*)^{\alpha_*}} \int_0^\infty \frac{(\beta_*)^{\alpha_*^{\vphantom{1}}}}{\Gamma(\alpha_*)} \sigma^{-(\alpha_*+1)} \exp\left(-\frac{\beta_*}{\sigma}\right) \, d\sigma$$

### 28. Priori de Jeffreys uniparamétrica

![foto 28](../fotos/28-261210-WA0076.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$\omega = y^2, \quad \omega > 0$

1. $y = \omega^{\frac{1}{2}}$

2. $J = \frac{dy}{d\omega} = \frac{1}{2}\omega^{-\frac{1}{2}}$

3. $f(\omega \mid \theta) = \left| \frac{1}{2\omega^{\frac{1}{2}}} \right| \frac{1}{\theta^2} \omega^{\frac{1}{2}} \exp\left\{ -\frac{\omega}{2\theta^2} \right\}$

$f(\omega \mid \theta) = \frac{1}{2\theta^2} \exp\left\{ -\frac{\omega}{2\theta^2} \right\}, \quad \omega > 0$

$\omega \mid \theta \sim \text{E}\left(\frac{1}{2\theta^2}\right)$

$I(\theta) = -\frac{2}{\theta^2} + \frac{3}{\theta^4} \text{E}[\omega \mid \theta] = -\frac{2}{\theta^2} + \frac{3}{\theta^4}(2\theta^2)$

$I(\theta) = -\frac{2}{\theta^2} + \frac{6}{\theta^2} = \frac{4}{\theta^2}$

(A la derecha):
[ilegible] la dist a priori no informativa de Jeffreys

$f(\theta) \propto \left[ \frac{4}{\theta^2} \right]^{\frac{1}{2}}$

$f(\theta) \propto \theta^{-1}, \quad \theta > 0$

### 29. Distribución predictiva y modelo Pareto (ejemplo 3)

![foto 29](../fotos/29-261210-WA0089.jpg)

PDI

3. $f(\tilde{\omega}|\underline{y}) = |J_1| \frac{\alpha_n \beta_n^{\alpha_n}}{2 \tilde{\omega}^{\alpha_n+1}} I_{(\beta_n, \infty)}(\tilde{\omega}) + |J_2| \frac{\alpha_n \beta_n^{\alpha_n}}{2 \tilde{\omega}^{\alpha_n+1}} I_{(\beta_n, \infty)}(\tilde{\omega})$

$f(\tilde{\omega}|\underline{y}) = \frac{\alpha_n \beta_n^{\alpha_n}}{\tilde{\omega}^{\alpha_n+1}} \quad ; \quad \tilde{\omega} > \beta_n$

$\tilde{\omega}|\underline{y} \sim \text{Pareto}(\alpha_n, \beta_n)$

OBSV: $\tilde{\omega} = |\tilde{y}| + \beta_n$

$\tilde{y} \in \mathbb{R}$

$|\tilde{y}| \ge 0$

$|\tilde{y}| + \beta_n \ge \beta_n$

$\tilde{\omega} \ge \beta_n$

### 30. Distribución predictiva y modelo Pareto

![foto 30](../fotos/30-261210-WA0021.jpg)

$$f(\tilde{w} | \underline{y}) = 1 \cdot \frac{d_n \beta_n^{d_n}}{(\tilde{w})^{d_n + 1}} = \frac{d_n \beta_n^{d_n}}{\tilde{w}^{d_n + 1}} \quad ; \quad \tilde{w} > \beta_n$$

$$\tilde{w} | \underline{y} \sim \text{Pa}(d_n, \beta_n)$$

$$\tilde{y} = \tilde{y}_i \quad \theta \sim G(d_n, \beta_n)$$

$$\Pr(\tilde{y} > 5 | \underline{y}) = \Pr(\underbrace{\tilde{y} + \beta_n}_{\tilde{w}} > 5 + \beta_n)$$

### 31. Priori de Jeffreys multiparamétrico para parámetros independientes

![foto 31](../fotos/31-261210-WA0051.jpg)

P.5 : $y_i | \theta_i \sim f_i (y_i | \theta_i)$

$\underline{y} = (y_1, y_2, \dots, y_p)$

$y_i | \theta_i \text{ son v.a.i. } \quad i = 1, 2, \dots, p$

$\underline{\theta} = (\theta_1, \theta_2, \dots, \theta_p)$

$f(\underline{y}|\underline{\theta}) = \prod_{i=1}^{p} f_i (y_i | \theta_i)$

$\det(J(\underline{\theta})) = \prod_{i=1}^{p} J_{ii}$

$\log f(\underline{y}|\underline{\theta}) = \sum_{i=1}^{p} \log f_i (y_i | \theta_i)$

$f(\underline{\theta}) \propto \left(\prod_{i=1}^{p} J_{ii}\right)^{1/2}$

$\frac{\partial \log f}{\partial \theta_k} = \frac{\partial}{\partial \theta_k} \log f_k (y_k | \theta_k)$

$f_i(\theta_i)$ es la dist. a priori no inf. de Jeffreys para $f_i(y_i|\theta_i)$

$\frac{\partial^2 \log f}{\partial \theta_k^2} = \frac{\partial^2}{\partial \theta_k^2} \log f_k (y_k | \theta_k)$

$f_i(\theta_i) \propto (J_{ii})^{1/2}$

$J_{kk} = -E \left[ \frac{\partial^2}{\partial \theta_k^2} \log f_k \Big| \underline{\theta} \right]$

Finalmente:

$J_{kl} = 0, \quad \forall k \neq l$

$f(\underline{\theta}) \propto \prod_{i=1}^{n} f_i(\theta_i)$

### 32. Ejercicio 3: Inferencia con priori discreta y distribución normal (mixtura)

![foto 32](../fotos/32-261210-WA0075.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

3.

Dis. Fundamental

$f(y / \theta) = \frac{1}{\sqrt{2\pi}\cdot \sigma} \cdot \exp\left(-\frac{(y - \theta)^2}{2\sigma^2}\right)$ , $\theta = 1, 2$

Dist. Priori :

$f(\theta) = \begin{cases} 0.5 & , \theta = 1, 2 \\ 0 & , \text{en otro caso} \end{cases}$

Dist. marginal de y

$f(y) = \frac{1}{\sqrt{2\pi}\cdot 2} \cdot \exp\left(-\frac{(y-1)^2}{8}\right) \cdot 0.5 + \frac{1}{\sqrt{2\pi}\cdot 2} \exp\left(-\frac{(y-2)^2}{8}\right) \cdot 0.5$

$f(y) = \frac{1}{4\sqrt{2\pi}} \left( \exp\left(-\frac{(y-1)^2}{8}\right) + \exp\left(-\frac{(y-2)^2}{8}\right) \right)$

Dis. Posterior

$f(\theta / y) = \begin{cases} \frac{\frac{1}{2\sqrt{2\pi}} \cdot \exp\left(-\frac{(y-1)^2}{8}\right) \cdot 0.5}{f(y)} & , \theta = 1 \\ \\ \frac{\frac{1}{2\sqrt{2\pi}} \cdot \exp\left(-\frac{(y-2)^2}{8}\right) \cdot 0.5}{f(y)} & , \theta = 2 \end{cases}$

$\text{Pr}(\theta=1 / y=1) = \frac{\frac{1}{2\sqrt{2\pi}} \cdot 0.5}{\frac{1}{4\sqrt{2\pi}} \left(1 + \exp\left(-\frac{1}{8}\right)\right)}$

$= \frac{\frac{1}{4\sqrt{2\pi}} (1 + \exp(-\frac{1}{8}))}{\pi \sqrt{2\pi} (1 + \exp(-\frac{1}{8})) \cdot \frac{1}{2}} [ilegible]$

$= 0.532 [ilegible]$

---

*(Texto visible en pantalla auxiliar lateral)*:

... las siguientes distribuciones.
a. $\text{Bernoulli}(\theta)$.
b. $\text{Poisson}(\lambda)$.
c. $\text{Exponencial}(\lambda)$.
d. $\text{Normal}(\mu, \sigma^2)$. Expresar la función [ilegible] muestral.

3. Suponga que si $\theta = 1$, entonces $y$ tiene distribución $\sigma$, y si $\theta = 2$ entonces $y$ tiene distribución... se sabe que $\text{Pr}(\theta = 1) = \text{Pr}(\theta = 2) = 0.5$
a. Hallar la distribución marginal para $y$.
b. Calcular $\text{Pr}(\theta = 1 | y = 1)$ considerando...
c. Describir como la distribución posterior... disminuye. Usar R o Python para...

4. Suponga que $y$ tiene distribución exponencial... tomar los valores 1, 2 y 3 con probabilidades...
a. Hallar la distribución marginal para...
b. Obtener la distribución posterior...
c. Calcular $\text{Pr}(\theta > 1 | y = 2)$. Resp...
d. Hallar la distribución predictiva...
Respuesta: $0.9670783$
e. Hallar la distribución predictiva...
