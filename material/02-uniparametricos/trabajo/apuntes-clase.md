# Modelos uniparamétricos: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Modelo Bernoulli

### 1. Modelos uniparamétricos y Modelo de Bernoulli

![foto 1](../fotos/01-261210-WA0037.jpg)

Modelos uniparamétricos:
1. Bernoulli $\checkmark$
2. Normal
3. Poisson $\checkmark$
4. Exponencial

Modelo de Bernoulli

Dist. fund. (muestreo): $f(y|\theta) = \theta^y (1-\theta)^{1-y} \quad ; \quad y = 0, 1$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

FV: $L(\theta|\underline{y}) = \theta^{y_1}(1-\theta)^{1-y_1} \dots \theta^{y_n}(1-\theta)^{1-y_n} = \theta^{\sum_{i=1}^n y_i} (1-\theta)^{n - \sum_{i=1}^n y_i}$

Dist. a priori: $\theta \sim BE(\alpha, \beta)$

$f(\theta) \propto \theta^{\alpha-1} (1-\theta)^{\beta-1}$

Dist. posterior: $f(\theta|\underline{y}) \propto L(\theta|\underline{y})f(\theta)$

### 2. Ejemplo 6: Condición del paciente (Modelo Bernoulli-Beta)

![foto 2](../fotos/02-261210-WA0033.jpg)

$f(\theta | \underline{y}) \propto \theta^{\sum_{i=1}^{n} y_i} (1 - \theta)^{n - \sum_{i=1}^{n} y_i} \cdot \theta^{\alpha - 1} (1 - \theta)^{\beta - 1}$
$\propto \theta^{\sum_{i=1}^{n} y_i + \alpha - 1} (1 - \theta)^{n - \sum_{i=1}^{n} y_i + \beta - 1}$

$\theta | \underline{y} \sim \text{BE}\left(\alpha_n = \sum_{i=1}^{n} y_i + \alpha, \beta_n = n - \sum_{i=1}^{n} y_i + \beta\right)$

Ejemplo 6:
$y = \text{Condición del paciente}$
$y = \begin{cases} 0, & \text{no sobrevive más de 6 meses} \\ 1, & \text{sobrevive más de 6 meses} \end{cases}$

1. 
$\text{Dist. fund.: } y | \theta \sim \text{B}(\theta)$
$\hookrightarrow n = 15, \quad \sum_{i=1}^{15} y_i = 9$

$\text{Dist. a priori: } \theta \sim \text{BE}(\alpha = 3, \beta = 7)$

$\text{Dist. posterior: } \theta | \underline{y} \sim \text{BE}(\alpha_{15} = 12, \beta_{15} = 13)$

2. 
$\text{Pr}(\theta > 0.6 | \underline{y}) = 1 - \text{Pr}(\theta \le 0.6 | \underline{y}) = 0.1142651$

### 3. Esperanza y varianza de la distribución Beta

![foto 3](../fotos/03-261210-WA0061.jpg)

$Z \sim \mathcal{Be}(\alpha, \beta)$

$E[z^m (1-z)^n] = \int_{z=0}^{1} z^m (1-z)^n \frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)} z^{\alpha-1} (1-z)^{\beta-1} dz$

$= \frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)} \int_{z=0}^{1} z^{(m+\alpha)-1} (1-z)^{(n+\beta)-1} dz$

$= \frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)} \frac{\Gamma(m+\alpha)\Gamma(n+\beta)}{\Gamma(m+\alpha+n+\beta)}$

$E[z] = E[z^1 (1-z)^0] = \frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)} \frac{\Gamma(\alpha+1)\Gamma(\beta)}{\Gamma(\alpha+\beta+1)} = \frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)} \frac{\alpha\Gamma(\alpha)\Gamma(\beta)}{(\alpha+\beta)\Gamma(\alpha+\beta)} = \frac{\alpha}{\alpha+\beta}$

$\text{Var}[z] = E[z^2] - (E[z])^2 = \frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$

## Modelo Poisson (Ejemplo 9)

### 4. Modelo Poisson (distribución muestral, función de verosimilitud, priori Gamma y distribución a posteriori)

![foto 4](../fotos/04-261210-WA0046.jpg)

Modelo Poisson

- Dist. fund. (muestreo): $y|\theta \sim \mathcal{P}(\theta)$, \quad $f(y|\theta) = \frac{\theta^y \exp\{-\theta\}}{y!}$, \quad $y = 0, 1, 2, \dots$
  $\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

- F.V.: $L(\theta|\underline{y}) = \frac{\theta^{y_1}\exp\{-\theta\}}{y_1!} \cdots \frac{\theta^{y_n}\exp\{-\theta\}}{y_n!} = \frac{\theta^{\sum_{i=1}^n y_i}\exp\{-n\theta\}}{\prod_{i=1}^n y_i!}$
  $L(\theta|\underline{y}) \propto \theta^{\sum_{i=1}^n y_i} \exp\{-n\theta\}$

- Dist. a priori: $\theta \sim \mathcal{G}(\alpha, \beta)$
  $f(\theta) = \frac{\beta^\alpha}{\Gamma(\alpha)} \theta^{\alpha-1} \exp\{-\beta\theta\}$

- Dist. posterior: $f(\theta|\underline{y}) \propto L(\theta|\underline{y}) f(\theta)$
  $f(\theta|\underline{y}) \propto \theta^{\sum_{i=1}^n y_i} \exp\{-n\theta\} \cdot \theta^{\alpha-1} \exp\{-\beta\theta\}$
  $= \theta^{\sum_{i=1}^n y_i + \alpha - 1} \exp\{-(n+\beta)\theta\}$
  $\theta|\underline{y} \sim \mathcal{G}\left(\alpha_n = \sum_{i=1}^n y_i + \alpha, \beta_n = n+\beta\right)$

### 5. Ejemplo 9: Modelo Poisson-Gamma, distribución a priori, posterior y predictiva posterior

![foto 5](../fotos/05-261210-WA0070.jpg)

Ejemplo 9:
$y = \text{número de incendios semanales}$

Dist. fund. (muestreo): $y | \theta \sim \mathcal{P}(\theta)$
$n = 10, \quad \sum_{i=1}^{10} y_i = 4$

Dist. a priori: $\theta \sim G(\alpha = 2, \beta = 1)$

Dist. posterior: $\theta | \underline{y} \sim G(\alpha_{10} = 6, \beta_{10} = 11)$

$\mathbb{P}(\theta \leqslant 1 | \underline{y}) = 0.9624802$

Dist. predictiva posterior:

Dist. fund. (muestreo): $y | \theta \sim \mathcal{P}(\theta)$
$\underline{\tilde{y}} = (\tilde{y}_1, \tilde{y}_2, \ldots, \tilde{y}_m)$
$\tilde{y} = \tilde{y}_i \quad \text{ant.} \quad \tilde{y} | \theta \sim \mathcal{P}(\theta)$

$$f(\tilde{y} | \underline{y}) = \int_0^\infty f(\tilde{y} | \theta) f(\theta | \underline{y}) \, d\theta$$

$$= \int_0^\infty \frac{\theta^{\tilde{y}} \exp(-\theta)}{\tilde{y}!} \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \theta^{\alpha_n - 1} \exp(-\beta_n \theta) \, d\theta$$

$$= \frac{\beta_n^{\alpha_n}}{\tilde{y}! \Gamma(\alpha_n)} \frac{\Gamma(\alpha^*)}{\left(\beta^*\right)^{\alpha^*}} \underbrace{\int_0^\infty \frac{\left(\beta^*\right)^{\alpha^^*}}{\Gamma(\alpha^*)} \theta^{\tilde{y} + \alpha_n - 1} \exp(-(1 + \beta_n) \theta) \, d\theta}_{1}$$

$$f(\tilde{y} | \underline{y}) = \frac{\beta_n^{\alpha_n}}{\tilde{y}! \Gamma(\alpha_n)} \frac{\Gamma(\tilde{y} + \alpha_n)}{(1 + \beta_n)^{\tilde{y} + \alpha_n}}, \quad \tilde{y} = 0, 1, 2, \ldots$$

$$f(\tilde{y} | \underline{y}) = \frac{\Gamma(\tilde{y} + \alpha_n)}{\tilde{y}! \Gamma(\alpha_n)} \left(\frac{\beta_n}{1 + \beta_n}\right)^{\alpha_n} \left(\frac{1}{1 + \beta_n}\right)^{\tilde{y}}$$

$$f(\tilde{y} | \underline{y}) = \binom{\tilde{y} + \alpha_n - 1}{\alpha_n - 1} \left(\frac{\beta_n}{1 + \beta_n}\right)^{\alpha_n} \left(\frac{1}{1 + \beta_n}\right)^{\tilde{y}}, \quad \tilde{y} | \underline{y} \sim BN(\alpha_n, \beta_n)$$

### 6. Distribución predictiva a posteriori

![foto 6](../fotos/06-261210-WA0091.jpg)

Dist predictiva post $\tilde{y} = \sum_{i=1}^{m} y_i$ ant $\tilde{y} \mid \theta \sim G(m, \theta)$

$$f(\tilde{y} \mid \underline{y}) = \int_{0}^{\infty} f(\tilde{y} \mid \theta) f(\theta \mid \underline{y}) \, d\theta = \int_{0}^{\infty} \frac{\theta^m}{\Gamma(m)} \tilde{y}^{m-1} \exp\{-\theta\tilde{y}\} \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \theta^{\alpha_n-1} \exp\{-\beta_n \theta\} \, d\theta$$

$$= \frac{\tilde{y}^{m-1}}{\Gamma(m)} \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \int_{0}^{\infty} \theta^{m + \alpha_n - 1} \exp\{-(\tilde{y} + \beta_n)\theta\} \, d\theta$$

$$f(\tilde{y} \mid \underline{y}) = \frac{\tilde{y}^{m-1}}{\Gamma(m)} \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \frac{\Gamma(m + \alpha_n)}{(\tilde{y} + \beta_n)^{m + \alpha_n}}, \quad \tilde{y} > 0$$

$$\tilde{\omega} = \frac{\alpha_n}{m \beta_n} \tilde{y} \quad \text{ant} \quad \tilde{\omega} \mid \underline{y} \sim \mathcal{F}(2m, 2\alpha_n)$$

$$\tilde{z} = \frac{\tilde{y}}{\beta_n} \quad \text{ant} \quad \tilde{z} \mid \underline{y} \sim \mathcal{BP}(m, \alpha_n)$$

## Normal con varianza conocida (Ejemplo 7)

### 7. Modelo normal uniaparamétrico (Caso 1: varianza conocida)

![foto 7](../fotos/07-261203-WA0122.jpg)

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

### 8. Función de verosimilitud para el modelo normal con media desconocida y varianza conocida

![foto 8](../fotos/08-260905-WA0003.jpg)

$$\sum_{i=1}^n (y_i - \theta)^2 = \sum_{i=1}^n (y_i^2 - 2\theta y_i + \theta^2) = \sum_{i=1}^n y_i^2 - 2\theta \sum_{i=1}^n y_i + n\theta^2$$

$$L(\theta | \underline{y}) \propto \exp\left\{ -\frac{1}{2\sigma^2} \left( \sum_{i=1}^n y_i^2 - 2\theta \sum_{i=1}^n y_i + n\theta^2 \right) \right\}$$

$$\propto \exp\left\{ -\frac{1}{2\sigma^2} \left( n\theta^2 - 2\theta \sum_{i=1}^n y_i \right) \right\} \exp\left\{ -\frac{1}{2\sigma^2} \sum_{i=1}^n y_i^2 \right\}$$

$$L(\theta | \underline{y}) \propto \exp\left\{ -\frac{n}{2\sigma^2} (\theta^2 - 2\theta \bar{y}) \right\}$$

### 9. Modelo normal con un parámetro: distribución a priori conjugada y distribución posterior

![foto 9](../fotos/09-261203-WA0115.jpg)

Dist. a priori conjugada: $\theta \sim N(\mu_0, \tau_0^2)$

$$f(\theta) \propto \exp\left\{ -\frac{1}{2\tau_0^2} (\theta - \mu_0)^2 \right\} \quad (\theta - \mu_0)^2 = \theta^2 - 2\theta\mu_0 + \mu_0^2$$

$$f(\theta) \propto \exp\left\{ -\frac{1}{2\tau_0^2} (\theta^2 - 2\theta\mu_0) \right\}$$

Dist. posterior:

$$f(\theta \mid \underline{y}) \propto L(\theta \mid \underline{y}) f(\theta)$$

$$\propto \exp\left\{ -\frac{n}{2\sigma^2} (\theta^2 - 2\theta\bar{y}) \right\} \exp\left\{ -\frac{1}{2\tau_0^2} (\theta^2 - 2\theta\mu_0) \right\}$$

### 10. Derivación de la distribución posterior normal con un parámetro

![foto 10](../fotos/10-261203-WA0123.jpg)

$f(\theta | \underline{y}) \propto \exp\left\{ -\frac{1}{2\sigma^2\tau_0^2} \left( n\tau_0^2\theta^2 - n\tau_0^2(2\theta\bar{y}) + \sigma^2\theta^2 - \sigma^2 2\theta\mu_0 \right) \right\}$

$\propto \exp\left\{ -\frac{1}{2\sigma^2\tau_0^2} \left( \theta^2(n\tau_0^2 + \sigma^2) - 2\theta(n\tau_0^2\bar{y} + \sigma^2\mu_0) \right) \right\}$

$\propto \exp\left\{ -\frac{(n\tau_0^2 + \sigma^2)}{2\sigma^2\tau_0^2} \left( \theta^2 - 2\theta \left( \frac{n\tau_0^2\bar{y} + \sigma^2\mu_0}{n\tau_0^2 + \sigma^2} \right) \right) \right\}$

$\propto \exp\left\{ -\frac{1}{2 \frac{\sigma^2\tau_0^2}{n\tau_0^2 + \sigma^2}} \left( \theta^2 - 2\theta \left( \frac{n\tau_0^2\bar{y} + \sigma^2\mu_0}{n\tau_0^2 + \sigma^2} \right) \right) \right\}$

$\frac{\sigma^2\tau_0^2}{n\tau_0^2 + \sigma^2} \to \tau_n^2$

$\mu_n = \frac{\frac{n\tau_0^2\bar{y} + \sigma^2\mu_0}{\tau_0^2\sigma^2}}{\frac{n\tau_0^2 + \sigma^2}{\tau_0^2\sigma^2}} =$

$\theta | \underline{y} \sim N(\mu_n, \tau_n^2)$

### 11. Distribución predictiva a posteriori para el modelo normal

![foto 11](../fotos/11-261203-WA0116.jpg)

$$f(\tilde{y} | \underline{y}) = \int_{-\infty}^{\infty} \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{-\frac{1}{2\sigma^2}(\tilde{y}-\theta)^2\right\} \frac{1}{\sqrt{2\pi}\tau_n} \exp\left\{-\frac{1}{2\tau_n^2}(\theta-\mu_n)^2\right\} d\theta$$

$$= \int_{-\infty}^{\infty} \exp\left\{-\frac{1}{2\sigma^2}(\tilde{y}^2 - 2\theta\tilde{y} + \theta^2)\right\} \exp\left\{-\frac{1}{2\tau_n^2}(\theta^2 - 2\theta\mu_n + \mu_n^2)\right\} d\theta$$

$$= \exp\left\{-\frac{\tilde{y}^2}{2\sigma^2}\right\} \int_{-\infty}^{\infty} \left\{ \exp\left\{-\frac{1}{2\sigma^2}(\theta^2 - 2\theta\tilde{y})\right\} \exp\left\{-\frac{1}{2\tau_n^2}(\theta^2 - 2\theta\mu_n)\right\} \right\} d\theta$$

$$\exp\left\{-\frac{1}{2\sigma^2}(\theta^2 - 2\theta\tilde{y}) - \frac{1}{2\tau_n^2}(\theta^2 - 2\theta\mu_n)\right\} = \exp\left\{-\left(\frac{\tau_n^2(\theta^2 - 2\theta\tilde{y}) + \sigma^2(\theta^2 - 2\theta\mu_n)}{2\sigma^2\tau_n^2}\right)\right\}$$

$$\exp\left\{-\frac{1}{2\sigma^2\tau_n^2} \left(\tau_n^2\theta^2 - 2\theta\tilde{y}\tau_n^2 + \sigma^2\theta^2 - 2\theta\mu_n\sigma^2\right)\right\} = \exp\left\{-\frac{1}{2\sigma^2\tau_n^2} \left(\theta^2(\tau_n^2+\sigma^2) - 2\theta(\tilde{y}\tau_n^2 + \mu_n\sigma^2)\right)\right\}$$

$$\exp\left\{-\frac{1}{2 \frac{\sigma^2\tau_n^2}{\tau_n^2+\sigma^2}} \left(\theta^2 - 2\theta \left(\frac{\tilde{y}\tau_n^2 + \mu_n\sigma^2}{\tau_n^2+\sigma^2}\right)\right)\right\}$$

### 12. Distribución predictiva a posteriori normal

![foto 12](../fotos/12-261203-WA0103.jpg)

$$f(\tilde{y}|\underline{y}) \propto \exp\left\{ -\frac{1}{2(\tau_n^2 + \sigma^2)} (\tilde{y}^2 - 2\tilde{y}\mu_n) \right\} ; \quad \tilde{y} \in \mathbb{R}$$

$$\tilde{y}|\underline{y} \sim \mathcal{N}(\mu_n, \tau_n^2 + \sigma^2)$$

### 13. Modelo normal - Derivación de la distribución predictiva

![foto 13](../fotos/13-261210-WA0006.jpg)

Modelo normal

$$f(\tilde{y} \mid \underline{y}) \propto \exp\left\{ -\frac{\tilde{y}^2}{2\sigma^2} \right\} \exp\left\{ \frac{\Delta^2}{2\sigma^2} \right\} \int\limits_{\theta=-\infty}^{\infty} \frac{1}{\sqrt{2\pi}\square} \exp\left\{ -\frac{1}{2\square^2} (\theta^2 - 2\theta\Delta - \Delta^2) \right\} d\theta$$

$$f(\tilde{y} \mid \underline{y}) \propto \exp\left\{ -\frac{\tilde{y}^2}{2\sigma^2} \right\} \exp\left\{ \frac{\left( \frac{\tilde{y}\tau_n^2 + \mu_n \sigma^2}{\tau_n^2 + \Delta^2} \right)^2}{2\frac{\sigma^2 \tau_n^2}{\tau_n^2 + \Delta^2}} \right\} \cdot 1$$

$$\propto \exp\left\{ -\frac{\tilde{y}^2}{2\sigma^2} + \frac{\left( \tilde{y}\tau_n^2 + \mu_n \sigma^2 \right)^2}{2\sigma^2 \tau_n^2 (\tau_n^2 + \Delta^2)} \right\}$$

$$\propto \exp\left\{ \frac{-\tilde{y}^2 \tau_n^2 (\tau_n^2 + \Delta^2) + \tilde{y}^2 \tau_n^4 + 2\tilde{y}\tau_n^2 \mu_n \sigma^2 + \mu_n^2 \sigma^4}{2\sigma^2 \tau_n^2 (\tau_n^2 + \Delta^2)} \right\}$$

$$\propto \exp\left\{ \frac{-\tilde{y}^2 \tau_n^4 - \tilde{y}^2 \tau_n^2 \Delta^2 - \tilde{y}^2 \tau_n^4 + 2\tilde{y} \tau_n^2 \mu_n \sigma^2}{2\sigma^2 \tau_n^2 (\tau_n^2 + \Delta^2)} \right\} = \exp\left\{ -\frac{\tilde{y}^2 \tau_n^2 \Delta^2 + 2\tilde{y}\tau_n^2 \mu_n \sigma^2}{2\sigma^2 \tau_n^2 (\tau_n^2 + \Delta^2)} \right\}$$

### 14. Distribución predictiva a posteriori del modelo normal

![foto 14](../fotos/14-261210-WA0007.jpg)

Modelo normal

$f(\tilde{y} | \underline{y}) \propto \left[ \frac{(\tilde{y} - \theta)^2 + v_n \sigma_n^2}{v_{n+1}} \right]^{-\frac{v_{n+1}}{2}}$

$\propto \left[ (\tilde{y} - \theta)^2 + v_n \sigma_n^2 \right]^{-\frac{v_{n+1}}{2}}$

$\propto \left[ \frac{(\tilde{y} - \theta)^2 + v_n \sigma_n^2}{v_n \sigma_n^2} \right]^{-\frac{v_{n+1}}{2}}$

$f(\tilde{y} | \underline{y}) \propto \left[ 1 + \frac{1}{v_n} \left( \frac{\tilde{y} - \theta}{\sigma_n} \right)^2 \right]^{-\frac{v_{n+1}}{2}}$

$\tilde{y} | \underline{y} \sim \mathcal{T}_{v_n} (\theta, \sigma_n^2)$

### 15. Modelo normal: Casos uniparamétricos y función de verosimilitud

![foto 15](../fotos/15-261210-WA0052.jpg)

Modelo normal

Caso 1: $y|\theta \sim N(\theta, \sigma^2)$, $\sigma^2$ es conocido.

Caso 2: $y|\sigma^2 \sim N(\theta, \sigma^2)$, $\theta$ es conocido.

Dist. fnd. : $f(y|\sigma^2) = \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{ -\frac{1}{2\sigma^2} (y-\theta)^2 \right\}$, $y \in \mathbb{R}$

$\underline{y} = (y_1, y_2, \dots, y_n)$

F.V.:

$L(\sigma^2|\underline{y}) = \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{ -\frac{1}{2\sigma^2} (y_1-\theta)^2 \right\} \dots \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{ -\frac{1}{2\sigma^2} (y_n-\theta)^2 \right\}$

$\propto \sigma^{-n} \exp\left\{ -\frac{1}{2\sigma^2} \sum_{i=1}^n (y_i-\theta)^2 \right\}$

$\propto (\sigma^2)^{-\frac{n}{2}} \exp\left\{ -\frac{1}{2\sigma^2} \sum_{i=1}^n (y_i-\theta)^2 \right\}$

### 16. Modelos de un parámetro: Normal con varianza conocida y Poisson con priori de Jeffreys

![foto 16](../fotos/16-261210-WA0029.jpg)

Dist. fund. $y | \mu \sim N(\mu, \sigma^2) \to \text{Caso 1}$
$\quad \underline{y} = (y_1, y_2, \dots, y_n)$

F.V. $\quad L(\mu | \underline{y}) \propto \exp\left\{ - \frac{n}{2\sigma^2} (\mu^2 - 2\mu\bar{y}) \right\}$

Dist. a priori N.I.J. $\quad f(\mu) \propto 1$

Dist. posterior

$f(\mu | \underline{y}) \propto L(\mu | \underline{y}) f(\mu)$

$\quad \propto \exp\left\{ - \frac{n}{2\sigma^2} (\mu^2 - 2\mu\bar{y}) \right\}, \quad \mu \in \mathbb{R}$

$\quad \propto \exp\left\{ - \frac{1}{2\frac{\sigma^2}{n}} (\mu - \bar{y})^2 \right\}, \quad \mu \in \mathbb{R}$

$\mu | \underline{y} \sim N\left(\mu_n = \bar{y}, \tau_n^2 = \frac{\sigma^2}{n}\right) \to \text{Distribución propia}$

---

Dist. fund. $\quad y | \theta \sim P(\theta)$
$\quad \underline{y} = (y_1, y_2, \dots, y_n)$

Dist. a priori $\quad f(\theta) \propto \theta^{-\frac{1}{2}}$

Dist. posterior

$f(\theta | \underline{y}) = L(\theta | \underline{y}) f(\theta)$

$\quad \propto \theta^{\sum y_i} \exp(-n\theta) \, \theta^{-\frac{1}{2}}$

$\quad \propto \theta^{\sum y_i - \frac{1}{2}} \exp(-n\theta)$

$\theta | \underline{y} \sim G\left(\alpha_n = \sum_{i=1}^{n} y_i + \frac{1}{2}, \, \beta_n = n\right)$

Dist. propia

### 17. Modelo normal y distribución a posteriori

![foto 17](../fotos/17-261210-WA0044.jpg)

Modelo normal

OBSV: $\theta \sim N(\mu, \sigma^2)$

$f(\theta) = \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{ -\frac{1}{2\sigma^2} (\theta^2 - 2\theta\mu + \mu^2) \right\}$

$f(\theta) \propto \exp\left\{ -\frac{1}{2\sigma^2} (\theta^2 - 2\theta\mu) \right\}$

Ejemplo:

$f(\theta) \propto \exp\left\{ -\frac{1}{16} (\theta^2 - 10\theta) \right\}, \quad \theta \in \mathbb{R}$

$\theta \sim N(5, 8)$

$f(\theta | \underline{y}) \propto \exp\left\{ -\frac{n}{2\sigma^2} (\theta^2 - 2\theta\bar{y}) - \frac{1}{2\tau_0^2} (\theta^2 - 2\theta\mu_0) \right\}$

$\propto \exp\left\{ -\left( \frac{n\tau_0^2 (\theta^2 - 2\theta\bar{y}) + \sigma^2 (\theta^2 - 2\theta\mu_0)}{2\sigma^2 \tau_0^2} \right) \right\} = \exp\left\{ -\frac{1}{2\sigma^2 \tau_0^2} \left( n\tau_0^2 (\theta^2 - 2\theta\bar{y}) + \sigma^2 (\theta^2 - 2\theta\mu_0) \right) \right\}$

### 18. Modelo normal uniparamétrico - Ejemplo 7 (presión sanguínea, distribución posterior y predictiva posterior)

![foto 18](../fotos/18-261210-WA0025.jpg)

### Modelo normal

**Ejemplo 7:** $y = \text{cambio en la presión sanguínea de los pacientes (mmHg) después de tomar la droga.}$

1. 
- $\text{Dist. fund.}$ (muestreo): $y \mid \theta \sim N(\theta, \sigma^2 = 25)$
  $$\underline{y} = (y_1, y_2, \dots, y_8)$$
- $\text{Dist. a priori}: \theta \sim N(\mu_0 = 0, \tau_0^2 = 100)$
- $\text{Dist. posterior}: \theta \mid \underline{y} \sim N(\mu_p = -3.721212, \tau_p^2 = 3.030303)$

2. 
$$\Pr(\theta \le 0 \mid \underline{y}) = 0.9837284$$

### Distribución predictiva posterior

- $\text{Dist. fund.} \quad y \mid \theta \sim N(\theta, \sigma^2)$
  $$\underline{\tilde{y}} = (\tilde{y}_1, \tilde{y}_2, \dots, \tilde{y}_m)$$

- $\tilde{y} = \tilde{y}_i \quad \text{ent.} \quad f(\tilde{y} \mid \theta) = f(y \mid \theta)$

- $\text{Dist. pred. posterior:}$
  $$f(\tilde{y} \mid \underline{y}) = \int_{-\infty}^{\infty} f(\tilde{y} \mid \theta) f(\theta \mid \underline{y}) \, d\theta$$

## Normal con media conocida (Ejemplo 8)

### 19. Distribución normal: caso 2, Ejemplo 8 (Media conocida)

![foto 19](../fotos/19-261210-WA0016.jpg)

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

### 20. Distribución a priori y a posteriori para la varianza en el modelo normal con media conocida

![foto 20](../fotos/20-261210-WA0060.jpg)

Dist. a priori: $\sigma^2 \sim \chi^2_e (\nu_0, \sigma^2_0)$

$$f(\sigma^2) = \frac{(\nu_0/2)^{\nu_0/2}}{\Gamma(\nu_0/2)} (\sigma_0^2)^{\nu_0/2} (\sigma^2)^{-(\nu_0/2 + 1)} \exp\left\{ - \frac{\nu_0 \sigma_0^2}{2\sigma^2} \right\}, \quad \sigma^2 > 0$$

$$f(\sigma^2) \propto (\sigma^2)^{-(\nu_0/2 + 1)} \exp\left\{ - \frac{\nu_0 \sigma_0^2}{2\sigma^2} \right\}$$

Dist. posterior: $f(\sigma^2 | \underline{y}) \propto L(\underline{y} | \sigma^2) f(\sigma^2)$

$$\propto (\sigma^2)^{-\frac{n}{2}} \exp\left\{ -CAPITULO: 2
TIPO: teoria
TITULO: Distribución a priori y posterior para la varianza en el modelo normal con media conocida
---
## Distribución a priori y posterior para la varianza ($\sigma^2$)

### 1. Distribución a priori

$$\sigma^2 \sim \chi_{inv}^2(\nu_0, \sigma_0^2) \quad (\sigma^2 > 0)$$

La función de densidad a priori es:

$$f(\sigma^2) = \frac{(\nu_0/2)^{\nu_0/2}}{\Gamma(\nu_0/2)} (\sigma_0^2)^{\nu_0/2} (\sigma^2)^{-(\nu_0/2 + 1)} \exp\left\{ -\frac{\nu_0 \sigma_0^2}{2 \sigma^2} \right\}$$

En forma proporcional:

$$f(\sigma^2) \propto (\sigma^2)^{-(\nu_0/2 + 1)} \exp\left\{ -\frac{\nu_0 \sigma_0^2}{2 \sigma^2} \right\}$$

---

### 2. Distribución a posterior

$$f(\sigma^2 | \underline{y}) \propto L(\underline{y} | \sigma^2) f(\sigma^2)$$

$$f(\sigma^2 | \underline{y}) \propto (\sigma^2)^{-\frac{n}{2}} \exp\left\{ - \frac{1}{2\sigma^2} \sum_{i=1}^n (y_i - \theta)^2 \right\} \cdot (\sigma^2)^{-(\nu_0/2 + 1)} \exp\left\{ -\frac{\nu_0 \sigma_0^2}{2 \sigma^2} \right\}$$

Agrupando términos:

$$f(\sigma^2 | \underline{y}) \propto (\sigma^2)^{-\left(\frac{\nu_0 + n}{2} + 1\right)} \exp\left\{ - \frac{\sum_{i=1}^n (y_i - \theta)^2 + \nu_0 \sigma_0^2}{2 \sigma^2} \right\}$$

Reescribiendo con los parámetros a posterior $\nu_n$ y $\sigma_n^2$:

$$f(\sigma^2 | \underline{y}) \propto (\sigma^2)^{-(\nu_n/2 + 1)} \exp\left\{ - \frac{\nu_n \sigma_n^2}{2 \sigma^2} \right\}$$

Donde:
- $\nu_n = \nu_0 + n$
- $\sigma_n^2 = \frac{\sum_{i=1}^n (y_i - \theta)^2 + \nu_0 \sigma_0^2}{\nu_0 + n}$

Por lo tanto, la distribución a posterior es:

$$\sigma^2 | \underline{y} \sim \chi_{inv}^2(\nu_n, \sigma_n^2)$$

### 21. Ejemplo 8: Modelo normal con varianza desconocida

![foto 21](../fotos/21-261210-WA0088.jpg)

Modelo normal

Ejemplo 8. $y = \text{peso de los paquetes (gramos)}$

Dist. fund. $y \mid \sigma^2 \sim N(\theta = 500, \sigma^2)$
$\underline{y} = (y_1, y_2, \dots, y_{14})$

Dist. a priori: $\sigma^2 \sim \chi_{inv}^2(\nu_0 = 4, \sigma_0^2 = 0.025)$

1. Dist. a posteriori: $\sigma^2 \mid \underline{y} \sim \chi_{inv}^2(\nu_{14} = 18, \sigma_{14}^2 = 0.04405556)$

2. Proceso bajo control $\sigma^2 \le 0.05 \text{ gramos}^2$

$\Pr(\text{Proceso fuera de control}) = \Pr(\sigma^2 > 0.05 \mid \underline{y}) = 1 - \Pr(\sigma^2 \le 0.05 \mid \underline{y})$

$= 0.3976826$

## Ejemplo 10: tiempo de vida

### 22. Ejemplo 10: Modelo exponencial con distribución a priori Gamma para el tiempo de vida de un componente eléctrico

![foto 22](../fotos/22-261210-WA0004.jpg)

Ejemplo 10:
a. $y = \text{tiempo de vida de un componente eléctrico (miles de horas)}$

$\text{Dist. fund.: } y|\theta \sim E(\theta) \quad \Rightarrow \quad f(y|\theta) = \theta \exp\{-\theta y\}, \quad E[y|\theta] = \frac{1}{\theta}$

$\underline{y} = (y_1, y_2, \dots, y_{10})$

$\text{Dist. a priori: } \theta \sim G(\alpha = 45, \beta = 5)$

$\text{Dist. post: } \theta | \underline{y} \sim G(\alpha_{10} = 55, \beta_{10} = 60,66)$

b. $\Pr\left(\frac{1}{\theta} > 0.1 \mid \underline{y}\right) = \Pr\left(\frac{1}{0.1} > \theta \mid \underline{y}\right) = \Pr(\theta \le 10 \mid \underline{y}) = 0.7832084$

## Priori de Jeffreys

### 23. Principio de invarianza de Jeffreys y ejercicio de distribución exponencial con priori Gamma

![foto 23](../fotos/23-261203-WA0177.jpg)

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

### 24. Priori de Jeffreys uniparamétrica y ejercicio de distribución exponencial con priori Gamma

![foto 24](../fotos/24-261210-WA0012.jpg)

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

### 25. Modelo exponencial con priori Gamma y condicionamiento

![foto 25](../fotos/25-261203-WA0179.jpg)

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

### 26. Ejercicio b: Media y varianza posterior dado $y^* = 100$

![foto 26](../fotos/26-261203-WA0181.jpg)

b. Suponga que en lugar de $y^* \ge 100$ se observa $y^* = 100$. ¿Cuál es ahora la media y la varianza posterior para $\theta$?

Solución:

$f(\theta | y^* = 100) \propto f(y^* = 100 | \theta) f(\theta)$

$\propto \theta \exp\{-100\theta\} \cdot \theta^{\alpha-1} \exp\{-\beta\theta\}$

$= \theta^{(\alpha+1)-1} \exp\{-(100+\beta)\theta\}$

$\theta | y^* = 100 \sim G(\alpha+1, 100+\beta)$

$E[\theta | y^* = 100] = \frac{\alpha+1}{100+\beta}$

$\operatorname{Var}[\theta | y^* = 100] = \frac{\alpha+1}{(100+\beta)^2}$

### 27. Distribución a priori y distribuciones a priori no informativas

![foto 27](../fotos/27-261210-WA0043.jpg)

Dist a priori

Conocimiento sobre $\theta \implies f(\theta)$

Dist a priori no informativas

$\log \frac{\theta}{1-\theta}$

Ejemplo:

$\text{Be}(\alpha, \beta)$

[Gráfico de distribución $\text{Be}(\alpha, \beta)$ entre $0$ y $1$]

[Gráfico de partición del intervalo entre $0$ y $1$]

### 28. Modelo Poisson con priori de Jeffreys uniparamétrica (priori impropia) y distribución posterior Gamma

![foto 28](../fotos/28-261210-WA0026.jpg)

$$f(\theta) = k \theta^{-\frac{1}{2}}, \quad \theta > 0$$

$$\int_0^\infty k \theta^{-\frac{1}{2}} d\theta = 1$$

$$k \int_0^\infty \theta^{-\frac{1}{2}} d\theta = 1$$

$$f(\theta) \text{ es una dist. a priori impropia}$$

---

Dist. muestral: $y \mid \theta \sim P(\theta)$

$\to y = (y_1, \dots, y_n)$

Dist. a priori: $f(\theta) \propto \theta^{-\frac{1}{2}}$

Dist. posterior:
$$f(\theta \mid y) \propto L(\theta \mid y) f(\theta)$$
$$\propto \theta^{\sum y_i} \exp(-n\theta) \theta^{-\frac{1}{2}}$$
$$\propto \theta^{\sum y_i - \frac{1}{2}} \exp[-n\theta]$$

$$\theta \mid y \sim \mathcal{G}\left(\alpha_n = \sum y_i + \frac{1}{2}, \beta_n = n\right)$$

Dist. propia

### 29. Distribución a priori no informativa de Jeffreys para el modelo Bernoulli

![foto 29](../fotos/29-261210-WA0024.jpg)

Dist. a priori no inf. de Jeffreys

$$f(\theta) \propto \left[ \frac{1}{\theta(1-\theta)} \right]^{\frac{1}{2}}$$

$$f(\theta) \propto \theta^{-\frac{1}{2}} (1-\theta)^{-\frac{1}{2}}$$

Dist. a priori propia

$$\theta \sim \text{Be}\left(\alpha=\frac{1}{2}, \beta=\frac{1}{2}\right)$$

[Gráfico de la distribución Beta con $\alpha=\frac{1}{2}, \beta=\frac{1}{2}$ en el intervalo $(0,1)$]

---

Dist. muest. $y|\theta \sim B(\theta)$

$$\underline{y} = (y_1, y_2, \dots, y_n)$$

Dist. a priori $\theta \sim Be\left(\alpha=\frac{1}{2}, \beta=\frac{1}{2}\right)$

Dist. posterior

$$\theta | \underline{y} \sim Be\left(\alpha_n = \sum_{i=1}^n y_i + \frac{1}{2}, \beta_n = n - \sum_{i=1}^n y_i + \frac{1}{2}\right)$$

### 30. Ejemplo 11 - Modelo Bernoulli con priori de Jeffreys

![foto 30](../fotos/30-261210-WA0038.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Ejemplo 11

$y = \text{Condición del paciente que recibió el tratamiento}$

$y = \begin{cases} 
1 & \text{sobrevive más de 6 meses} \\ 
0 & \text{en caso contrario} 
\end{cases}$

1. Dist a priori [ilegible] J
$f(\theta) \propto \theta^{-\frac{1}{2}} (1-\theta)^{-\frac{1}{2}}, \quad 0 < \theta < 1$

$\theta \sim \text{Be}\left(\alpha = \frac{1}{2}, \beta = \frac{1}{2}\right)$

2. $n = 15, \quad \sum_{i=1}^{15} y_i = 9$

Dist posterior $\theta|y \sim \text{Be}(\alpha_{15} = 9.5, \beta_{15} = 6.5)$

$\mu \in \mathbb{R}$

[ilegible] distribución [ilegible] propia

### 31. Priori de Jeffreys para el modelo de Poisson (Problema 16b)

![foto 31](../fotos/31-261210-WA0020.jpg)

PD2  
P16  

$\theta > 0$

b) $y | \theta \sim P(\theta)$

$$f(y | \theta) = \frac{\theta^y \exp\{-\theta\}}{y!}$$

$$\log f = \log \theta^y + \log \exp\{-\theta\} - \log y!$$

$$\log f = y \log \theta - \theta - \log y!$$

$$\frac{d}{d\theta} \log f = \frac{y}{\theta} - 1$$

$$\frac{d^2}{d\theta^2} \log f = -\frac{y}{\theta^2}$$

$$J(\theta) = -E\left[ -\frac{y}{\theta^2} \Big| \theta \right] = \frac{1}{\theta^2} E[y | \theta] = \frac{1}{\theta^2} \theta = \frac{1}{\theta}$$

la dist. a priori no inf. de Jeffreys:

$$f(\theta) \propto \left[ \frac{1}{\theta} \right]^{\frac{1}{2}}$$

$$f(\theta) \propto \theta^{-\frac{1}{2}} \quad ; \quad \theta > 0$$

### 32. Información de Fisher para el modelo Bernoulli (Pregunta 16)

![foto 32](../fotos/32-261210-WA0069.jpg)

PD2
P16

a) $y \mid \theta \sim \mathcal{B}(\theta)$

$f(y \mid \theta) = \theta^y (1-\theta)^{1-y}$

$\log f(y \mid \theta) = \log \theta^y + \log (1-\theta)^{1-y} = y \log \theta + (1-y) \log (1-\theta)$

$\frac{d}{d\theta} \log f = \frac{y}{\theta} - \frac{1-y}{1-\theta}$

$\frac{d^2}{d\theta^2} \log f = -\frac{y}{\theta^2} - \frac{1-y}{(1-\theta)^2}$

$J(\theta) = -E\left[ -\frac{y}{\theta^2} - \frac{1-y}{(1-\theta)^2} \Big| \theta \right] = E\left[ \frac{y}{\theta^2} \Big| \theta \right] + E\left[ \frac{1-y}{(1-\theta)^2} \Big| \theta \right]$

$= \frac{1}{\theta^2} E[y \mid \theta] + \frac{1}{(1-\theta)^2} E[1-y \mid \theta]$

$= \frac{1}{\theta^2} E[y \mid \theta] + \frac{1}{(1-\theta)^2} (E[1 \mid \theta] - E[y \mid \theta])$

$= \frac{1}{\theta^2} \cdot \theta + \frac{1}{(1-\theta)^2} (1 - \theta) = \frac{1}{\theta} + \frac{1}{1-\theta} = \frac{1}{\theta(1-\theta)}$

### 33. Priori de Jeffreys uniparamétrica y distribución predictiva posterior (Problema P17)

![foto 33](../fotos/33-261210-WA0074.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

### Principio de invarianza de Jeffreys (Pantalla)

- El principio considera que cualquier distribución a priori debe conducir a [ilegible] se aplica al parámetro transformad[o]
- La distribución a priori no informat[iva]...

$$f(\theta) \propto |J(\theta)|^{1/2}$$

donde $J(\theta)$ es la información de [ilegible]

$$J(\theta) = \mathbb{E} \left[ \left( \frac{d}{d\theta} \log f(y|\theta) \right)^2 \middle| \theta \right]$$

---

### Pizarra

a. Dist. pred. posterior $\tilde{y} = \sum_{i=1}^{5} \tilde{y}_i$

$$\tilde{z} = \frac{\tilde{y}}{\beta_n} \quad \text{ent.} \quad \tilde{z}|\underline{y} \sim \text{BP}(m=5, d_{10}=18)$$

$$\Pr(15 \le \tilde{y} \le 35 \mid \underline{y}) = \Pr\left(\frac{15}{54.5} \le \frac{\tilde{y}}{\beta_{10}} \le \frac{35}{54.5} \mid \underline{y}\right) = \Pr\left(\frac{15}{54.5} \le \tilde{z} \le \frac{35}{54.5} \mid \underline{y}\right)$$

$$= \Pr\left(\tilde{z} \le \frac{35}{54.5} \mid \underline{y}\right) - \Pr\left(\tilde{z} \le \frac{15}{54.5} \mid \underline{y}\right) = 0.4367966$$

$$\text{BP}(q, \underbrace{\text{shape}_1}_{m}, \underbrace{\text{shape}_2}_{d_{10}})$$

---

**P17** Hallar la dist. a priori no inf. de Jeffreys para $\theta$ cuando la dist. fundamental:
$$f(y|\theta) = \frac{1}{\theta^2} y \exp\left\{-\frac{y^2}{2\theta^2}\right\}, \quad y > 0$$

$$\log f(y|\theta) = -2\log\theta + \log y - \frac{y^2}{2\theta^2}$$

$$\frac{d}{d\theta}\log f = -\frac{2}{\theta} + \frac{y^2}{\theta^3}$$

$$\frac{d^2}{d\theta^2}\log f = \frac{2}{\theta^2} - \frac{3y^2}{\theta^4}$$

$$J(\theta) = -\mathbb{E}\left[\frac{2}{\theta^2} - \frac{3y^2}{\theta^4}\right] = -\mathbb{E}\left[\frac{2}{\theta^2}\right] + \mathbb{E}\left[\frac{3y^2}{\theta^4}\right] = -\frac{2}{\theta^2} + \frac{3}{\theta^4}\mathbb{E}[y^2|\theta]$$

## Mixtura de prioris (Ejemplos 11 y 12)

### 34. Mixtura de distribuciones a priori y Ejemplo 11

![foto 34](../fotos/34-261203-WA0167.jpg)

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

### 35. Priori de mixtura y actualización posterior

![foto 35](../fotos/35-261203-WA0169.jpg)

$$f(\theta|\underline{y}) \propto L(\underline{y}|\theta) f(\theta)$$

$$\propto L(\underline{y}|\theta) \left( w_1 f_1(\theta) + w_2 f_2(\theta) + \dots + w_k f_k(\theta) \right)$$

$$= w_1 \underbrace{L(\underline{y}|\theta) f_1(\theta)} + w_2 \underbrace{L(\underline{y}|\theta) f_2(\theta)} + \dots + w_k \underbrace{L(\underline{y}|\theta) f_k(\theta)}$$

$$f(\theta|\underline{y}) \propto w_1 f_1(\theta|\underline{y}) + w_2 f_2(\theta|\underline{y}) + \dots + w_k f_k(\theta|\underline{y})$$

$$f(\theta|\underline{y}) = w_1^* f_1(\theta|\underline{y}) + w_2^* f_2(\theta|\underline{y}) + \dots + w_k^* f_k(\theta|\underline{y})$$

### 36. Distribución predictiva posterior Beta-Binomial, ejercicio 3

![foto 36](../fotos/36-261210-WA0018.jpg)

sobrevive más de 6 meses

3. $\underline{\tilde{y}} = (\tilde{y}_1, \tilde{y}_2, \dots, \tilde{y}_5)$ ; $\tilde{y} = \sum_{i=1}^5 \tilde{y}_i$

Dist. predictiva posterior:
$$\tilde{y} | \underline{y} \sim \text{BB}(m = 5, \alpha_{15} = 12, \beta_{15} = 13)$$

$$\Pr(\tilde{y} = 2 | \underline{y}) = 0.2988506$$

### 37. Ejemplo 12. Moneda con imperfecciones

![foto 37](../fotos/37-261203-WA0171.jpg)

Ejemplo 12. Moneda con imperfecciones

- Suponga que una moneda se hace girar sobre una mesa y sea $\theta$ la probabilidad de que aparezca cara.
- Dadas las posibles imperfecciones en el borde de la moneda, se podría pensar que $\theta$ es aproximadamente 0.3 ó 0.7.
- Se considera la siguiente distribución a priori:
  $$f(\theta) = \frac{1}{4} \mathcal{B}e_1(6, 14) + \frac{3}{4} \mathcal{B}e_2(7, 3)$$

1. Hallar la distribución posterior asumiendo que en diez lanzamientos de la moneda se observaron 4 caras y 6 sellos.
2. Calcular la probabilidad que $\theta$ se encuentre entre 0.3 y 0.7.

### 38. Mixtura de distribuciones a priori y distribución predictiva (ejercicio 3)

![foto 38](../fotos/38-261203-WA0165.jpg)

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

### 39. Ejercicio 14: distribución predictiva posterior para la suma y media en modelo normal

![foto 39](../fotos/39-261203-WA0143.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

14. Suponga que $y = (y_1, \cdots, y_n)$ es una muestra aleatoria de la distribución $\text{normal}(\theta, \sigma^2)$, [ilegible] es un valor conocido, y que $\theta \sim \mathcal{N}(\mu_0, \tau_0^2)$.
a. Hallar la distribución predictiva posterior para la suma en una muestra de $m$ observaciones.
<u>Respuesta</u>: $\mathcal{N}(m\mu_n, m^2\tau_n^2 + m\sigma^2)$.
b. Hallar la distribución predictiva posterior para la media en una muestra de $m$ observaciones.
<u>Respuesta</u>: $\mathcal{N}\left(\mu_n, \tau_n^2 + \frac{\sigma^2}{m}\right)$.

### 40. Ejercicio 15 y 16: Distribución predictiva posterior y priori de Jeffreys

![foto 40](../fotos/40-261203-WA0148.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Respuesta: $\mathcal{N}\left(\mu_n, \tau_n + \frac{\sigma^2}{m}\right)$.

15. Suponga que $y = (y_1, \cdots, y_n)$ es una muestra aleatoria de la distribución $\text{normal}(\theta, \sigma^2)$, donde $\theta$ es un valor conocido, y que $\sigma^2 \sim \chi^2 \text{ inversa escalada}(\nu_0, \sigma_0^2)$.
   a. Hallar la distribución predictiva posterior para una nueva observación. Respuesta: $\mathcal{T}_{\nu_n}(\theta, \sigma_n^2)$.
   b. Hallar la distribución predictiva posterior para la suma en una muestra de $m$ nuevas observaciones. Respuesta: $\mathcal{T}_{\nu_n}(m\theta, m\sigma_n^2)$.
16. Hallar la distribución a priori no informativa de Jeffreys para el parámetro de las siguientes distribuciones:
[ilegible]

### 41. Priori de Jeffreys para la distribución Normal con media desconocida y varianza conocida (PD2, P16c)

![foto 41](../fotos/41-261210-WA0008.jpg)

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

### 42. Ejercicio 26: Modelo Poisson con priori de mixtura Gamma

![foto 42](../fotos/42-261021-WA0042.jpg)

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

### 43. Ejercicio 27: Modelo Poisson con priori mixtura Gamma

![foto 43](../fotos/43-261021-WA0041.jpg)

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

### 44. Ejercicio 30: Modelo normal con mixtura a priori (LearnBayes)

![foto 44](../fotos/44-261021-WA0040.jpg)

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

### 45. Ejercicio P.4: Modelo Poisson con priori Gamma, distribución posterior y predictiva

![foto 45](../fotos/45-261210-WA0030.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

P.4: $y | \theta \sim E(\theta)$ [ilegible]

$y$: $n^\circ$ de glóbulos rojos observados en cada cuadrante

Dist. fundamental: $y | \theta \sim P(\theta)$
$\sum_{i=1}^{8} y_i = 13$
$\underset{\sim}{y} = (y_1, y_2, \dots, y_8)$

Dist. priori: $\theta \sim G(\alpha = 12, \beta = 5)$

a) Dist. posterior:
$\theta | \underset{\sim}{y} \sim G(\alpha_8 = 13 + 12, \beta_8 = 5 + 8)$
$\theta | \underset{\sim}{y} \sim G(\alpha_8 = 25, \beta_8 = 13)$

b) 
$Pr(\theta > 2 | \underset{\sim}{y}) = 1 - Pr(\theta \leq 2 | \underset{\sim}{y})$
$= 0.3959266$

c) $\tilde{y} = \tilde{y}_1$

Dist. predictiva posterior:
$\tilde{y} | \underset{\sim}{y} \sim BN(\alpha = 25, \beta = 13)$
$Pr(\tilde{y} < 2 | \underset{\sim}{y}) = Pr(\tilde{y} = 0 | \underset{\sim}{y}) + Pr(\tilde{y} = 1 | \underset{\sim}{y})$
$y = 0, 1, 2$

### 46. Distribución predictiva posterior con Binomial Negativa

![foto 46](../fotos/46-261210-WA0031.jpg)

b. Dist. pred. posterior: $\tilde{y} = \tilde{y}_i$
$\tilde{y} | \underline{y} \sim \text{BN}(\alpha_{10} = 25, \beta_{10} = 14)$
$\Pr(\tilde{y} < 3 | \underline{y}) = \Pr(\tilde{y} \le 2 | \underline{y}) = 0.7326198$

c. Dist. pred. posterior: $\tilde{y} = \sum_{i=1}^{10} \tilde{y}_i$
$\tilde{y} | \underline{y} \sim \text{BN}\left(\alpha_{10} = 25, \frac{\beta_{10}}{m} = \frac{14}{10} = 1.4\right)$
$\Pr(\tilde{y} > 15 | \underline{y}) = 1 - \Pr(\tilde{y} \le 15 | \underline{y}) = 0.6426958$

OBSV: $\tilde{y} = \frac{1}{10} \sum_{i=1}^{10} \tilde{y}_i$

$\Pr(\tilde{y} < 2 | \underline{y}) = \Pr\left(\frac{1}{10} \sum_{i=1}^{10} \tilde{y}_i < 2 \middle| \underline{y}\right) = \Pr\left(\sum_{i=1}^{10} \tilde{y}_i < 20 \middle| \underline{y}\right)$

### 47. Distribución predictiva posterior y probabilidad predictiva

![foto 47](../fotos/47-261210-WA0045.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

d) $\tilde{y} = \frac{1}{m} \sum_{i=1}^{10} y_i$

$\text{dist. predictiva posterior}$
$\tilde{y} | y \sim \text{BN} \left(\alpha = \alpha_n, \beta = \frac{\beta_n}{m}\right)$

$Pr(\tilde{y} > 12 | y)$

$Pr\left(\sum_{i=1}^{10} \tilde{y}_i > 12 | y\right)$

$Pr\left(\sum_{i=1}^{10} \tilde{y}_i > 12 | y\right) = 1 - Pr\left(\sum \tilde{y}_i \le 12 | y\right) = 0.8837152$

$y | \theta \sim E(\theta)$

[Anotaciones adicionales visibles en pizarra interior]
$E(y) = [ilegible]$
$20 \cdot \frac{1}{\theta} + 30 \cdot \frac{1}{\theta} = [ilegible]$

### 48. Distribución predictiva posterior (modelo Bernoulli-Beta)

![foto 48](../fotos/48-261210-WA0047.jpg)

Dist predictiva post

$f(y|\theta) = \theta^y (1-\theta)^{1-y}, \quad y=0,1$

$\tilde{y} = (\tilde{y}_1, \tilde{y}_2, \dots, \tilde{y}_m)$

$\tilde{y} = \sum_{i=1}^m \tilde{y}_i \quad \text{ant} \quad \tilde{y} \sim \text{BI}(m, \theta)$

$f(\tilde{y}|y) = \int\limits_{\Theta=0}^1 f(\tilde{y}|\theta) f(\theta|y) d\theta = \int\limits_{\Theta=0}^1 \left( C_{\tilde{y}}^m \theta^{\tilde{y}} (1-\theta)^{m-\tilde{y}} \right) \left( \frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)} \theta^{\alpha_n-1} (1-\theta)^{\beta_n-1} \right) d\theta$

$= C_{\tilde{y}}^m \frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)} \int\limits_{\Theta=0}^1 \theta^{\tilde{y}+\alpha_n-1} (1-\theta)^{m-\tilde{y}+\beta_n-1} d\theta$

$f(\tilde{y}|y) = \frac{m!}{\tilde{y}!(m-\tilde{y})!} \frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)} \frac{\Gamma(\tilde{y}+\alpha_n)\Gamma(m-\tilde{y}+\beta_n)}{\Gamma(m+\alpha_n+\beta_n)}, \quad \tilde{y}=0,1,2,\dots,m$

$f(\tilde{y}|y) = \frac{\Gamma(m+1)}{\Gamma(\tilde{y}+1)\Gamma(m-\tilde{y}+1)} \frac{\Gamma(\alpha_n+\beta_n)}{\Gamma(\alpha_n)\Gamma(\beta_n)} \frac{\Gamma(\tilde{y}+\alpha_n)\Gamma(m-\tilde{y}+\beta_n)}{\Gamma(m+\alpha_n+\beta_n)}, \quad \tilde{y} \sim \text{BB}(\alpha_n, \beta_n, m)$

### 49. Ejemplo 1: Cálculo de la distribución predictiva para el modelo Bernoulli-Beta

![foto 49](../fotos/49-261210-WA0050.jpg)

$$y = \begin{cases} 1, & \text{defectuoso} \\ 0, & \text{no defectuoso} \end{cases}$$

(1) 
$$P_r(\tilde{y}=0 \mid y) + P_r(\tilde{y}=1 \mid y)$$

$$= \binom{0 + 25 - 1}{25 - 1} \left(\frac{13}{14}\right)^{25} \left(\frac{1}{14}\right)^{0} + \binom{1 + 25 - 1}{25 - 1} \left(\frac{13}{14}\right)^{25} \left(\frac{1}{14}\right)^{1}$$

$$= \binom{24}{24} \left(\frac{13}{14}\right)^{25} (1) + \binom{25}{24} \left(\frac{13}{14}\right)^{25} \left(\frac{1}{14}\right)^{1}$$

$$= \left(\frac{13}{14}\right)^{25} + 25 \left(\frac{13}{14}\right)^{25} \left(\frac{1}{14}\right)$$

### 50. Problema 6: Modelo normal con varianza desconocida y distribución predictiva posterior

![foto 50](../fotos/50-261210-WA0049.jpg)

P02

P.6:

a. $y = \text{monto de materia orgánica suspendida soluble en benceno (microorganismos/m}^3\text{)}$

$\text{Dist. fund.} : y \mid \sigma^2 \sim N(\theta = 2, \sigma^2)$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_{12})$

$\text{Dist. a priori}: \sigma^2 \sim \chi_{inv}^2(\nu_0 = 2, \sigma_0^2 = 4)$

$\text{Dist. posterior}: \sigma^2 \mid \underline{y} \sim \chi_{inv}^2(\nu_{12} = 14, \sigma_{12}^2 = 0.8755105)$

b. $\Pr(\sigma^2 \leq 1.2^2 \mid \underline{y}) = 0.8609911$

c. $\tilde{y} = \tilde{y}_i$. $\text{Dist. predictiva posterior}: \tilde{y} \mid \underline{y} \sim t_{\nu_{12}}(\theta = 2, \sigma_{12}^2)$

$\Pr(\tilde{y} > 2.5 \mid \underline{y}) = 1 - \Pr(\tilde{y} \leq 2.5 \mid \underline{y})$

$= 0.3007357$

### 51. Distribución predictiva y Binomial Negativa

![foto 51](../fotos/51-261211-WA0002.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Dist. Binom: $\theta \sim BN(\alpha, \beta)$

$f(\theta) = \binom{\theta + \alpha - 1}{\theta} \left(\frac{\beta}{\beta+1}\right)^\alpha \left(\frac{1}{\beta+1}\right)^\theta$

$\theta = 0, 1, 2, \dots$

$f(\tilde{y}|\underline{y}) = \binom{\tilde{y} + \alpha - 1}{\alpha - 1} \left(\frac{\beta}{\beta+1}\right)^\alpha \left(\frac{1}{\beta+1}\right)^{\tilde{y}}$

$\tilde{y} = 0, 1, 2, \dots$

$\binom{\tilde{y} + \alpha - 1}{\alpha - 1} = \frac{(\tilde{y} + \alpha - 1)!}{(\alpha - 1)! \, \tilde{y}!}$

$= \frac{\Gamma(\tilde{y} + \alpha)}{d_n \Gamma(\alpha) \tilde{y}!}$ [ilegible]

$\tilde{y} = 0, 1, 2, \dots$

$\tilde{y}|\underline{y} \sim BN\left(\alpha_n, \frac{\beta_n}{m}\right)$

### 52. Distribución predictiva y distribución Binomial Negativa

![foto 52](../fotos/52-261211-WA0003.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Dist. Gelman: $\theta \sim BN(\alpha, \beta)$

$f(\theta) = \binom{\theta + \alpha - 1}{\alpha - 1} \left(\frac{\beta}{\beta + 1}\right)^\alpha \left(\frac{1}{\beta + 1}\right)^\theta$

$\theta = 0, 1, 2, \dots$

$f(\tilde{y} | \underline{y}) = \binom{\tilde{y} + d - 1}{d - 1} \left(\frac{\beta}{\beta + 1}\right)^d \left(\frac{1}{\beta + 1}\right)^{\tilde{y}}$

$\tilde{y} = 0, 1, 2, \dots$

$\binom{\tilde{y} + d - 1}{d - 1} = \frac{(\tilde{y} + d - 1)!}{(d - 1)! \, \tilde{y}!} = \frac{\Gamma(\tilde{y} + d)}{\Gamma(d) \, \tilde{y}!}$

[ilegible] $\int \exp\{-\beta_n \lambda\} d\lambda$

$\beta^*$

$\exp\left\{-(m + \beta_n)\lambda\right\} d\lambda$

[ilegible]

$\dots \left(\frac{\beta_n}{m + \beta_n}\right)^{d_n} \left(\frac{m}{m + \beta_n}\right)^{\tilde{y}} = \binom{\tilde{y} + d_n - 1}{d_n - 1} \left(\frac{\frac{\beta_n}{m}}{1 + \frac{\beta_n}{m}}\right)^{d_n} \left(\frac{1}{1 + \frac{\beta_n}{m}}\right)^{\tilde{y}}$

$\tilde{y} = 0, 1, 2, \dots$

$\tilde{y} | \underline{y} \sim BN\left(d_n, \frac{\beta_n}{m}\right)$

### 53. Modelo Bernoulli-Beta: distribución posterior y predictiva (Pregunta 3)

![foto 53](../fotos/53-261211-WA0035.jpg)

$$\tilde{y} = \tilde{y}_i \longrightarrow f(\tilde{y}|\theta) = f(y|\theta)$$

$$\text{Nota:} \quad \alpha_n = \alpha + n \times m, \quad B = B + m \sum_{i=1}^n y_i$$

c. Hallar la distribución predictiva posterior para $\tilde{y} = \tilde{y}_i$. ¿Pertenece a alguna familia conocida? ¿Cuáles son sus parámetros? 3.0 ptos.

$$f(\tilde{y}|y) = \int f(\tilde{y}|\theta) \times f(\theta|y) d\theta$$

---

3. Una empresa de tecnología monitorea el rendimiento de su sistema de atención en línea. Un indicador clave es la proporción de solicitudes que presentan latencia alta, es decir, aquellas cuyo tiempo de respuesta supera el límite aceptable para los usuarios. Para evaluar el desempeño del sistema, se toma una muestra aleatoria de 80 solicitudes procesadas durante un intervalo de tiempo, de las cuales 30 presentan latencia alta. Con base en estudios previos de sistemas similares, se asume que la proporción de solicitudes con latencia alta tiene una distribución a priori conjugada con parámetros $\beta = 9$ y media $0.4$. 2.0 ptos.

a. Hallar la distribución posterior.

* $\theta$: Proporción de solicitudes que presentan latencia alta
* **Dist. fundamental:**
  $$y | \theta \sim \text{Bernoulli}(\theta)$$
* **Dist. A priori:**
  $$\theta \sim \text{Beta}(\alpha, B)$$
  $$B = 9$$
  $$E(\theta) = 0.4$$

Datos adicionales:
* $n = 80$
* $\sum y_i = 30$

$$\theta | y \sim \text{Beta}(\alpha_n = 53.5, B_n = 59)$$

b. Calcular la probabilidad posterior de que la proporción de solicitudes con latencia alta sea mayor al 35%. 1.0 pto.

$$\Pr(\theta \ge 0.35 | y) = 1 - \Pr(\theta < 0.35 | y) = 0.9967829$$

### 54. Examen - Modelo Poisson-Gamma (Pregunta 4)

![foto 54](../fotos/54-261211-WA0034.jpg)

c. Calcular la probabilidad de que, en una nueva muestra de 6 solicitudes, menos de la mitad presenten latencia alta. $1.0\text{ ptos.}$

$\tilde{Y}|Y: \text{Beta-Binomial}(m = 6, \alpha_m = 53.5, \beta_m = 59)$

$P(\tilde{Y} < 3 | Y) = 0.30385$

4. Una agencia de monitoreo ambiental evalúa la calidad del aire en una zona urbana con alto tráfico vehicular. Como indicador, se mide el número de partículas contaminantes finas (PM2.5) por unidad de volumen de aire en distintos puntos de la ciudad. Para el análisis se toma una muestra de 10 puntos de monitoreo, seleccionados aleatoriamente durante un mismo periodo de tiempo, obteniéndose los siguientes valores:

| 2 | 1 | 0 | 3 | 2 | 1 | 2 | 1 | 0 | 3 |

Se asume que el número de partículas por unidad de volumen sigue una distribución de Poisson con parámetro $\theta$, que representa la tasa promedio de contaminación. Con base en estudios previos en zonas similares, se asume que la tasa sigue una distribución a priori conjugada con parámetro $\alpha = 10$ y varianza $0.625$.

a. Obtener la distribución posterior para $\theta$. $2.0\text{ ptos.}$

$Y_i$: número de partículas contaminantes finas (PM2.5) por unidad de volumen de aire en distintos puntos de la ciudad.

$\text{Dist. Fundamental}:$
$Y_i | \theta \sim \text{Poisson}(\theta)$
$\vec{Y} = (y_1, y_2, \dots, y_n)$

$\text{Dist. A priori}:$
$\theta \sim \text{Gamma}(\alpha, \beta) \quad \left( \alpha = 10, \text{Var}(\theta) = \frac{\alpha}{\beta^2} = 0.625 \to \beta = 4 \right)$

$\text{Dist. Posterior}:$
$\theta | Y \sim \text{Gamma}(\alpha_n = 25, \beta_n = 14)$

b. ¿Cuál es la probabilidad de que el número de partículas contaminantes, en un nuevo punto de monitoreo, sea menor que 3? $1.0\text{ pto.}$

$Pr(\tilde{Y} < 3 | Y) = 0.9981499$

c. ¿Cuál es la probabilidad de que el número total de partículas contaminantes, en una nueva muestra de 10 puntos de monitoreo, sea mayor que 15? $1.0\text{ pto.}$

$Pr(\tilde{Y} > 15 | Y) = 1 - Pr(\tilde{Y} \le 15 | Y) = 0.6426958$

$\tilde{Y}|Y: \text{Binomial Negativa}$
$m = 10$

La Molina, 26 de marzo del 2026

4

### 55. Modelo normal (Caso 2): distribución predictiva posterior (P.15)

![foto 55](../fotos/55-261210-WA0067.jpg)

P.15 : Modelo normal (Caso 2)

a. $\tilde{y} = \tilde{y}_i \quad \text{ent.} \quad f(\tilde{y}|\sigma^2) = f(y|\sigma^2)$

Dist. predictiva posterior:

$f(\tilde{y}|\underline{y}) \propto \int_0^\infty f(\tilde{y}|\sigma^2) \cdot f(\sigma^2|\underline{y}) \, d\sigma^2$

$= \int_0^\infty (\sigma^2)^{-\frac{1}{2}} \exp\left\{-\frac{1}{2\sigma^2}(\tilde{y}-\theta)^2\right\} \cdot (\sigma^2)^{-(\nu_n/2+1)} \exp\left\{-\frac{\nu_n \sigma_n^2}{2\sigma^2}\right\} \, d\sigma^2$

$= \frac{\Gamma(\nu/2)}{(\nu/2)^{\nu/2}} \frac{1}{s^\nu} \int_0^\infty \frac{(\nu/2)^{\nu/2} s^\nu (\sigma^2)^{-(\frac{\nu_{n+1}}{2}+1)}}{\Gamma(\nu/2)} \exp\left\{-\frac{(\nu_n+1)\left[\frac{(\tilde{y}-\theta)^2 + \nu_n \sigma_n^2}{\nu_n+1}\right]}{2\sigma^2}\right\} \, d\sigma^2$

$f(\tilde{y}|\underline{y}) \propto \frac{\Gamma(\nu/2)}{(\nu/2)^{\nu/2}} \frac{1}{s^\nu} [1]$

### 56. Ejercicio 11: Modelo exponencial con priori Gamma y distribución predictiva posterior

![foto 56](../fotos/56-261210-WA0068.jpg)

PD2.

P11. $y = \text{Duración de un modelo de batería (miles de horas)}$

$\text{Dist. fam.} \quad y | \lambda \sim \mathcal{E}(\lambda) \longrightarrow \underline{y} = (y_1, y_2, \dots, y_{10}) \quad \lambda = \text{tasa}$

$\text{Dist. a priori} \quad \lambda \sim \mathcal{G}(\alpha = 8, \beta = 4)$

a. $\underline{\text{Dist. posterior}} \quad \lambda | \underline{y} \sim \mathcal{G}(\alpha_{10} = 18, \beta_{10} = 54.5)$

b. $\Pr(0.2 < \lambda < 0.4 | \underline{y}) = \Pr(\lambda \le 0.4 | \underline{y}) - \Pr(\lambda \le 0.2 | \underline{y}) = 0.7904942$

c. $\underline{\text{Dist. pred. post.}} \quad \tilde{y} = \tilde{y}_{11}, \quad \tilde{w} = \tilde{y} + \beta_{10} \quad \text{ent.} \quad \tilde{w} | \underline{y} \sim \mathcal{Pa}(\alpha_n, \beta_n)$

$\Pr(\tilde{y} > 6 | \underline{y}) = \Pr(\tilde{y} + \beta_{10} > 6 + 54.5 | \underline{y}) = \Pr(\tilde{w} > 60.5 | \underline{y}) = 1 - \Pr(\tilde{w} \le 60.5 | \underline{y}) = 0.152595$

### 57. Modelo Bernoulli-Beta y distribución predictiva posterior

![foto 57](../fotos/57-261210-WA0079.jpg)

$y$: condición del artículo
$$y = \begin{cases} 1, & \text{defectuoso} \\ 0, & \text{no defectuoso} \end{cases}$$

Dist fundamental
$$y|\theta \sim \text{Be}(\theta)$$
$$\sum_{i=1}^{20} y_i = 13$$

Dist priori
$$\theta \sim \text{Beta}(\alpha=1, \beta=3)$$

(a) Dist post
$$\theta|y \sim \text{Beta}(\alpha_{20}=14, \beta_{20}=10)$$
$$\alpha_{20} = \sum y_i + \alpha, \quad \beta_{20} = n - \sum y_i + \beta$$

(b) 
$$P_r(0.60 \le \theta \le 0.90 | y) = P_r(\theta \le 0.90 | y) - P_r(\theta \le 0.60 | y) = 0.443737$$

$$\tilde{y} = \sum_{i=1}^{10} \tilde{y}_i$$

(c) Dist predictiva posterior
$$\tilde{y}|y \sim \text{BN}(\alpha_{20}=14, \beta_{20}=10)$$
$$1 - P_r(\tilde{y} < 5 | y) = 0.5808$$

$$\tilde{y} \sim \tilde{y}_i$$
$$\tilde{y} = \sum \tilde{y}_i$$
$$\tilde{y}|\underline{y} \sim \text{BN}(\alpha, \beta)$$

### 58. Modelo Poisson-Gamma para número de partículas contaminantes y distribución predictiva posterior

![foto 58](../fotos/58-261210-WA0080.jpg)

3. Dist. fnd. $y | \theta \sim \mathcal{P}(\theta)$
$\hookrightarrow \underline{\tilde{y}} = (\tilde{y}_1, \tilde{y}_2, \dots, \tilde{y}_m)$

Dist. predict. posterior: $\tilde{y} = \tilde{y}_i$

$\tilde{y} | \underline{y} \sim \text{BN}(\alpha_{10} = 6, \beta_{10} = 11)$

$\Pr(\tilde{y} < 3 | \underline{y}) = \Pr(\tilde{y} \le 2 | \underline{y}) = 0.9764601$

P10 $y = \text{número de partículas contaminantes por unidad de volumen de aire.}$

Dist. fnd. $y | \theta \sim \mathcal{P}(\theta)$

$\hookrightarrow \underline{y} = (2, 1, \dots, 1, 0, 3)$

Dist. posterior: $\theta | \underline{y} \sim \mathcal{G}(\alpha_{10} = 25, \beta_{10} = 14)$

Dist. a priori: $\theta \sim \mathcal{G}(\alpha = 10, \beta = 4)$

$\text{Var}(\theta) = \frac{\alpha}{\beta^2}$

### 59. Modelo Bernoulli-Beta: estado de cuenta y distribución predictiva posterior

![foto 59](../fotos/59-261210-WA0085.jpg)

$y$ : estado de cuenta

$$y = \begin{cases} 1 & \text{sospechoso} \\ 0 & \text{no sospechoso} \end{cases}$$

Dist. Fundamental:
$$y \mid \theta \sim \text{Be}(\theta)$$
$$\vec{y} = (y_1, \dots, y_n), \quad n = 15, \quad \sum_{i=1}^{15} y_i = 4$$

Dist. Priori:
$$\theta \sim \text{Beta}(\alpha = 2, \beta = 48)$$
$$E(\theta) = \frac{\alpha}{\alpha + \beta} = \frac{2}{2 + 48} = 0.04$$

Dist. Posterior:
$$\theta \mid \vec{y} \sim \text{Beta}(\alpha_{16} = 6, \beta_{16} = 48)$$

(a) $\Pr(\theta > 0.05 \mid \vec{y}) = 1 - \Pr(\theta \leqslant 0.05 \mid \vec{y}) = 0.894125$

Dist. Predictiva Posterior:
$$\tilde{y} = \sum \tilde{y}_i$$
$$\tilde{y} \mid \vec{y} \sim \text{BB}(n, \alpha, \beta)$$
$$\Pr(\tilde{y} > 1 \mid \vec{y}) = 1 - \Pr(\tilde{y} \leqslant 1 \mid \vec{y}) = 0.1038483$$

## Otros ejercicios resueltos

### 60. Distribución predictiva y propiedades para el modelo Bernoulli-Beta

![foto 60](../fotos/60-261203-WA0240.jpg)

$$f(\tilde{y}|\underline{y}) = \frac{\beta_n^{\alpha_n}}{\Gamma(\alpha_n)} \cdot \frac{\tilde{y}^{\tilde{y}}}{\tilde{y}!} \left[ \frac{\Gamma(\tilde{y}+\alpha_n)}{(\tilde{\tau}+\beta_n)^{\tilde{y}+\alpha_n}} \right] ; \quad \tilde{y} = 0, 1, 2, \dots$$

$$= \frac{\Gamma(\tilde{y}+\alpha_n)}{\Gamma(\alpha_n)\tilde{y}!} \left( \frac{\tilde{\tau}}{\tilde{\tau}+\beta_n} \right)^{\tilde{y}} \left( \frac{\beta_n}{\tilde{\tau}+\beta_n} \right)^{\alpha_n}$$

$$= \frac{\Gamma(\tilde{y}+\alpha_n)}{\Gamma(\alpha_n)\tilde{y}!} \left( \frac{\frac{\beta_n}{\tilde{\tau}}}{1 + \frac{\beta_n}{\tilde{\tau}}} \right)^{\tilde{y}} \left( \frac{1}{1 + \frac{\beta_n}{\tilde{\tau}}} \right)^{\alpha_n}$$

$$\text{P.5}: \quad \text{Dist. fund.}: y|\theta \sim \mathcal{B}(\theta)$$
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

### 61. Modelo con distribución a priori Gamma Inversa y distribución posterior conjugada

![foto 61](../fotos/61-261203-WA0086.jpg)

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

### 62. Modelo Laplace y distribución posterior con priori Gamma Inversa

![foto 62](../fotos/62-261203-WA0133.jpg)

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

### 63. Problema 1 sobre modelo de mezcla y probabilidad a posteriori

![foto 63](../fotos/63-261203-WA0147.jpg)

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

### 64. Ejercicios de modelos de un parámetro (Problemas 2 y 3)

![foto 64](../fotos/64-261203-WA0146.jpg)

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

### 65. Problema 3: Priori de Jeffreys y distribución a posteriori para la escala de la distribución Laplace

![foto 65](../fotos/65-261203-WA0210.jpg)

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

### 66. Ejercicio 4: Modelo Bernoulli con priori de mixtura y distribución predictiva posterior

![foto 66](../fotos/66-261203-WA0211.jpg)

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

### 67. Modelos de un parámetro: Normal con varianza desconocida y Exponencial (P.1 y P.2)

![foto 67](../fotos/67-261203-WA0208.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

**P.1**
a. $y = \text{tiempo de respuesta (segundos) de una API crítica}$

$\text{Dist. fund.}: y \mid \sigma^2 \sim N(\theta = 0.2, \sigma^2)$

$\text{Dist. a priori}: \sigma^2 \sim \chi_{inv}^2 (\nu_0 = 5, \sigma_0^2 = 0.004)$

$\text{Dist. posterior}: \sigma^2 \mid \underline{y} \sim \chi_{inv}^2 (\nu_{16} = 21, \sigma_{16}^2 = 0.0009595714)$

b. $\Pr(\sigma < 0.03 \mid \underline{y}) = 0.3773425$

c. $\tilde{y} = \sum_{i=1}^5 \tilde{y}_i \quad \text{Dist. predictiva post}: \tilde{y} \mid \underline{y} \sim t_{\nu_{16}}(50, 5\sigma_{16}^2)$

$\Pr(\tilde{y} > 1.005 \mid \underline{y}) = 0.47715689$

**P.2**
a. $y = \text{tiempo (unids de horas) que un microservicio permanece [ilegible]}$

$\text{Dist. fund.}: y \mid \lambda \sim E(\lambda)$

$\text{Dist. a priori}: \lambda \sim G(\alpha_0 = 6, \beta = 2)$

$\text{Dist. post.}: \lambda \mid \underline{y} \sim G(\alpha_{10} = 16, \beta_{10} = 42.1)$

b. $\Pr(0.2 < \lambda < 0.5 \mid \underline{y}) = 0.8781076$

c. $\tilde{y} = \sum_{i=1}^5 \tilde{y}_i \quad \text{Dist. pred. post.}: \tilde{z} = \frac{\tilde{y}}{\beta_{10}} \sim \text{Bp}(m = 5, d_{10} = 16)$

$\Pr(12 < \tilde{y} < 25 \mid \underline{y}) = 0.4517463$

## Exámenes

### 68. Evaluación de Conocimientos 2 Estadística Bayesiana - Pregunta 1

![foto 68](../fotos/68-261211-WA0011.jpg)

Universidad Nacional Agraria La Molina
Departamento de Estadística Informática
Ciclo 2025 - 1
Grupo H

*Evaluación de Conocimientos 2 Estadística Bayesiana*

1. Para obtener una medida de calidad particular se toman $5$ observaciones independientes desde la distribución:

$$f(y|\theta) = \frac{y}{\theta} \exp\left\{-\frac{y^2}{2\theta}\right\} \propto \theta^{-n} \exp\left\{-\frac{y^2}{1\theta}\right\}$$

De experiencias pasadas se sabe que la distribución de $\theta$ es sesgada hacia la derecha cuya media y varianza son tres y nueve respectivamente. Suponga que se decide utilizar una distribución gamma inversa $(\alpha, \beta)$ para $\theta$.

a. Obtener la distribución posterior si las observaciones obtenidas en la muestra fueron: $1.31, 2.16, 1.82, 3.21$ y $2.81$. $3.0\text{ ptos.}$

* $L(\theta|y) \propto \theta^{-n} \exp\left\{-\frac{\sum y_i^2}{2\theta}\right\} \quad f(\theta) \propto \theta^{-(\alpha+1)} \exp\left\{-\frac{\beta}{\theta}\right\}$
* $f(\theta|y) \propto \theta^{-n} \exp\left\{-\frac{\sum y_i^2}{2\theta}\right\} \cdot \theta^{-(\alpha+1)} \exp\left\{-\frac{\beta}{\theta}\right\} \quad \cdot n = 5 \quad \cdot \sum y_i^2 = 27.8943$
* $f(\theta|y) \propto \theta^{-(n+\alpha+1)} \exp\left\{-\left(\frac{\sum y_i^2/2 + \beta}{\theta}\right)\right\}$
* $\theta|y \sim \text{GI}(\alpha_n = \alpha+n; \, \beta_n = \frac{\sum y_i^2}{2} + \beta)$

$$+\frac{\beta}{\alpha-1} = 3 \quad +\frac{\beta^2}{(\alpha-1)^2} \cdot \frac{1}{\alpha-2} = 9 \rightarrow \alpha = 3; \, \beta = 6$$

$$\theta|y \sim \text{GI}(\alpha_n = 8; \, \beta_n = 19.94715)$$

b. Hallar el estimador de $\theta$ para las funciones pérdida valor absoluto y $0-1$. Presentar los códigos usados en R. $1.0\text{ pto.}$

* $\text{Valor absoluto} : \quad \text{mediana} = \text{qinvgamma}(0.5, 8, 19.94715) = 2.600926$

* $0-1 : \quad \text{moda} = \frac{\beta_n}{\alpha_n+1} = \frac{19.94715}{8+1} = 2.21635$

### 69. Evaluación 2: Distribución posterior para modelo Nakagami con parámetro $\theta$ desconocido

![foto 69](../fotos/69-261211-WA0018.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026 - 1
Grupo H

Evaluación de Conocimientos 2 de Estadística Bayesiana

Nombre: [ilegible]

1. Una planta de manufactura utiliza un sistema automatizado de inspección de calidad. El tiempo de operación continua (en horas) entre reinicios del sistema se modela mediante una distribución Nakagami:

$$f(y|\theta) = \frac{2m^m}{\Gamma(m)\theta^m} y^{2m-1} \exp\left\{-\frac{my^2}{\theta}\right\} \quad y > 0$$

para $m = 2$ y $\theta$ es un parámetro que mide la estabilidad operativa del sistema. A partir de experiencias previas en otras plantas, el departamento de ingeniería considera que $\theta$ tiene una distribución gamma inversa $\text{GI}(\alpha = 8, \beta = 700)$. Se registran los siguientes tiempos de operación continua (horas) para una muestra aleatoria de diez ciclos:

| 7.4 | 8.2 | 7.8 | 6.9 | 8.1 | 7.3 | 8.4 | 7.6 | 7.9 | 8.0 |

**a.** Hallar la distribución posterior y el valor de sus parámetros. (2.5 ptos)

*Resolución manuscrita:*

$y = \text{tiempo de operación continua (horas)}$

Dist. f.d.: $y|\theta \sim \text{Nag}(\theta, m=2)$
$$f(y|\theta) \propto \theta^{-m} \exp\left\{-\frac{m y^2}{\theta}\right\}$$

F.v.: 
$$L(\theta|\underline{y}) \propto \theta^{-2n} \exp\left\{-\frac{2 \sum_{i=1}^n y_i^2}{\theta}\right\}$$

Dist. a priori: $\theta \sim \text{GI}(\alpha, \beta)$
$$f(\theta) \propto \theta^{-(\alpha+1)} \exp\left\{-\frac{\beta}{\theta}\right\}$$

Dist. post:
$$f(\theta|\underline{y}) \propto \theta^{-(\alpha + 2n + 1)} \exp\left\{-\frac{2 \sum_{i=1}^n y_i^2 + \beta}{\theta}\right\}$$

$$\theta|\underline{y} \sim \text{GI}\left(\alpha_n = \alpha + 2n, \beta_n = 2 \sum_{i=1}^n y_i^2 + \beta\right)$$

$$\theta|\underline{y} \sim \text{GI}(\alpha_{10} = 28, \beta_{10} = 1908.16)$$

### 70. Distribución de Nakagami, función de verosimilitud y distribución posterior

![foto 70](../fotos/70-261211-WA0036.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

c. Calcular $\Pr(\sigma \ge 2 | y = 5)$. 1.5 ptos.

$$\Pr(\sigma \ge 2 | y = 5) = 1 - \Pr(\sigma \le 2 | y = 5)$$

$$= 1 - \left( \frac{\sqrt{2}}{2\pi} \times \frac{\exp\left\{-\frac{2}{2(5-1)}\right\}}{(5-10)^{3/2}} \times 0.5 \right) [ilegible]$$

2. Sea la distribución de Nakagami definida por:

$$f(y | \theta) = \frac{2 m^m}{\Gamma(m) \theta^m} y^{2m-1} \exp\left\{-\frac{m y^2}{\theta}\right\}$$

para $y > 0$, $\theta > 0$ y $m > 1/2$ es conocido. Suponga que la distribución a priori para $\theta$ es gamma inversa$(\alpha, \beta)$.

a. Hallar la función de verosimilitud considerando $n$ observaciones obtenidas al azar desde la distribución fundamental. 2.0 ptos.

$$L(\theta | y) \propto \frac{1}{\theta^m} \times \exp\left\{-\frac{m y_1^2}{\theta}\right\} \times \frac{1}{\theta^m} \times \exp\left\{-\frac{m y_2^2}{\theta}\right\}$$

$$\dots$$

$$L(\theta | y) \propto \frac{1}{\theta^{nm}} \times \exp\left\{-\frac{m \sum_{i=1}^n y_i^2}{\theta}\right\}$$

b. Obtener la distribución posterior. 1.5 ptos.

$$f(\theta) = \frac{\beta^\alpha}{\Gamma(\alpha)} \times \theta^{-(\alpha+1)} \times e^{-\beta/\theta} \quad ; \quad \theta > 0$$

$$f(\theta | y) \propto L(\theta | y) f(\theta) \Rightarrow \theta^{-(\alpha+1)} \times \exp\left\{-\frac{\beta}{\theta}\right\} \times \theta^{-(nm)} \times \exp\left\{-\frac{m \sum_{i=1}^n y_i^2}{\theta}\right\}$$

$$= \theta^{-(\alpha + nm + 1)} \times \exp\left\{ -\frac{1}{\theta} \left( \beta + m \sum_{i=1}^n y_i^2 \right) \right\}$$

$$\theta | y \sim \text{Gamma Inversa}\left(\alpha_n = \alpha + nm, \beta_n = m \sum_{i=1}^n y_i^2 + \beta\right)$$

### 71. Examen - Distribución de Lévy y distribución posterior para sigma

![foto 71](../fotos/71-261211-WA0037.jpg)

Universidad Nacional Agraria La Molina  
Departamento de Estadística e Informática  
Ciclo 2026-1  
Grupo H  

... tiene distribución de Lévy con parámetro de locación $\mu = 3$ y parámetro de escala $\sigma$, cuya función de densidad es:

$$f(y|\mu,\sigma) = \sqrt{\frac{\sigma}{2\pi}} \frac{\exp\left\{-\frac{\sigma}{2(y-\mu)}\right\}}{(y-\mu)^{3/2}}$$

para $y > \mu$. Además, se sabe que $\sigma$ solo puede tomar los valores $2, 4$ y $6$ con probabilidades iguales a $0.5, 0.3$ y $0.2$ respectivamente.

a. Hallar la distribución marginal de $y$. $2.0 \text{ ptos.}$

$f(\sigma=2) = 0.5$  
$f(\sigma=4) = 0.3$  
$f(\sigma=6) = 0.2$  

$$f(y) = \sum_{\sigma} f(y|\sigma) f(\sigma)$$

$$f(y) = \sqrt{\frac{2}{2\pi}} \frac{\exp\left\{-\frac{2}{2(y-3)}\right\}}{(y-3)^{3/2}} \times 0.5 + \sqrt{\frac{4}{2\pi}} \frac{\exp\left\{-\frac{4}{2(y-3)}\right\}}{(y-3)^{3/2}} \times 0.3 + \sqrt{\frac{6}{2\pi}} \frac{\exp\left\{-\frac{6}{2(y-3)}\right\}}{(y-3)^{3/2}} \times 0.2$$

para $y > 3$.

b. Hallar la distribución posterior para $\sigma$. $2.0 \text{ ptos.}$

$$f(\sigma|y) = \frac{f(y|\sigma) f(\sigma)}{f(y)}$$

$$f(\sigma|y) = \begin{cases} 
\frac{\sqrt{\frac{2}{2\pi}} \frac{\exp\left\{-\frac{2}{2(y-3)}\right\}}{(y-3)^{3/2}} \times 0.5}{f(y)}, & \text{si } \sigma = 2 \\ 
\frac{\sqrt{\frac{4}{2\pi}} \frac{\exp\left\{-\frac{4}{2(y-3)}\right\}}{(y-3)^{3/2}} \times 0.3}{f(y)}, & \text{si } \sigma = 4 \\ 
\frac{\sqrt{\frac{6}{2\pi}} \frac{\exp\left\{-\frac{6}{2(y-3)}\right\}}{(y-3)^{3/2}} \times 0.2}{f(y)}, & \text{si } \sigma = 6 
\end{cases}$$

### 72. Ejemplo 12 - Distribución, verosimilitud, priori y posterior

![foto 72](../fotos/72-261210-WA0090.jpg)

12)

DIST. Y

$$f(y|\sigma) = \frac{y}{\sigma} \exp\left(-\frac{y^2}{2\sigma}\right), \quad y > 0$$

FUN. VEROSIMILITUD

$$L(\sigma|\underset{\sim}{y}) = \frac{\prod y_i}{\sigma^n} \exp\left(-\frac{\sum y_i^2}{2\sigma}\right)$$

DIST. PRIORI

$$\sigma \sim GI(\alpha, \beta)$$

$$f(\sigma) = \frac{\beta^\alpha}{\Gamma(\alpha)} \sigma^{-(\alpha+1)} \exp\left(-\frac{\beta}{\sigma}\right)$$

DIST. POSTERIOR

$$f(\sigma|\underset{\sim}{y}) \propto \sigma^{-n} \exp\left(-\frac{\sum y_i^2}{2\sigma}\right) \cdot \sigma^{-(\alpha+1)} \exp\left(-\frac{\beta}{\sigma}\right)$$

$$f(\sigma|\underset{\sim}{y}) \propto \sigma^{-(\alpha+n)} \exp\left[-\left(\frac{\sum y_i^2}{2} + \beta\right) \frac{1}{\sigma}\right]$$

$$\sigma|\underset{\sim}{y} \sim GI\left(\alpha_n, \beta_n = \frac{\sum y_i^2}{2} + \beta\right)$$
