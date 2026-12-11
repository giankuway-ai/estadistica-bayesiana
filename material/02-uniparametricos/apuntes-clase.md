# Modelos uniparamétricos: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Normal con varianza conocida

### 1. Modelo normal uniaparamétrico (Caso 1: varianza conocida)

![foto 1](fotos/01-261203-WA0122.jpg)

Modelo normal

Caso 1: $y \mid \mu \sim N(\theta, \sigma^2)$, $\sigma^2$ es parámetro conocido
Caso 2: $y \mid \sigma^2 \sim N(\theta, \sigma^2)$, $\theta$ es parámetro conocido

---

Caso 1:

Dist. fund. (muestreo): $y \mid \theta \sim N(\theta, \sigma^2)$

$$f(y \mid \theta) = \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{-\frac{1}{2\sigma^2}(y - \theta)^2\right\}, \quad y \in \mathbb{R}$$

$$\underline{y} = (y_1, y_2, \dots, y_n)$$

F.V.:

$$L(\theta \mid \underline{y}) \propto \exp\left\{-\frac{1}{2\sigma^2}(y_1 - \theta)^2\right\} \cdots \exp\left\{-\frac{1}{2\sigma^2}(y_n - \theta)^2\right\}$$

$$\propto \exp\left\{-\frac{1}{2\sigma^2} \sum_{i=1}^{n} (y_i - \theta)^2\right\}$$

### 2. Función de verosimilitud para el modelo normal con media desconocida y varianza conocida

![foto 2](fotos/02-260905-WA0003.jpg)

$$\sum_{i=1}^n (y_i - \theta)^2 = \sum_{i=1}^n (y_i^2 - 2\theta y_i + \theta^2) = \sum_{i=1}^n y_i^2 - 2\theta \sum_{i=1}^n y_i + n\theta^2$$

$$L(\theta | \underline{y}) \propto \exp\left\{ -\frac{1}{2\sigma^2} \left( \sum_{i=1}^n y_i^2 - 2\theta \sum_{i=1}^n y_i + n\theta^2 \right) \right\}$$

$$\propto \exp\left\{ -\frac{1}{2\sigma^2} \left( n\theta^2 - 2\theta \sum_{i=1}^n y_i \right) \right\} \exp\left\{ -\frac{1}{2\sigma^2} \sum_{i=1}^n y_i^2 \right\}$$

$$L(\theta | \underline{y}) \propto \exp\left\{ -\frac{n}{2\sigma^2} (\theta^2 - 2\theta \bar{y}) \right\}$$

### 3. Modelo normal con un parámetro: distribución a priori conjugada y distribución posterior

![foto 3](fotos/03-261203-WA0115.jpg)

Dist. a priori conjugada: $\theta \sim N(\mu_0, \tau_0^2)$

$$f(\theta) \propto \exp\left\{ -\frac{1}{2\tau_0^2} (\theta - \mu_0)^2 \right\} \quad (\theta - \mu_0)^2 = \theta^2 - 2\theta\mu_0 + \mu_0^2$$

$$f(\theta) \propto \exp\left\{ -\frac{1}{2\tau_0^2} (\theta^2 - 2\theta\mu_0) \right\}$$

Dist. posterior:

$$f(\theta \mid \underline{y}) \propto L(\theta \mid \underline{y}) f(\theta)$$

$$\propto \exp\left\{ -\frac{n}{2\sigma^2} (\theta^2 - 2\theta\bar{y}) \right\} \exp\left\{ -\frac{1}{2\tau_0^2} (\theta^2 - 2\theta\mu_0) \right\}$$

### 4. Derivación de la distribución posterior normal con un parámetro

![foto 4](fotos/04-261203-WA0123.jpg)

$f(\theta | \underline{y}) \propto \exp\left\{ -\frac{1}{2\sigma^2\tau_0^2} \left( n\tau_0^2\theta^2 - n\tau_0^2(2\theta\bar{y}) + \sigma^2\theta^2 - \sigma^2 2\theta\mu_0 \right) \right\}$

$\propto \exp\left\{ -\frac{1}{2\sigma^2\tau_0^2} \left( \theta^2(n\tau_0^2 + \sigma^2) - 2\theta(n\tau_0^2\bar{y} + \sigma^2\mu_0) \right) \right\}$

$\propto \exp\left\{ -\frac{(n\tau_0^2 + \sigma^2)}{2\sigma^2\tau_0^2} \left( \theta^2 - 2\theta \left( \frac{n\tau_0^2\bar{y} + \sigma^2\mu_0}{n\tau_0^2 + \sigma^2} \right) \right) \right\}$

$\propto \exp\left\{ -\frac{1}{2 \frac{\sigma^2\tau_0^2}{n\tau_0^2 + \sigma^2}} \left( \theta^2 - 2\theta \left( \frac{n\tau_0^2\bar{y} + \sigma^2\mu_0}{n\tau_0^2 + \sigma^2} \right) \right) \right\}$

$\frac{\sigma^2\tau_0^2}{n\tau_0^2 + \sigma^2} \to \tau_n^2$

$\mu_n = \frac{\frac{n\tau_0^2\bar{y} + \sigma^2\mu_0}{\tau_0^2\sigma^2}}{\frac{n\tau_0^2 + \sigma^2}{\tau_0^2\sigma^2}} =$

$\theta | \underline{y} \sim N(\mu_n, \tau_n^2)$

### 5. Distribución predictiva a posteriori para el modelo normal

![foto 5](fotos/05-261203-WA0116.jpg)

$$f(\tilde{y} | \underline{y}) = \int_{-\infty}^{\infty} \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{-\frac{1}{2\sigma^2}(\tilde{y}-\theta)^2\right\} \frac{1}{\sqrt{2\pi}\tau_n} \exp\left\{-\frac{1}{2\tau_n^2}(\theta-\mu_n)^2\right\} d\theta$$

$$= \int_{-\infty}^{\infty} \exp\left\{-\frac{1}{2\sigma^2}(\tilde{y}^2 - 2\theta\tilde{y} + \theta^2)\right\} \exp\left\{-\frac{1}{2\tau_n^2}(\theta^2 - 2\theta\mu_n + \mu_n^2)\right\} d\theta$$

$$= \exp\left\{-\frac{\tilde{y}^2}{2\sigma^2}\right\} \int_{-\infty}^{\infty} \left\{ \exp\left\{-\frac{1}{2\sigma^2}(\theta^2 - 2\theta\tilde{y})\right\} \exp\left\{-\frac{1}{2\tau_n^2}(\theta^2 - 2\theta\mu_n)\right\} \right\} d\theta$$

$$\exp\left\{-\frac{1}{2\sigma^2}(\theta^2 - 2\theta\tilde{y}) - \frac{1}{2\tau_n^2}(\theta^2 - 2\theta\mu_n)\right\} = \exp\left\{-\left(\frac{\tau_n^2(\theta^2 - 2\theta\tilde{y}) + \sigma^2(\theta^2 - 2\theta\mu_n)}{2\sigma^2\tau_n^2}\right)\right\}$$

$$\exp\left\{-\frac{1}{2\sigma^2\tau_n^2} \left(\tau_n^2\theta^2 - 2\theta\tilde{y}\tau_n^2 + \sigma^2\theta^2 - 2\theta\mu_n\sigma^2\right)\right\} = \exp\left\{-\frac{1}{2\sigma^2\tau_n^2} \left(\theta^2(\tau_n^2+\sigma^2) - 2\theta(\tilde{y}\tau_n^2 + \mu_n\sigma^2)\right)\right\}$$

$$\exp\left\{-\frac{1}{2 \frac{\sigma^2\tau_n^2}{\tau_n^2+\sigma^2}} \left(\theta^2 - 2\theta \left(\frac{\tilde{y}\tau_n^2 + \mu_n\sigma^2}{\tau_n^2+\sigma^2}\right)\right)\right\}$$

### 6. Distribución predictiva a posteriori normal

![foto 6](fotos/06-261203-WA0103.jpg)

$$f(\tilde{y}|\underline{y}) \propto \exp\left\{ -\frac{1}{2(\tau_n^2 + \sigma^2)} (\tilde{y}^2 - 2\tilde{y}\mu_n) \right\} ; \quad \tilde{y} \in \mathbb{R}$$

$$\tilde{y}|\underline{y} \sim \mathcal{N}(\mu_n, \tau_n^2 + \sigma^2)$$

### 7. Modelo normal - Derivación de la distribución predictiva

![foto 7](fotos/07-261210-WA0006.jpg)

Modelo normal

$$f(\tilde{y} \mid \underline{y}) \propto \exp\left\{ -\frac{\tilde{y}^2}{2\sigma^2} \right\} \exp\left\{ \frac{\Delta^2}{2\sigma^2} \right\} \int\limits_{\theta=-\infty}^{\infty} \frac{1}{\sqrt{2\pi}\square} \exp\left\{ -\frac{1}{2\square^2} (\theta^2 - 2\theta\Delta - \Delta^2) \right\} d\theta$$

$$f(\tilde{y} \mid \underline{y}) \propto \exp\left\{ -\frac{\tilde{y}^2}{2\sigma^2} \right\} \exp\left\{ \frac{\left( \frac{\tilde{y}\tau_n^2 + \mu_n \sigma^2}{\tau_n^2 + \Delta^2} \right)^2}{2\frac{\sigma^2 \tau_n^2}{\tau_n^2 + \Delta^2}} \right\} \cdot 1$$

$$\propto \exp\left\{ -\frac{\tilde{y}^2}{2\sigma^2} + \frac{\left( \tilde{y}\tau_n^2 + \mu_n \sigma^2 \right)^2}{2\sigma^2 \tau_n^2 (\tau_n^2 + \Delta^2)} \right\}$$

$$\propto \exp\left\{ \frac{-\tilde{y}^2 \tau_n^2 (\tau_n^2 + \Delta^2) + \tilde{y}^2 \tau_n^4 + 2\tilde{y}\tau_n^2 \mu_n \sigma^2 + \mu_n^2 \sigma^4}{2\sigma^2 \tau_n^2 (\tau_n^2 + \Delta^2)} \right\}$$

$$\propto \exp\left\{ \frac{-\tilde{y}^2 \tau_n^4 - \tilde{y}^2 \tau_n^2 \Delta^2 - \tilde{y}^2 \tau_n^4 + 2\tilde{y} \tau_n^2 \mu_n \sigma^2}{2\sigma^2 \tau_n^2 (\tau_n^2 + \Delta^2)} \right\} = \exp\left\{ -\frac{\tilde{y}^2 \tau_n^2 \Delta^2 + 2\tilde{y}\tau_n^2 \mu_n \sigma^2}{2\sigma^2 \tau_n^2 (\tau_n^2 + \Delta^2)} \right\}$$

### 8. Distribución predictiva a posteriori del modelo normal

![foto 8](fotos/08-261210-WA0007.jpg)

Modelo normal

$f(\tilde{y} | \underline{y}) \propto \left[ \frac{(\tilde{y} - \theta)^2 + v_n \sigma_n^2}{v_{n+1}} \right]^{-\frac{v_{n+1}}{2}}$

$\propto \left[ (\tilde{y} - \theta)^2 + v_n \sigma_n^2 \right]^{-\frac{v_{n+1}}{2}}$

$\propto \left[ \frac{(\tilde{y} - \theta)^2 + v_n \sigma_n^2}{v_n \sigma_n^2} \right]^{-\frac{v_{n+1}}{2}}$

$f(\tilde{y} | \underline{y}) \propto \left[ 1 + \frac{1}{v_n} \left( \frac{\tilde{y} - \theta}{\sigma_n} \right)^2 \right]^{-\frac{v_{n+1}}{2}}$

$\tilde{y} | \underline{y} \sim \mathcal{T}_{v_n} (\theta, \sigma_n^2)$

## Normal con media conocida (Ejemplo 8)

### 9. Distribución normal: caso 2, Ejemplo 8 (Media conocida)

![foto 9](fotos/09-261210-WA0016.jpg)

```R
pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))

###########################################
### Distribucion normal: caso 2
### Ejemplo 8: Media conocida
###########################################

## Pregunta 1: distribucion posterior
y <- c(499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.8,
         500.27, 499.75, 499.81, 499.95)
n <- length(y)
theta <- 500
v0 <- 4
sigma2.0 <- 0.025
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
vn
sigma2.n

## Pregunta 2: Probabilidad posterior
```

## Ejemplo 10: tiempo de vida

### 10. Ejemplo 10: Modelo exponencial con distribución a priori Gamma para el tiempo de vida de un componente eléctrico

![foto 10](fotos/10-261210-WA0004.jpg)

Ejemplo 10:
a. $y = \text{tiempo de vida de un componente eléctrico (miles de horas)}$

$\text{Dist. fund.: } y|\theta \sim E(\theta) \quad \Rightarrow \quad f(y|\theta) = \theta \exp\{-\theta y\}, \quad E[y|\theta] = \frac{1}{\theta}$

$\underline{y} = (y_1, y_2, \dots, y_{10})$

$\text{Dist. a priori: } \theta \sim G(\alpha = 45, \beta = 5)$

$\text{Dist. post: } \theta | \underline{y} \sim G(\alpha_{10} = 55, \beta_{10} = 60,66)$

b. $\Pr\left(\frac{1}{\theta} > 0.1 \mid \underline{y}\right) = \Pr\left(\frac{1}{0.1} > \theta \mid \underline{y}\right) = \Pr(\theta \le 10 \mid \underline{y}) = 0.7832084$

## Priori de Jeffreys

### 11. Principio de invarianza de Jeffreys y ejercicio de distribución exponencial con priori Gamma

![foto 11](fotos/11-261203-WA0177.jpg)

### Principio de invarianza de Jeffreys

- El principio considera que cualquier regla para determinar una distribución a priori debe conducir a un resultado equivalente si se aplica al parámetro transformado.
- La distribución a priori no informativa de Jeffreys es:

$$f(\theta) \propto [J(\theta)]^{1/2}$$

donde $J(\theta)$ es la información de Fisher.

$$J(\theta) = E\left[ \left( \frac{d}{d\theta} \log f(y|\theta) \right)^2 \middle| \theta \right] = -E\left[ \left( \frac{d^2}{d\theta^2} \log f(y|\theta) \right) \middle| \theta \right]$$

---

### Ejercicio

Suponga que $y|\theta \sim E(\theta)$ y que la dist a priori es $G(\alpha, \beta)$. Se observa que $y \ge 100$. Halle la dist posterior $\theta | y \ge 100$. ¿Cuál es la media y la varianza posterior?

**Solución:**

$$f(\theta | y \ge 100) \propto f(y \ge 100|\theta) f(\theta)$$

$$\propto \exp\{-\theta 100\} \theta^{\alpha-1} \exp\{-\beta \theta\}$$

$$\propto \theta^{\alpha-1} \exp\{-(100+\beta)\theta\}$$

$$\theta | y \ge 100 \sim G(\alpha, 100+\beta)$$

$$E[\theta | y \ge 100] = \frac{\alpha}{100+\beta}$$

$$Var[\theta | y \ge 100] = \frac{\alpha}{(100+\beta)^2}$$

### 12. Priori de Jeffreys uniparamétrica y ejercicio de distribución exponencial con priori Gamma

![foto 12](fotos/12-261210-WA0012.jpg)

# Principio de invariancia de Jeffreys

- El principio considera que cualquier regla para... distribución a priori debe conducir a un resultado... se aplica al parámetro transformado.
- La distribución a priori no informativa de Jeffre...

$$f(\theta) \propto [J(\theta)]^{1/2}$$

donde $J(\theta)$ es la información de Fisher.

$$J(\theta) = E\left[ \left(\frac{d}{d\theta} \log f(y|\theta)\right)^2 \Big| \theta \right] = -E\left[ \dots \right]$$

---

## Ejercicio

Suponga que $Y | \theta \sim E(\theta)$ y que la dist. a priori es $G(\alpha, \beta)$. Se observa que $y \geq 100$. Hallar la dist. posterior $\theta | y \geq 100$. ¿Cuál es la media y la varianza posterior?

**Solución:**

$$f(y|\theta) = \theta \exp\{-\theta y\}, \quad y \geq 0$$

$$F(y|\theta) = \begin{cases} 0 & y < 0 \\ 1 - \exp\{-\theta y\} & y \geq 0 \end{cases}$$

$$F(y|\theta) = \Pr(Y \leq y | \theta) = 1 - \exp\{-\theta y\}$$

$$f(\theta | y \geq 100) \propto \Pr(y \geq 100 | \theta) f(\theta)$$

$$= \exp[-100\theta] \, \theta^{\alpha-1} \exp[-\beta \theta]$$

$$= \theta^{\alpha-1} \exp[-(100+\beta)\theta]$$

$$\theta | y \geq 100 \sim G(\alpha, 100+\beta)$$

$$E[\theta | y \geq 100] = \frac{\alpha}{100+\beta}$$

$$\text{Var}[\theta | y \geq 100] = \frac{\alpha}{(100+\beta)^2}$$

### 13. Modelo exponencial con priori Gamma y condicionamiento

![foto 13](fotos/13-261203-WA0179.jpg)

En la pantalla (proyector) se observa parte de la teoría sobre el principio de invarianza y la priori de Jeffreys:
$$J(\theta) = E \left[ \left( \frac{d}{d\theta} \dots \right)^2 \right]$$

En la pizarra se desarrollan los siguientes conceptos y ejercicios:

### Distribución exponencial y su acumulada
$$f(y|\theta) = \theta \exp(-\theta y), \quad y > 0$$

$$F(y|\theta) = 1 - \exp(-\theta y), \quad y > 0$$

$$F^*(y^*|\theta) = f(y \le y^*|\theta) = P(y \le y^*|\theta) = 1 - \exp(-\theta y^*)$$

---

### Ejercicio

Suponga que $y|\theta \sim \text{E}(\theta)$ y que la distribución a priori es $\text{G}(\alpha, \beta)$. Se observa que $y^* \ge 100$. Hallar la distribución posterior $\theta | y^* \ge 100$. ¿Cuál es la media y la varianza posterior?

**Solución:**

$$f(\theta | y^* \ge 100) \propto f(y^* \ge 100 | \theta) f(\theta)$$

$$\propto \exp(-100\theta) \cdot \theta^{\alpha-1} \exp(-\beta\theta)$$

$$\propto \theta^{\alpha-1} \exp(-(100+\beta)\theta)$$

Por lo tanto:
$$\theta | y^* \ge 100 \sim \text{G}(\alpha, 100+\beta)$$

La media posterior es:
$$E[\theta | y^* \ge 100] = \frac{\alpha}{100+\beta}$$

La varianza posterior es:
$$\text{Var}[\theta | y^* \ge 100] = \frac{\alpha}{(100+\beta)^2}$$

### 14. Ejercicio b: Media y varianza posterior dado $y^* = 100$

![foto 14](fotos/14-261203-WA0181.jpg)

b. Suponga que en lugar de $y^* \ge 100$ se observa $y^* = 100$. ¿Cuál es ahora la media y la varianza posterior para $\theta$?

Solución:

$f(\theta | y^* = 100) \propto f(y^* = 100 | \theta) f(\theta)$

$\propto \theta \exp\{-100\theta\} \cdot \theta^{\alpha-1} \exp\{-\beta\theta\}$

$= \theta^{(\alpha+1)-1} \exp\{-(100+\beta)\theta\}$

$\theta | y^* = 100 \sim G(\alpha+1, 100+\beta)$

$E[\theta | y^* = 100] = \frac{\alpha+1}{100+\beta}$

$\operatorname{Var}[\theta | y^* = 100] = \frac{\alpha+1}{(100+\beta)^2}$

## Mixtura de prioris (Ejemplos 11 y 12)

### 15. Mixtura de distribuciones a priori y Ejemplo 11

![foto 15](fotos/15-261203-WA0167.jpg)

Dist fnd : $f(y | \theta)$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n) \to \text{f.v.}$

Dist a priori

$f_1(\theta) \to \text{f.v.} \longrightarrow f_1(\theta | \underline{y})$

$f_2(\theta) \to \text{f.v.} \longrightarrow f_2(\theta | \underline{y})$

$\vdots$

$f_K(\theta) \to \text{f.v.} \longrightarrow f_K(\theta | \underline{y})$

Mixtura de dist a priori

$$f(\theta) = \omega_1 f_1(\theta) + \omega_2 f_2(\theta) + \dots + \omega_K f_K(\theta)$$

Ejemplo 11

$y = \text{Condición del paciente que recibió el tratamiento}$

$$y = \begin{cases} 1 & \text{sobrevive más de } 6 \text{ meses} \\ 0 & \text{caso contrario} \end{cases}$$

1. Dist a priori N.I.J.

$$f(\theta) \propto \theta^{-\frac{1}{2}} (1-\theta)^{-\frac{1}{2}}, \quad 0 < \theta < 1$$

$$\theta \sim \text{Be}\left(\alpha = \frac{1}{2}, \beta = \frac{1}{2}\right)$$

2. $n = 15, \quad \sum_{i=1}^{15} y_i = 9$

Dist posterior: $\theta | \underline{y} \sim \text{Be}\left(\alpha_{15} = 9.5, \beta_{15} = 6.5\right)$

### 16. Distribución predictiva posterior Beta-Binomial, ejercicio 3

![foto 16](fotos/16-261210-WA0018.jpg)

sobrevive más de 6 meses

3. $\underline{\tilde{y}} = (\tilde{y}_1, \tilde{y}_2, \dots, \tilde{y}_5)$ ; $\tilde{y} = \sum_{i=1}^5 \tilde{y}_i$

Dist. predictiva posterior:
$$\tilde{y} | \underline{y} \sim \text{BB}(m = 5, \alpha_{15} = 12, \beta_{15} = 13)$$

$$\Pr(\tilde{y} = 2 | \underline{y}) = 0.2988506$$

### 17. Ejemplo 12. Moneda con imperfecciones

![foto 17](fotos/17-261203-WA0171.jpg)

Ejemplo 12. Moneda con imperfecciones

- Suponga que una moneda se hace girar sobre una mesa y sea $\theta$ la probabilidad de que aparezca cara.
- Dadas las posibles imperfecciones en el borde de la moneda, se podría pensar que $\theta$ es aproximadamente 0.3 ó 0.7.
- Se considera la siguiente distribución a priori:
  $$f(\theta) = \frac{1}{4} \mathcal{B}e_1(6, 14) + \frac{3}{4} \mathcal{B}e_2(7, 3)$$

1. Hallar la distribución posterior asumiendo que en diez lanzamientos de la moneda se observaron 4 caras y 6 sellos.
2. Calcular la probabilidad que $\theta$ se encuentre entre 0.3 y 0.7.

### 18. Mixtura de distribuciones a priori y distribución predictiva (ejercicio 3)

![foto 18](fotos/18-261203-WA0165.jpg)

3 $\tilde{y} = \sum_{i=1}^{5} \tilde{y}_i$

Dist. predictiva posterior:

$\tilde{y} \mid \underline{y} \sim BB(m=5, \alpha_{15} = 9.5, \beta_{15} = 6.5)$

$\Pr(\tilde{y} = 2 \mid \underline{y}) = 0.222168$

Mixtura de dist. a priori:

Dist. fund.: $y \mid \theta \sim B(\theta)$

$\theta \sim Be(\alpha, \beta)$

$0 < \theta < 1$

[Gráficos de funciones de densidad a priori]

$f(\theta) = w_1 Be_1(\alpha_1, \beta_1) + w_2 Be_2(\alpha_2, \beta_2)$

$w_1 + w_2 = 1$

$w_1 > 0$

$w_2 > 0$

## Práctica 2

### 19. Ejercicio 14: distribución predictiva posterior para la suma y media en modelo normal

![foto 19](fotos/19-261203-WA0143.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

14. Suponga que $y = (y_1, \cdots, y_n)$ es una muestra aleatoria de la distribución $\text{normal}(\theta, \sigma^2)$, [ilegible] es un valor conocido, y que $\theta \sim \mathcal{N}(\mu_0, \tau_0^2)$.
a. Hallar la distribución predictiva posterior para la suma en una muestra de $m$ observaciones.
<u>Respuesta</u>: $\mathcal{N}(m\mu_n, m^2\tau_n^2 + m\sigma^2)$.
b. Hallar la distribución predictiva posterior para la media en una muestra de $m$ observaciones.
<u>Respuesta</u>: $\mathcal{N}\left(\mu_n, \tau_n^2 + \frac{\sigma^2}{m}\right)$.

### 20. Ejercicio 15 y 16: Distribución predictiva posterior y priori de Jeffreys

![foto 20](fotos/20-261203-WA0148.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Respuesta: $\mathcal{N}\left(\mu_n, \tau_n + \frac{\sigma^2}{m}\right)$.

15. Suponga que $y = (y_1, \cdots, y_n)$ es una muestra aleatoria de la distribución $\text{normal}(\theta, \sigma^2)$, donde $\theta$ es un valor conocido, y que $\sigma^2 \sim \chi^2 \text{ inversa escalada}(\nu_0, \sigma_0^2)$.
   a. Hallar la distribución predictiva posterior para una nueva observación. Respuesta: $\mathcal{T}_{\nu_n}(\theta, \sigma_n^2)$.
   b. Hallar la distribución predictiva posterior para la suma en una muestra de $m$ nuevas observaciones. Respuesta: $\mathcal{T}_{\nu_n}(m\theta, m\sigma_n^2)$.
16. Hallar la distribución a priori no informativa de Jeffreys para el parámetro de las siguientes distribuciones:
[ilegible]

### 21. Priori de Jeffreys para la distribución Normal con media desconocida y varianza conocida (PD2, P16c)

![foto 21](fotos/21-261210-WA0008.jpg)

PD2
P16
c) $y \mid \mu \sim N(\mu, \sigma^2)$ ($\sigma^2$ conocido)

$\log f = \log \frac{1}{\sqrt{2\pi}\sigma} + \log \exp\left\{ -\frac{1}{2\sigma^2} (y-\mu)^2 \right\} = \log \frac{1}{\sqrt{2\pi}\sigma} - \frac{1}{2\sigma^2} (y-\mu)^2$

$\frac{d \log f}{d\mu} = -\frac{1}{2\sigma^2} \cdot 2(y-\mu)(-1) = \frac{y-\mu}{\sigma^2}$

$\frac{d^2 \log f}{d\mu^2} = -\frac{1}{\sigma^2}$

$J(\mu) = -E\left[ -\frac{1}{\sigma^2} \mid \mu \right] = \frac{1}{\sigma^2}$

la dist. a priori NIJ:

$f(\mu) \propto \left[ \frac{1}{\sigma^2} \right]^{-\frac{1}{2}}$

$f(\mu) \propto 1 \longrightarrow \text{dist. impropia}$

¿ $f(\mu) = k$ ; $\mu \in \mathbb{R}$ ?

### 22. Ejercicio 26: Modelo Poisson con priori de mixtura Gamma

![foto 22](fotos/22-261021-WA0042.jpg)

26. El número de accidentes de tránsito semanales ocurridos en el distrito de La Molina tiene distribución de Poisson con parámetro $\theta$. Se decide utilizar a priori una mezcla de las distribuciones $\text{gamma}(8, 2)$ y $\text{gamma}(9, 3)$ considerando que la segunda distribución tiene la mitad del peso asignado a la primera distribución.
a. Hallar la distribución posterior considerando que en una muestra de 20 semanas se observaron en total 8 accidentes. Sugerencia: usar $y \leftarrow 8$ y $t \leftarrow 20$.
b. Calcular la probabilidad posterior que el número promedio de accidentes de tránsito en el distrito sea menor de $0.6$. Respuesta: $0.2373705$
c. Obtener la probabilidad que en, una nueva semana, el número de accidentes de tránsito sea menor de $2$. Respuesta: $0.8301389$

$y = \text{Número de accidentes de tránsito por semana}$

Dist. fnd.: $y | \theta \sim \mathcal{P}(\theta)$
$n = 20$, $\sum_{i=1}^{20} y_i = 8$

Dist. a priori: $f(\theta) = \frac{2}{3} G_1(8, 2) + \frac{1}{3} G_2(9, 3)$

Dist. posterior: $f(\theta | \underline{y}) = 0.3785727 \, G_1(16, 22) + 0.6214273 \, G_2(17, 23)$

```R
> poisson.gamma.mix(probs, gammapar, data)
$probs
  gamma.par1 gamma.par2
   0.3785727  0.6214273

$gammapar
       [,1] [,2]
gamma.par1   16   22
gamma.par2   17   23
```

b. $Pr(\theta \le 0.6 | \underline{y}) = 0.2373705$

```R
> 0.3785727*pgamma(0.6, shape = 16, rate = 22) +
+ 0.6214273*pgamma(0.6, shape = 17, rate = 23)
[1] 0.2373705
```

c. $\tilde{y} = \tilde{y}_i$

Dist. pred. post:
$f(\tilde{y} | \underline{y}) = 0.3785727 \, BN_1(16, 22) + 0.6214273 \, BN_2(17, 23)$

$Pr(\tilde{y} < 2 | \underline{y}) = Pr(\tilde{y} \le 1 | \underline{y}) = 0.8301389$

```R
> 0.3785727*pnbinom(1, size = 16, prob = 22/(1 + 22)) +
+ 0.6214273*pnbinom(1, size = 17, prob = 23/(1 + 23))
[1] 0.8301389
```

### 23. Ejercicio 27: Modelo Poisson con priori mixtura Gamma

![foto 23](fotos/23-261021-WA0041.jpg)

27. El número de vehículos atendidos diariamente en un centro de inspección técnica tiene distribución de Poisson con parámetro $\theta$. Se considera que la distribución a priori es una mixtura de las distribuciones $\text{gamma}(27, 3)$ y $\text{gamma}(16, 2)$ con pesos proporcionales a 2 y 8 respectivamente. Se elige una muestra de 8 días y debido a una complicación con el personal encargado de recoger la información, no se pudo registrar el número de vehículos atendidos los días 4 y 5, pero se sabe que en total fueron 15. Los resultados obtenidos se presentan a continuación:

| Día | 1 | 2 | 3 | 4 y 5 | 6 | 7 | 8 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Vehículos atendidos | 4 | 1 | 5 | 15 | 5 | 5 | 5 |

a. Hallar la distribución posterior para $\theta$.
b. Calcular la probabilidad posterior que el número promedio de vehículos atendidos diariamente se encuentre entre 3 y 6. Respuesta: 0.6987234
c. Obtener la probabilidad de atender más de 23 vehículos en una nueva muestra de cinco semanas. Respuesta: 0.754865

$a.$
$y = \text{Número de vehículos atendidos por día.}$

$\text{Dist. fnd: } y | \theta \sim \mathcal{P}(\theta), \quad n = 8$

$\underline{y} = (y_1, y_2, y_3, y_4-y_5, y_6, y_7, y_8)$
$\begin{matrix} 4 & 1 & 5 & 15 & 5 & 5 & 5 \end{matrix}$

$\text{Dist. a priori: } f(\theta) = 0.2 \, \mathcal{G}_1(27, 3) + 0.8 \, \mathcal{G}_2(16, 2)$

$\text{Dist. posterior: } f(\theta | \underline{y}) = 0.0638064 \, \mathcal{G}_1(67, 11) + 0.9361936 \, \mathcal{G}_2(56, 10)$

```r
> poisson.gamma.mix(probs, gammapar, data)
$probs
  gamma.par1 gamma.par2
0.06380634 0.93619366

$gammapar
          [,1] [,2]
gamma.par1   67   11
gamma.par2   56   10
```

$b.$
$\Pr(3 \le \theta \le 6 | \underline{y}) = 0.6987234$

```r
> (0.06380634 * pgamma(6, shape = 67, rate = 11) +
+  0.93619366 * pgamma(6, shape = 56, rate = 10)) -
+ (0.06380634 * pgamma(3, shape = 67, rate = 11) +
+  0.93619366 * pgamma(3, shape = 56, rate = 10))
[1] 0.6987234
```

$c.$
$\tilde{y} = \sum_{i=1}^{5} y_i$

$\text{Dist. pred. post:}$
$f(\tilde{y} | \underline{y}) = 0.0638064 \, \text{BN}_1\left(67, \frac{11}{5}\right) + 0.9361936 \, \text{BN}_2\left(56, \frac{10}{2}\right)$

$\Pr(\tilde{y} > 23 | \underline{y}) = 1 - \Pr(\tilde{y} \le 23 | \underline{y}) = 0.754865$

```r
> 1 - (0.06380634 * pnbinom(23, size = 67, prob = (11/5)/(1 + 11/5)) +
+      0.93619366 * pnbinom(23, size = 56, prob = 2/(1 + 2)))
[1] 0.754865
```

### 24. Ejercicio 30: Modelo normal con mixtura a priori (LearnBayes)

![foto 24](fotos/24-261021-WA0040.jpg)

30. Suponga que los gastos de las personas en navidad de un distrito tienen distribución normal con una desviación estándar de 300 soles. Se considera a priori que el gasto promedio está definido por una mezcla de distribuciones a priori: normal con media 1500 soles y desviación estándar 200 soles y normal con media 1000 soles y desviación estándar 100 soles. Se sabe que el $60\%$ de los gastos de las personas están relacionadas con la primera distribución. En una muestra de diez personas en ese distrito se obtuvieron los siguientes resultados (en miles de soles):

$$\begin{array}{|c|c|c|c|c|c|c|c|c|c|}
\hline
1.25 & 1.01 & 0.98 & 1.30 & 1.15 & 0.85 & 1.43 & 1.05 & 1.30 & 0.80 \\
\hline
\end{array}$$

a. Hallar la distribución posterior para la media. Sugerencia: La función `normal.normal.mix` de la librería `LearnBayes` considera el vector: $\text{data} \leftarrow c(\bar{y}, \frac{\sigma}{\sqrt{n}})$
b. Calcular la probabilidad posterior que el gasto promedio de las personas en este distrito sea mayor de 1100 soles. Respuesta: 0.3975602

---

```r
> normal.normal.mix(probs, normalpar, data)
$probs
normal.par1 normal.par2
  0.2185249   0.7814751

$normalpar
            post.mean     post.var
normal.par1  1.183265 0.007346939
normal.par2  1.058947 0.004736842
```

a. 
$y = \text{gastos de las personas en navidad (miles de soles)}$

$\text{Dist. fund:} \quad y \mid \theta \sim N(\theta, \sigma^2 = 0.3^2), \quad n = 10$

$\text{Dist. a priori:} \quad f(\theta) = 0.6 \, N_1(1.5, 0.2^2) + 0.4 \, N_2(1.0, 0.1^2)$

$\text{Dist. posterior:} \quad f(\theta \mid \underline{y}) = 0.2185249 \, N_1(1.183265, 0.007346939) + 0.7814751 \, N_2(1.058947, 0.004736842)$

b. 
$\Pr(\theta > 1.1 \mid \underline{y}) = 1 - \Pr(\theta \le 1.1 \mid \underline{y}) = 0.3975602$

```r
> 0.2185249*pnorm(1.1, 1.183265, sqrt(0.007346939), lower.tail = F) +
+ 0.7814751*pnorm(1.1, 1.058947, sqrt(0.004736842), lower.tail = F)
[1] 0.3975602
```

c. Supóngase que una persona realizará sus compras la próxima semana. ¿Cuál es la probabilidad que gaste menos de 1008 soles?

$\tilde{y} = \tilde{y}_i$

$\text{Dist. predictiva posterior:}$

$f(\tilde{y} \mid \underline{y}) = 0.2185249 \, N_1\left(1.183265, \, 0.007346939 + 0.3^2\right) + 0.7814751 \, N_2\left(1.058947, \, 0.004736842 + 0.3^2\right)$

$\Pr(\tilde{y} \le 1.008 \mid \underline{y}) = 0.4021169$

```r
> 0.2185249*pnorm(1.008, 1.183265, sqrt(0.007346939 + 0.3**2)) +
+ 0.7814751*pnorm(1.008, 1.058947, sqrt(0.004736842 + 0.3**2))
[1] 0.4021169
```

## Otros ejercicios resueltos

### 25. Distribución predictiva y propiedades para el modelo Bernoulli-Beta

![foto 25](fotos/25-261203-WA0240.jpg)

$$f(\tilde{y}|\underline{y}) = \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \cdot \frac{\tilde{y}^{\tilde{y}}}{\tilde{y}!} \left[ \frac{\Gamma(\tilde{y}+\alpha_n)}{(\tilde{\tau}+\beta_n)^{\tilde{y}+\alpha_n}} \right] ; \quad \tilde{y} = 0, 1, 2, \dots$$

$$= \frac{\Gamma(\tilde{y}+\alpha_n)}{\Gamma(\alpha_n)\tilde{y}!} \left( \frac{\tilde{\tau}}{\tilde{\tau}+\beta_n} \right)^{\tilde{y}} \left( \frac{\beta_n}{\tilde{\tau}+\beta_n} \right)^{\alpha_n}$$

$$= \frac{\Gamma(\tilde{y}+\alpha_n)}{\Gamma(\alpha_n)\tilde{y}!} \left( \frac{\frac{\beta_n}{\tilde{\tau}}}{1 + \frac{\beta_n}{\tilde{\tau}}} \right)^{\tilde{y}} \left( \frac{1}{1 + \frac{\beta_n}{\tilde{\tau}}} \right)^{\alpha_n}$$

$$\text{P.5}: \quad \text{Dist. pred}: y|\theta \sim \mathcal{B}(\theta)$$
$$\llcorner \quad \underline{y} = (y_1, y_2, \dots, y_n) \quad \sum_{i=1}^n y_i = k$$

$$\text{Dist. a priori}: \quad \theta \sim U(\alpha=0, \beta=1)$$
$$\theta \sim \mathcal{BE}(\alpha=1, \beta=1)$$

$$\text{Dist. posterior}: \quad f(\theta|\underline{y}) \propto \theta^{\sum_{i=1}^n y_i} (1-\theta)^{n - \sum_{i=1}^n y_i}$$

$$\theta|\underline{y} \sim \mathcal{BE}(\alpha_n=k+1, \beta_n=n-k+1)$$

$$\text{Var}(\theta) = \frac{1}{12}$$

$$\text{Var}(\theta|\underline{y}) = \frac{\alpha_n \beta_n}{(\alpha_n+\beta_n)^2(\alpha_n+\beta_n+1)}$$

$$\text{Var}(\theta|\underline{y}) = \frac{\alpha_n \beta_n}{(\alpha_n+\beta_n)^2(n+3)}$$

$$\text{Media armónica}(\alpha_n, \beta_n) = \frac{2\alpha_n \beta_n}{\alpha_n+\beta_n}$$

$$\text{Media aritmética}(\alpha_n, \beta_n) = \frac{\alpha_n+\beta_n}{2}$$

$$\frac{2\alpha_n \beta_n}{\alpha_n+\beta_n} \le \frac{\alpha_n+\beta_n}{2}$$

$$\frac{\alpha_n \beta_n}{(\alpha_n+\beta_n)^2} \le \frac{1}{4} \dots (1)$$

$$n+3 > 3 \quad \text{ent} \quad \frac{1}{n+3} < \frac{1}{3} \dots (2)$$

### 26. Modelo con distribución a priori Gamma Inversa y distribución posterior conjugada

![foto 26](fotos/26-261203-WA0086.jpg)

b. Dist. a priori: $\theta \sim GI(\alpha, \beta)$

$$f(\theta) = \frac{\beta^\alpha}{\Gamma(\alpha)} \theta^{-(\alpha+1)} \exp\left\{ -\frac{\beta}{\theta} \right\} , \quad \theta > 0$$

$$f(\theta) \propto \theta^{-(\alpha+1)} \exp\left\{ -\frac{\beta}{\theta} \right\}$$

Dist. posterior:

$$f(\theta|\underline{y}) \propto L(\theta|\underline{y}) \cdot f(\theta)$$

$$\propto \theta^{-n} \exp\left\{ -\frac{\sum_{i=1}^n y_i}{\theta} \right\} \cdot \theta^{-(\alpha+1)} \exp\left\{ -\frac{\beta}{\theta} \right\}$$

$$\propto \theta^{-(n+\alpha+1)} \exp\left\{ -\frac{\sum_{i=1}^n y_i + \beta}{\theta} \right\}$$

$$\theta|\underline{y} \sim GI\left(\alpha_n = n+\alpha, \beta_n = \sum_{i=1}^n y_i + \beta\right)$$

*(Pantalla lateral derecha)*:

... y que la distr...
a. Hallar la...
b. Obtener...
c. Hallar la...
d. Sea $\tilde{w} = \dots$
e. Sea $\tilde{z} = \dots$

12. Suponga que ...

### 27. Modelo Laplace y distribución posterior con priori Gamma Inversa

![foto 27](fotos/27-261203-WA0133.jpg)

Dist. muestro: $f(y|\theta) = \frac{1}{2\theta} \exp\left\{-\frac{|y|}{\theta}\right\}, y \in \mathbb{R}$

$$\hookrightarrow y = (y_1, y_2, \dots, y_n)$$

$$L(\theta|y) = \frac{1}{2\theta} \exp\left\{-\frac{|y_1|}{\theta}\right\} \dots \frac{1}{2\theta} \exp\left\{-\frac{|y_n|}{\theta}\right\}$$

$$L(\theta|y) = \frac{1}{2^n} \left(\frac{1}{\theta}\right)^n \exp\left\{-\sum_{i=1}^n \frac{|y_i|}{\theta}\right\}$$

F.V $\quad L(\theta|y) \propto \left(\frac{1}{\theta}\right)^n \exp\left\{-\sum_{i=1}^n \frac{|y_i|}{\theta}\right\}$

Dist. Apriori: $f(\theta) = \frac{\beta^\alpha}{\Gamma(\alpha)} \theta^{-(\alpha+1)} \exp\left\{-\frac{\beta}{\theta}\right\}, \theta > 0$

$$f(\theta) \propto \theta^{-(\alpha+1)} \exp\left\{-\frac{\beta}{\theta}\right\}, \theta > 0$$

Dist. posterior:

$$f(\theta|y) \propto L(\theta|y) f(\theta)$$

$$\underbrace{\theta^{-n} \exp\left\{-\sum_{i=1}^n \frac{|y_i|}{\theta}\right\} \cdot \theta^{-(\alpha+1)} \exp\left\{-\frac{\beta}{\theta}\right\}}_{\text{}}$$

$$f(\theta|y) \propto \theta^{-(n+\alpha+1)} \exp\left\{-\frac{1}{\theta}\left(\sum_{i=1}^n |y_i| + \beta\right)\right\}$$

$$\theta|y \sim GI\left(\alpha_n = n+\alpha, \beta_n = \sum_{i=1}^n |y_i| + \beta\right)$$

$09:20 - 09:40$

### 28. Problema 1 sobre modelo de mezcla y probabilidad a posteriori

![foto 28](fotos/28-261203-WA0147.jpg)

P.1.

a. 
$$f(y) = \frac{0.5}{\sqrt{\pi}} \frac{\exp\left\{-\frac{1}{y-2}\right\}}{(y-2)^{3/2}} + \frac{0.3}{\sqrt{\pi}} \frac{\exp\left\{-\frac{1}{y-4}\right\}}{(y-4)^{3/2}} + \frac{0.2}{\sqrt{\pi}} \frac{\exp\left\{-\frac{1}{y-6}\right\}}{(y-6)^{3/2}}$$
$$\underbrace{\hspace{4.5cm}}_{f_1(y)} \underbrace{\hspace{4.5cm}}_{f_2(y)} \underbrace{\hspace{4.5cm}}_{f_3(y)}$$

b.
$$f(\mu|y) = \begin{cases} 
\frac{f_1(y)}{f(y)} & \mu=2 \\ 
\frac{f_2(y)}{f(y)} & \mu=4 \\ 
\frac{f_3(y)}{f(y)} & \mu=6 
\end{cases}$$

c.
$$\Pr(\mu=4|y=8) = 0.2894708$$

### 29. Ejercicios de modelos de un parámetro (Problemas 2 y 3)

![foto 29](fotos/29-261203-WA0146.jpg)

## P.2

a. **Dist. fund:** $f(y \mid \sigma) = \sqrt{\frac{\sigma}{2\pi}} \frac{\exp\left\{-\frac{\sigma}{2(y-2)}\right\}}{(y-2)^{3/2}} \; ; y > 2$

**F.V.:** $f(\sigma \mid \underline{y}) \propto \sigma^{\frac{n}{2}} \exp\left\{ -\frac{\sigma}{2} \sum_{i=1}^n \frac{1}{y_i-2} \right\}$

**Dist. a priori:** $f(\sigma) \propto \sigma^{\alpha-1} \exp\{-\beta \sigma\}$

**Dist. posterior:** $\sigma \mid \underline{y} \sim \mathcal{G}\left(\alpha_n = \frac{n}{2}+\alpha, \beta_n = \beta + \frac{1}{2} \sum_{i=1}^n \frac{1}{y_i-2}\right)$

---

## P.3

$y = \text{Condición sobre la muestra de agua}$

$y = \begin{cases} 1 & \text{presenta concentración superior al límite} \\ 0 & \text{caso contrario} \end{cases}$

**Dist. fund:** $y \mid \theta \sim \mathcal{B}(\theta)$

$n = 60, \quad \sum_{i=1}^{60} y_i = 18$

**Dist. a priori:** $\theta \sim \mathcal{BE}(\alpha=6, \beta=14)$

**Dist. posterior:** 
$\theta \mid \underline{y} \sim \mathcal{BE}(\alpha_{60} = 24, \beta_{60} = 56)$

b. $\tilde{y} = \sum_{i=1}^8 \tilde{y}_i$

**Dist. predictiva posterior:**
$\tilde{y} \mid \underline{y} \sim \mathcal{BB}(m=8, \alpha_{60}, \beta_{60})$

$\Pr(\tilde{y}=2 \mid \underline{y}) = 0.2430098612$

---

## Pantalla (Proyección)

14. Suponga que $y = \dots$ es un valor cono...
    a. Hallar la di... Respuesta: ...
    b. Hallar la di... Respuesta: ...

15. Suponga que $y = \dots$ es un valor cono...
    a. Hallar la d... Respuesta: ...
    b. Hallar la ... Respuesta: ...

16. Hallar las distribuciones...
    a. $y \mid \theta \sim \mathcal{B}(\theta)$
    b. $y \mid \theta \sim \mathcal{P}(\theta)$
    c. $y \mid \mu \sim \mathcal{N}(\mu, \sigma^2)$
    d. $y \mid \sigma^2 \sim \mathcal{N}(\mu, \sigma^2)$
    e. $y \mid \lambda \sim \mathcal{E}(\lambda)$

### 30. Problema 3: Priori de Jeffreys y distribución a posteriori para la escala de la distribución Laplace

![foto 30](fotos/30-261203-WA0210.jpg)

P3.

a) 
$$f(y|\sigma) = \frac{1}{2\sigma} \exp\left\{ - \frac{|y-\mu|}{\sigma} \right\}$$

$$\log f = -\log \sigma - \log 2 - \frac{|y-\mu|}{\sigma}$$

$$\frac{d \log f}{d\sigma} = -\frac{1}{\sigma} + \frac{|y-\mu|}{\sigma^2}$$

$$\frac{d^2 \log f}{d\sigma^2} = \frac{1}{\sigma^2} - \frac{2|y-\mu|}{\sigma^3}$$

$$J(\sigma) = -\frac{1}{\sigma^2} + \frac{2}{\sigma^3} E[|y-\mu|]$$

1. $w = |y-\mu|, \quad w > 0$

2. Caso 1: $|y-\mu| \ge 0$
$$w = y - \mu$$
$$y = w + \mu$$
$$J_1 = 1$$

3. Caso 2: $|y-\mu| < 0$
$$w = \mu - y$$
$$y = \mu - w$$
$$J_2 = -1$$

4. 
$$f(w|\sigma) = |1| \frac{1}{2\sigma} \exp\left\{ - \frac{w}{\sigma} \right\} I_{(0,\infty)}(w) + |-1| \frac{1}{2\sigma} \exp\left\{ - \frac{w}{\sigma} \right\} I_{(0,\infty)}(w)$$

$$f(w|\sigma) = \frac{1}{\sigma} \exp\left\{ - \frac{w}{\sigma} \right\}, \quad w > 0$$

$$w|\sigma \sim \mathcal{E}\left(\frac{1}{\sigma}\right)$$

$$J(\sigma) = -\frac{1}{\sigma^2} + \frac{2\sigma}{\sigma^3} = \frac{1}{\sigma^2}$$

$$f(\sigma) \propto \sigma^{-1}$$

b)
$$\sigma|\underline{y} \sim \mathcal{GI}\left(\alpha_n = n, \beta_n = \sum_{i=1}^n |y_i - \mu|\right)$$

### 31. Ejercicio 4: Modelo Bernoulli con priori de mixtura y distribución predictiva posterior

![foto 31](fotos/31-261203-WA0211.jpg)

P.4:

$$y = \begin{cases} 0 & \text{no resistente al antibiótico} \\ 1 & \text{resistente al antibiótico} \end{cases}$$

a. $y = \text{condición de las bacterias}, \quad n = 20, \quad \sum_{i=1}^{20} y_i = 9$

$\text{Dist. fund:} \quad y|\theta \sim \mathcal{B}(\theta)$

$\text{Dist. a priori:} \quad f(\theta) = 0.7 \, \text{BE}_1(5, 15) + 0.3 \, \text{BE}_2(12, 4)$

$\text{Dist. posterior:} \quad f(\theta|y) = 0.8514539 \, \text{BE}_1(14, 26) + 0.1485461 \, \text{BE}_2(21, 15)$

$\Pr(\theta < 0.3 | y) = 0.2216506$

b. $\tilde{y} = \sum_{i=1}^{10} \tilde{y}_i$

$\underline{\text{Dist. pred. posterior:}}$

$f(\tilde{y}|y) = 0.8514539 \, \text{BB}_1(10, 14, 26) + 0.1485461 \, \text{BB}_2(10, 21, 15)$

$\Pr(\tilde{y} \ge 5 | y) = 0.1886222$

### 32. Modelos de un parámetro: Normal con varianza desconocida y Exponencial (P.1 y P.2)

![foto 32](fotos/32-261203-WA0208.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

**P.1**
a. $y = \text{tiempo de respuesta (segundos) de una API crítica}$

$\text{Dist. pred.}: y \mid \sigma^2 \sim N(\theta = 0.2, \sigma^2)$

$\text{Dist. a priori}: \sigma^2 \sim \chi_{inv}^2 (\nu_0 = 5, \sigma_0^2 = 0.004)$

$\text{Dist. posterior}: \sigma^2 \mid \underline{y} \sim \chi_{inv}^2 (\nu_{16} = 21, \sigma_{16}^2 = 0.0009595714)$

b. $\Pr(\sigma < 0.03 \mid \underline{y}) = 0.3773425$

c. $\tilde{y} = \sum_{i=1}^5 \tilde{y}_i \quad \text{Dist. predictiva post}: \tilde{y} \mid \underline{y} \sim t_{\nu_{16}}(50, 5\sigma_{16}^2)$

$\Pr(\tilde{y} > 1.005 \mid \underline{y}) = 0.47715689$

**P.2**
a. $y = \text{tiempo (unids de horas) que un microservicio permanece [ilegible]}$

$\text{Dist. pred.}: y \mid \lambda \sim E(\lambda)$

$\text{Dist. a priori}: \lambda \sim G(\alpha_0 = 6, \beta = 2)$

$\text{Dist. post.}: \lambda \mid \underline{y} \sim G(\alpha_{10} = 16, \beta_{10} = 42.1)$

b. $\Pr(0.2 < \lambda < 0.5 \mid \underline{y}) = 0.8781076$

c. $\tilde{y} = \sum_{i=1}^5 \tilde{y}_i \quad \text{Dist. pred. post.}: \tilde{z} = \frac{\tilde{y}}{\beta_{10}} \sim \text{Bp}(m = 5, d_{10} = 16)$

$\Pr(12 < \tilde{y} < 25 \mid \underline{y}) = 0.4517463$
