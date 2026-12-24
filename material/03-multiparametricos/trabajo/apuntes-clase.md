# Modelos multiparamétricos: apuntes de clase

> Transcripción automática de las fotos, todavía sin revisar. Ante una duda, manda la foto.

## Priori de Jeffreys multiparamétrica

### 1. Modelos multiparamétricos: distribución conjunta y marginal a posteriori

![foto 1](../fotos/01-261203-WA0183.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

Jeffreys
[ilegible] Hallar la dis[ilegible] a $\theta = (\mu, \sigma^2)$.
$\pi_1, \pi_2, \pi_3$). Ha[ilegible] e Jeffreys para[ilegible]

Modelos multiparamétricos

$f(\underline{y} | \theta_1, \theta_2, \theta_3)$ objetivo $\theta_1, \theta_2$

Dist. fund. : $y | \theta_1, \theta_2, \theta_3 = y | \underline{\theta}$
$\hookrightarrow \underline{y} = (y_1, y_2, \dots, y_n)$

Dist. a priori : $\underline{\theta} = (\theta_1, \theta_2, \theta_3) \sim$ vector aleatorio para v.a.c.
$f(\underline{\theta}) = f(\theta_1, \theta_2, \theta_3)$

Dist. post. conjunta : $f(\underline{\theta} | \underline{y}) = f(\theta_1, \theta_2, \theta_3 | \underline{y})$

Dist. post. marginal : $f(\theta_1 | \underline{y}) = \iint_{\theta_2 \theta_3} f(\theta_1, \theta_2, \theta_3 | \underline{y}) d\theta_3 d\theta_2$

$f(\theta_1, \theta_2 | \underline{y}) = \int_{\theta_3} f(\theta_1, \theta_2, \theta_3 | \underline{y}) d\theta_3$

### 2. Priori de Jeffreys multiparamétrica para la normal con media y varianza desconocidas

![foto 2](../fotos/02-261203-WA0186.jpg)

Modelos multiparamétricos

$$J_{12} = \frac{\partial \ln f}{\partial \mu} = \frac{y - \mu}{\phi}$$

$$\frac{\partial^2 \ln f}{\partial \mu \partial \phi} = -\frac{y - \mu}{\phi^2}$$

$$J_{12} = -E_y \left[ -\frac{y - \mu}{\phi^2} \mid \underline{\theta} \right] = \frac{1}{\phi^2} E_y [y - \mu \mid \underline{\theta}] = 0$$

$$J(\underline{\theta}) = \begin{bmatrix} \frac{1}{\phi} & 0 \\ 0 & 2\phi^2 \end{bmatrix}$$

$$\det(J(\underline{\theta})) = \frac{1}{2\phi^3} \quad \text{entonces} \quad f(\underline{\theta}) \propto \left| \frac{1}{2\phi^3} \right|^{\frac{1}{2}}$$

$$f(\underline{\theta}) \propto \phi^{-\frac{3}{2}}$$

$$f(\underline{\theta}) \propto (\sigma^2)^{-\frac{3}{2}}$$

$$\text{Finalmente: } f(\underline{\theta}) = f(\mu, \sigma^2) \propto \sigma^{-3}, \quad \mu \in \mathbb{R}, \sigma > 0$$

### 3. Ejemplo de cálculo de la matriz de información de Fisher para el modelo normal con media y varianza desconocidas

![foto 3](../fotos/03-261203-WA0184.jpg)

Ejemplo:

$y \mid \underline{\theta} \sim N(\mu, \sigma^2), \quad \underline{\theta} = (\mu, \sigma^2), \quad \phi = \sigma^2$

$$J(\underline{\theta}) = \begin{bmatrix} J_{11} & J_{12} \\ J_{21} & J_{22} \end{bmatrix}$$

$$f(y \mid \underline{\theta}) = \frac{1}{\sqrt{2\pi}\phi^{1/2}} \exp\left\{ -\frac{1}{2\phi} (y - \mu)^2 \right\} \; ; \; y \in \mathbb{R}$$

$$\log f(y \mid \underline{\theta}) \propto -\frac{1}{2} \log \phi - \frac{1}{2\phi} (y - \mu)^2$$

$J_{11}:$
$$\frac{\partial \log f}{\partial \mu} = \frac{y - \mu}{\phi}$$

$$\frac{\partial^2 \log f}{\partial \mu^2} = -\frac{1}{\phi}$$

$$J_{11} = -\mathbb{E}_y \left[ -\frac{1}{\phi} \mid \underline{\theta} \right] = \frac{1}{\phi}$$

$J_{22}:$
$$\frac{\partial \log f}{\partial \phi} = -\frac{1}{2\phi} + \frac{(y - \mu)^2}{2\phi^2}$$

$$\frac{\partial^2 \log f}{\partial \phi^2} = \frac{1}{2\phi^2} - \frac{(y - \mu)^2}{\phi^3}$$

$$J_{22} = -\mathbb{E}_y \left[ \frac{1}{2\phi^2} - \frac{(y - \mu)^2}{\phi^3} \mid \underline{\theta} \right] = -\frac{1}{2\phi^2} + \mathbb{E}_y \left[ \frac{(y - \mu)^2}{\phi^3} \mid \underline{\theta} \right]$$

$$= -\frac{1}{2\phi^2} + \frac{1}{\phi^3} \operatorname{Var}_y[y \mid \underline{\theta}]$$

$$= -\frac{1}{2\phi^2} + \frac{\phi}{\phi^3} = -\frac{1}{2\phi^2} + \frac{1}{\phi^2} = \frac{1}{2\phi^2}$$

### 4. Priori de Jeffreys multiparamétrica para la distribución Gamma (Práctica 3, pregunta 3.b)

![foto 4](../fotos/04-261203-WA0213.jpg)

### Tercera Práctica Dirigida Bayes.pdf (Proyección)

3. Determine la distribución a... siguientes distribuciones:
   a. $\operatorname{Normal}(\mu, \sigma^2)$. Respues...
   b. $\operatorname{Gamma}(\alpha, \beta)$. Respues...
   c. Gamma inversa$(\alpha, \beta)$.
   d. $\operatorname{Lognormal}(\mu, \sigma^2)$. Su... entonces $w \mid \sigma^2 \sim \operatorname{Norma}$...

4. Algunos geólogos y meto... métodos usados para enc... acumulado en ellos. En un... sedimentos en el Bloody C... sedimento llamado Older... Suponga que la cantidad $C$...
   a. Obtener un intervalo... distribución a priori...

---

### Desarrollo en Pizarra

$$\theta = (\alpha, \beta)$$

$$3.b)\ f(y, \theta) = \frac{\beta^\alpha}{\Gamma(\alpha)} y^{\alpha-1} \exp\{-\beta y\}$$

$$\log f = \alpha \log(\beta) - \log(\Gamma(\alpha)) + (\alpha-1)\log(y) - \beta y$$

$$J_{11}: \frac{d\log f}{d\alpha} = -\text{digamma}(\alpha) + \log(\beta) + \log(y)$$

$$\frac{d^2\log f}{d\alpha^2} = -\text{trigamma}(\alpha)$$

$$J_{11} = -E[-\text{trigamma}(\alpha) \mid \theta] = \text{trigamma}(\alpha)$$

$$J_{12} = J_{21}:\ \frac{d\log f}{d\alpha d\beta} = \frac{1}{\beta}, \quad J_{12} = J_{21} = -E\left[\frac{1}{\beta} \mid \theta\right] = -\frac{1}{\beta}$$

$$J_{22}:\ \frac{d\log f}{d\beta} = \frac{\alpha}{\beta} - y, \quad \frac{d^2\log f}{d\beta^2} = -\frac{\alpha}{\beta^2}, \quad J_{22} = -E\left[-\frac{\alpha}{\beta^2} \mid \theta\right] = \frac{\alpha}{\beta^2}$$

$$J(\theta) = \begin{bmatrix} J_{11} & J_{12} \\ J_{21} & J_{22} \end{bmatrix} = \begin{bmatrix} \text{trigamma}(\alpha) & -\frac{1}{\beta} \\ -\frac{1}{\beta} & \frac{\alpha}{\beta^2} \end{bmatrix}$$

$$J(\theta) = \begin{bmatrix} \text{trigamma}(\alpha) & -\frac{1}{\beta} \\ -\frac{1}{\beta} & \frac{\alpha}{\beta^2} \end{bmatrix}$$

$$f(\theta) = \left[ \text{trigamma}(\alpha) \frac{\alpha}{\beta^2} - \left(-\frac{1}{\beta}\right)^2 \right]^{1/2}$$

$$f(\theta) \propto \beta^{-1} \left[ \alpha \text{trigamma}(\alpha) - 1 \right]^{1/2}$$

### 5. Priori de Jeffreys multiparamétrica para distribución Inversa Gamma, ejercicio 3.c

![foto 5](../fotos/05-261203-WA0212.jpg)

3. c.

$f(y, \underline{\theta}) = \frac{\beta^\alpha}{\Gamma(\alpha)} \cdot y^{-(\alpha+1)} \cdot \exp\left\{-\frac{\beta}{y}\right\}, \quad y > 0$

$\underline{\theta} = (\alpha, \beta)$

$\log f = \alpha \log(\beta) - \log(\Gamma(\alpha)) - (\alpha+1)\log(y) - \frac{\beta}{y}$

$f(\underline{\theta}) = \begin{bmatrix} \alpha \, \text{trigamma}(\alpha) & \frac{-1}{\beta} \\ \frac{-1}{\beta} & \frac{\alpha}{\beta^2} \end{bmatrix}$

$J_{11}:$
$\frac{d \log f}{d\alpha} = \log(\beta) - \text{digamma}(\alpha) - \log(y)$
$\frac{d^2 \log f}{d\alpha^2} = -\text{trigamma}(\alpha) \implies J_{11} = -E[-\text{trigamma}(\alpha) | \underline{\theta}] = \text{trigamma}(\alpha)$

$J_{12} = J_{21}:$
$\frac{d^2 \log f}{d\alpha d\beta} = \frac{1}{\beta}$
$J_{12} = J_{21} = -E\left[\frac{1}{y} \Big| \underline{\theta}\right] = -\frac{1}{\beta}$

$J_{22}:$
$\frac{d \log f}{d\beta} = \frac{\alpha}{\beta} - \frac{1}{y}$
$\frac{d^2 \log f}{d\beta^2} = -\frac{\alpha}{\beta^2}$
$J_{22} = -E\left[-\frac{\alpha}{\beta^2} \Big| \underline{\theta}\right] = \frac{\alpha}{\beta^2}$

$f(\underline{\theta}) \propto \left[ \frac{\alpha \, \text{trigamma}(\alpha)}{\beta^2} - \frac{1}{\beta^2} \right]^{1/2}$

$f(\underline{\theta}) \propto \beta^{-1} [\alpha \, \text{trigamma}(\alpha) - 1]^{1/2}$

### 6. Ejercicio 3.c: Priori de Jeffreys multiparamétrica y matriz de información de Fisher

![foto 6](../fotos/06-261203-WA0215.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

3.c:

$\text{Var}(w) = E(w^2) - (E(w))^2$

$\phi = E(w^2) - 0$

$E(w^2) = \phi$

$J_{11} = -\frac{1}{2\phi^2} + \frac{1}{\phi^3} E(w^2|\theta)$

$= -\frac{1}{2\phi^2} + \frac{1}{\phi^3} \cdot \phi$

$= -\frac{1}{2\phi^2} + \frac{1}{\phi^2}$

$= \frac{-\phi^2 + 2\phi^2}{2\phi^4}$ [ilegible]

$= \frac{1}{2\phi^2}$

$J(\underline{\theta}) = \begin{bmatrix} \frac{1}{\phi} & 0 \\ 0 & \frac{1}{2\phi^2} \end{bmatrix}$

$= \frac{1}{2(\phi)^3} - 0$

$f(\underline{\theta}) \propto \left[ \frac{1}{|\phi^3|} \right]^{\frac{1}{2}}$

$f(\underline{\theta}) \propto \left( \frac{1}{\sigma^3} \right)^{\frac{1}{2}}$

$f(\underline{\theta}) \propto \frac{1}{\sigma^3}$

$f(\underline{\theta}) \propto \sigma^{-3}$

### 7. Derivación de la matriz de información de Fisher para la distribución Log-Normal biparamétrica (Ejercicio 3.d)

![foto 7](../fotos/07-261203-WA0216.jpg)

3.d) $\text{log-normal}(M, \sigma^2), \quad \underline{\theta} = (M, \sigma^2)$

$$f(y|\underline{\theta}) = \frac{1}{\sqrt{2\pi}} \cdot \frac{1}{(\sigma^2)^{1/2}} \cdot \frac{1}{y} \exp\left(-\frac{1}{2\sigma^2}(\log(y)-M)^2\right)$$

$$\log f = -\log(\sqrt{2\pi}) - \frac{1}{2}\log(\sigma^2) - \log(y) - \frac{1}{2\sigma^2}(\log(y)-M)^2$$

$J_{11}$:
$$\frac{d\log f}{dM} = -\frac{2(\log(y)-M)}{2\sigma^2}(-1) = \frac{\log(y)-M}{\sigma^2}$$

$$\frac{d^2\log f}{dM^2} = -\frac{1}{\sigma^2}$$

$$J_{11} = -E\left[-\frac{1}{\sigma^2}\Big|\underline{\theta}\right] = \frac{1}{\sigma^2}$$

---

Sea $\sigma^2 = \phi$:

$J_{12} = J_{21}$:
$$\frac{d\log f}{dMd\phi} = \left((\log(y)-M)(\phi^{-1})\right)' = -\phi^{-2}(\log(y)-M) = -\frac{\log(y)-M}{\phi^2}$$

$$J_{12} = J_{21} = -E\left[-\frac{\log(y)-M}{\phi^2}\Big|\underline{\theta}\right] = -\frac{1}{\phi^2} E[\log(y)-M|\underline{\theta}] = 0$$

Notas auxiliares:
$$W = \log(y) - M$$
$$W + M = \log(y)$$
$$e^{W+M} = e^{\log(y)}$$
$$e^W e^M = y \implies e^W = y$$
$$\frac{dy}{dw} = e^W, \quad J = e^W$$

---

Sección derecha:

$$f(w|\underline{\theta}) = e^{W+M} \cdot \frac{1}{\sqrt{2\pi}} \frac{1}{\phi^{1/2}} \cdot \frac{1}{e^{w+M}} \cdot \exp\left(-\frac{(w+M-M)^2}{2\phi}\right)$$

$$= \frac{1}{\sqrt{2\pi}} \cdot \frac{1}{\phi^{1/2}} \cdot \exp\left(-\frac{w^2}{2\phi}\right) = \frac{1}{\sqrt{2\pi}\sqrt{\phi}} \exp\left(-\frac{(w-0)^2}{2\phi}\right)$$

$$W|\underline{\theta} \sim \mathcal{N}(M=0, \phi=\sigma^2)$$

$J_{22}$:
$$\frac{d\log f}{d\phi} = -\frac{1}{\phi} + \frac{(\log(y)-M)^2}{2\phi^2}$$

$$\frac{d^2\log f}{d\phi^2} = \frac{1}{2\phi^2} - \frac{(\log(y)-M)^2}{\phi^3}$$

$$= -E\left[\frac{1}{2\phi^2} - \frac{(\log(y)-M)^2}{\phi^3}\right] = -\frac{1}{2\phi^2} + \frac{1}{\phi^3} E(W^2)$$

### 8. Pregunta 4: Matriz de información de Fisher y priori de Jeffreys multiparamétrica

![foto 8](../fotos/08-261203-WA0261.jpg)

P.4:

$$ \frac{\partial \log f}{\partial m} = \log m + 1 - \text{digamma}(m) - \log \varphi + 2\log y - \frac{y^2}{\varphi} $$

$$ \frac{\partial^2 \log f}{\partial m^2} = \frac{1}{m} - \text{trigamma}(m) \quad \quad J_{11} = \text{trigamma}(m) - \frac{1}{m} $$

$$ \frac{\partial \log f}{\partial \varphi} = -\frac{m}{\varphi} + \frac{m y^2}{\varphi^2} $$

$$ \frac{\partial^2 \log f}{\partial \varphi^2} = \frac{m}{\varphi^2} - \frac{2my^2}{\varphi^3} \quad \quad J_{22} = \frac{2}{\varphi^2} E\left[\frac{my^2}{\varphi} \middle| \theta\right] $$

$$ w = \frac{my^2}{\varphi} \quad \text{ent.} \quad w|\theta \sim G(\alpha=m, \beta=1) \quad E[w|\theta] = m $$

$$ J_{22} = \frac{m}{\varphi^2} $$

$$ \frac{\partial^2 \log f}{\partial m \partial \varphi} = -\frac{1}{\varphi} + \frac{y^2}{\varphi^2} $$

$$ J_{12} = -\frac{1}{\varphi} + \frac{1}{m\varphi} E\left[\frac{my^2}{\varphi} \middle| \theta\right] = 0 $$

$$ J(\theta) = \begin{bmatrix} \text{trigamma}(m) - \frac{1}{m} & 0 \\ 0 & \frac{m}{\varphi^2} \end{bmatrix} $$

$$ f(\theta) \propto \varphi^{-1} \left(\text{trigamma}(m) - \frac{1}{m}\right)^{-1/2} $$

## Normal: priori no informativa

### 9. Modelo normal con media y varianza desconocidas - Caso 1: Priori no informativa y verosimilitud

![foto 9](../fotos/09-261203-WA0192.jpg)

Modelo normal

Caso 1 · Dist a priori no informativa

Dist fnd: $y \mid \mu, \sigma^2 \sim N(\mu, \sigma^2)$
$\to \underline{y} = (y_1, y_2, \dots, y_n)$

F. V.
$$L(\mu, \sigma^2 \mid \underline{y}) = \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{-\frac{1}{2\sigma^2}(y_1-\mu)^2\right\} \dots \frac{1}{\sqrt{2\pi}\sigma} \exp\left\{-\frac{1}{2\sigma^2}(y_n-\mu)^2\right\}$$

$$\propto \sigma^{-n} \exp\left\{-\frac{1}{2\sigma^2} \sum_{i=1}^n (y_i - \mu)^2\right\}$$

$$\sum_{i=1}^n (y_i - \mu)^2 = \sum_{i=1}^n ((y_i - \bar{y}) - (\mu - \bar{y}))^2 = \sum_{i=1}^n \left[(y_i - \bar{y})^2 - 2(y_i - \bar{y})(\mu - \bar{y}) + (\mu - \bar{y})^2\right]$$

$$= \sum_{i=1}^n (y_i - \bar{y})^2 - 2(\mu - \bar{y}) \sum_{i=1}^n (y_i - \bar{y}) + n(\mu - \bar{y})^2$$

$$= (n-1)s^2 + n(\mu - \bar{y})^2$$

entonces $L(\mu, \sigma^2 \mid \underline{y}) \propto \sigma^{-n} \exp\left\{-\frac{1}{2\sigma^2} \left[(n-1)s^2 + n(\mu - \bar{y})^2\right]\right\}$

### 10. Modelo normal con media y varianza desconocidas: distribución posterior y condicionales

![foto 10](../fotos/10-261203-WA0194.jpg)

$$\text{Dist. a priori} \quad f(\mu, \sigma^2) \propto \sigma^{-2}$$

$$\text{Dist. posterior}$$

$$f(\mu, \sigma^2 | \underline{y}) \propto L(\mu, \sigma^2 | \underline{y}) f(\mu, \sigma^2)$$

$$\propto \sigma^{-n-2} \exp\left\{ -\frac{1}{2\sigma^2} \left[ (n-1)s^2 + n(\mu - \bar{y})^2 \right] \right\}$$

$$\propto \sigma^{-n-2} \exp\left\{ -\frac{(n-1)s^2}{2\sigma^2} \right\} \exp\left\{ -\frac{n(\mu - \bar{y})^2}{2\sigma^2} \right\}$$

$$\text{OBJETIVO: } f(\mu, \sigma^2 | \underline{y}) \searrow \begin{cases} f(\mu | \underline{y}) \\ f(\sigma^2 | \underline{y}) \end{cases}$$

$$-\left(\frac{n-1}{2} + 1\right) = -\left(\frac{n+1}{2}\right) = \sigma^{-(n+1)}$$

$$f(\mu, \sigma^2 | \underline{y}) \propto (\sigma^2)^{-\frac{1}{2}} \exp\left\{ -\frac{n(\mu - \bar{y})^2}{2\sigma^2} \right\} \cdot (\sigma^2)^{-\left(\frac{n-1}{2} + 1\right)} \exp\left\{ -\frac{(n-1)s^2}{2\sigma^2} \right\}$$

$$\underbrace{\quad\quad\quad\quad\quad\quad\quad\quad\quad\quad}_{\displaystyle f(\mu | \sigma^2, \underline{y}) \sim N\left(\bar{y}, \frac{\sigma^2}{n}\right)} \quad \underbrace{\quad\quad\quad\quad\quad\quad\quad\quad\quad\quad}_{\displaystyle f(\sigma^2 | \underline{y}) \sim \chi_{\text{inv}}^2(n-1, s^2)}$$

$$\text{OBSV: } \Pr(A|B) = \frac{\Pr(A \cap B)}{\Pr(B)}$$

$$\Pr(A \cap B) = \Pr(A|B)\Pr(B)$$

$$\Pr(A \cap B | C) = \Pr(A|B \cap C)\Pr(B|C)$$

### 11. Modelo normal: Caso 1, distribución a priori no informativa y distribución posterior marginal para mu

![foto 11](../fotos/11-261203-WA0195.jpg)

Modelo normal:
Caso 1: Dist. a priori no informativa

Dist. post. marginal para $\mu$:

$$f(\mu \mid \underline{y}) \propto \int_{\phi = 0}^{\infty} \phi^{-\frac{(n+2)}{2}} \exp\left\{ -\frac{1}{2\phi} \underbrace{[(n-1)s^2 + n(\mu - \bar{y})^2]}_{A} \right\} d\phi$$

$$f(\mu \mid \underline{y}) \propto \sqrt{\frac{A}{n}}^{-n} \underbrace{ \int_{\phi = 0}^{\infty} \frac{(n/2)^{n/2}}{\Gamma(n/2)} \sqrt{\frac{A}{n}}^n \phi^{-\left(\frac{n}{2} + 1\right)} \cdot \exp\left\{ - \frac{n \left(\frac{A}{n}\right)}{2\phi} \right\} d\phi }_{1}$$

$$f(\mu \mid \underline{y}) \propto \left[ \frac{(n-1)s^2 + n(\mu - \bar{y})^2}{n} \right]^{-\frac{n}{2}}$$

$$f(\mu \mid \underline{y}) \propto \left[ (n-1)s^2 + n(\mu - \bar{y})^2 \right]^{-\frac{n}{2}}$$

$$f(\mu \mid \underline{y}) \propto \left[ 1 + \frac{n(\mu - \bar{y})^2}{(n-1)s^2} \right]^{-\frac{((n-1)+1)}{2}}$$

### 12. Modelo normal: Distribución predictiva posterior con priori no informativa (media y varianza desconocidas)

![foto 12](../fotos/12-261203-WA0196.jpg)

Modelo normal:

Caso 1: Dist. a priori no informativa

Dist. predictiva posterior: $\tilde{y} = \tilde{y}_1$, ent. $f(\tilde{y}|\mu, \sigma^2) \sim N(\mu, \sigma^2)$, $\phi = \sigma^2$

$$f(\tilde{y}|\underline{y}) \propto \int_{\phi=0}^{\infty} \int_{\mu=-\infty}^{\infty} \phi^{-\frac{1}{2}} \exp\left\{-\frac{1}{2\phi}(\tilde{y}-\mu)^2\right\} \cdot \phi^{-\frac{n}{2}-1} \exp\left\{-\frac{1}{2\phi}[(n-1)S^2 + n(\mu-\bar{y})^2]\right\} d\mu \, d\phi$$

$$\propto \int_{\mu=-\infty}^{\infty} \frac{1}{\sqrt{A+B}} \left[ \int_{\phi=0}^{\infty} \frac{\left(\frac{n+1}{2}\right) \sqrt{A+B} \, \phi^{-\frac{n+1}{2}-1}}{\Gamma((n+1)/2)} \exp\left\{-\frac{(n+1)(A+B)}{2\phi}\right\} d\phi \right] d\mu$$

$$f(\tilde{y}|\underline{y}) \propto \int_{\mu=-\infty}^{\infty} \left[(\tilde{y}-\mu)^2 + (n-1)S^2 + n(\mu-\bar{y})^2\right]^{-\frac{n+1}{2}} d\mu$$

$$(\tilde{y}-\mu)^2 + n(\mu-\bar{y})^2 = \tilde{y}^2 - 2\tilde{y}\mu + \mu^2 + n\mu^2 - 2n\mu\bar{y} + n\bar{y}^2 = \mu^2(n+1) - 2\mu(\tilde{y} + n\bar{y}) + \tilde{y}^2 + n\bar{y}^2 = (n+1)\left[\mu^2 - 2\mu\left(\frac{\tilde{y}+n\bar{y}}{n+1}\right) + \frac{\tilde{y}^2+n\bar{y}^2}{n+1}\right]$$

### 13. Modelo normal con media y varianza desconocidas: distribución predictiva posterior

![foto 13](../fotos/13-261203-WA0202.jpg)

Modelo normal

Caso 1: Dist. a priori no informativa

Dist. predictiva posterior:

$$f(\tilde{y}|\underline{y}) \propto d^{-\frac{n+1}{2}} \int_{-\infty}^{\infty} \left[ \frac{\left(\mu - \frac{\tilde{y}+n\bar{y}}{n+1}\right)^2}{d} + 1 \right]^{-\frac{n+1}{2}} d\mu$$

$$= d^{-\frac{n+1}{2}} \cdot c^{\frac{1}{2}} \cdot \int_{-\infty}^{\infty} \frac{\Gamma\left(\frac{n+1}{2}\right)}{\Gamma(n/2) \sqrt{n\pi} \sqrt{c/n}} \left[ 1 + \frac{1}{n} \left( \frac{\mu - \frac{\tilde{y}+n\bar{y}}{n+1}}{\sqrt{c/n}} \right)^2 \right]^{-\frac{n+1}{2}} d\mu$$

$$f(\tilde{y}|\underline{y}) \propto d^{-\frac{n+2}{2}} \propto \left[ \frac{n(\tilde{y}-\bar{y})^2}{(n+1)^2} + \frac{(n-1)S^2}{n+1} \right]^{-\frac{(n+1)+1}{2}}$$

$$\text{ant. } f(\tilde{y}|\underline{y}) \propto \left[ (n-1)S^2 + \frac{n(\tilde{y}-\bar{y})^2}{n+1} \right]^{-\frac{(n+1)+1}{2}}$$

### 14. Derivación de la distribución predictiva normal con media y varianza desconocidas (completando cuadrados)

![foto 14](../fotos/14-261203-WA0199.jpg)

$$= (n+1) \left[ \mu^2 - 2\mu \left(\frac{\tilde{y} + n\bar{y}}{n+1}\right) + \left(\frac{\tilde{y} + n\bar{y}}{n+1}\right)^2 - \left(\frac{\tilde{y} + n\bar{y}}{n+1}\right)^2 + \frac{\tilde{y}^2 + n\bar{y}^2}{n+1} \right]$$

$$= (n+1) \left[ \left(\mu - \frac{\tilde{y} + n\bar{y}}{n+1}\right)^2 + \frac{n(\tilde{y} - \bar{y})^2}{(n+1)^2} \right]$$

$$\frac{\tilde{y}^2 + n\bar{y}^2}{n+1} - \frac{(\tilde{y} + n\bar{y})^2}{(n+1)^2}$$

$$\frac{n\tilde{y}^2 + n^2\tilde{y}^2 + \dots - (\tilde{y}^2 + 2n\tilde{y}\bar{y} + n^2\bar{y}^2)}{(n+1)^2}$$

$$\frac{n(\tilde{y}^2 + \bar{y}^2 - 2\tilde{y}\bar{y})}{(n+1)^2} = \frac{n(\tilde{y} - \bar{y})^2}{(n+1)^2}$$

$$f(\tilde{y} | \underline{y}) \propto \int_{\mu=-\infty}^{\infty} \left\{ (n+1) \left[ \left(\mu - \frac{\tilde{y} + n\bar{y}}{n+1}\right)^2 + \frac{n(\tilde{y} - \bar{y})^2}{(n+1)^2} \right] + (n-1)S^2 \right\} ^{-\frac{n+1}{2}} d\mu$$

$$\int_{\mu=-\infty}^{\infty} \left\{ (n+1) \left[ \left(\mu - \frac{\tilde{y} + n\bar{y}}{n+1}\right)^2 + \frac{n(\tilde{y} - \bar{y})^2}{(n+1)^2} + \frac{(n-1)S^2}{n+1} \right] \right\} ^{-\frac{n+1}{2}} d\mu$$

### 15. Modelo normal - Distribución predictiva posterior (Caso 1: Priori no informativa)

![foto 15](../fotos/15-261203-WA0201.jpg)

Modelo normal:

Caso 1: Dist. a priori no informativa

Dist. predictiva posterior:

$f(\tilde{y} | \underline{y}) \propto c^{-\frac{n+1}{2}} \int_{-\infty}^{\infty} \left[ \frac{\left( \mu - \frac{\tilde{y} + n\bar{y}}{n+1} \right)^2}{c_1} + 1 \right]^{-\frac{n+1}{2}} d\mu$

$\propto d^{-\frac{n+1}{2}} c^{-\frac{1}{2}} \int_{-\infty}^{\infty} \frac{\Gamma\left(\frac{n+1}{2}\right)}{\Gamma(n/2)\sqrt{n\pi}\sqrt{c/n}} \left[ 1 + \frac{1}{n} \left( \frac{\mu - \frac{\tilde{y} + n\bar{y}}{n+1}}{\sqrt{c/n}} \right)^2 \right]^{-\frac{n+1}{2}} d\mu$

$f(\tilde{y} | \underline{y}) \propto c^{-\frac{n+2}{2}} \propto \left[ \frac{n(\tilde{y} - \bar{y})^2}{(n+1)^2} + \frac{(n-1)S^2}{n+1} \right]^{-\frac{(n+1)+1}{2}}$

ant. $f(\tilde{y} | \underline{y}) \propto \left[ \frac{(n-1)S^2 + \frac{n(\tilde{y}-\bar{y})^2}{n+1}}{n+1} \right]^{-\frac{(n+1)+1}{2}}$

## Normal: priori conjugada

### 16. Modelo normal con media y varianza desconocidas: distribución a priori conjugada

![foto 16](../fotos/16-261203-WA0203.jpg)

Modelo normal

Caso ? : Dist. a priori conjugada

Dist. fwd: $y | \mu, \sigma^2 \sim N(\mu, \sigma^2)$

$\underline{y} = (y_1, y_2, \dots, y_n)$

F.V.: $L(\mu, \sigma^2 | \underline{y}) \propto \sigma^{-n} \exp\left\{ -\frac{1}{2\sigma^2} \left[ (n-1)s^2 + n(\mu - \bar{y})^2 \right] \right\}$

Dist. a priori: $f(\mu, \sigma^2) = f(\mu | \sigma^2) f(\sigma^2)$

$f(\mu | \sigma^2) = N\left(\mu_0, \frac{\sigma^2}{k_0}\right)$

$\mu, \sigma^2 \sim N\chi^2_{ie}\left(\mu_0, \frac{\sigma_0^2}{k_0}, \nu_0, \sigma_0^2\right)$

$f(\mu, \sigma^2) \propto \sigma^{-1} \exp\left\{ -\frac{k_0}{2\sigma^2} (\mu - \mu_0)^2 \right\} \cdot (\sigma^2)^{-(\nu_0/2 + 1)} \exp\left\{ -\frac{\nu_0 \sigma_0^2}{2\sigma^2} \right\}$

### 17. Distribución posterior conjunta y factorización para el modelo normal con media y varianza desconocidas

![foto 17](../fotos/17-261203-WA0205.jpg)

Dist. posterior:

$f(\mu, \sigma^2 | \underline{y}) \propto L(\mu, \sigma^2 | \underline{y}) f(\mu, \sigma^2)$

$\propto (\sigma^2)^{-\left(\frac{n}{2} + \frac{1}{2} + \frac{\nu_0}{2} + 1\right)} \exp\left\{ -\frac{1}{2\sigma^2} \left[(n-1)s^2 + n(\mu - \bar{y})^2\right] - \frac{k_0}{2\sigma^2}(\mu - \mu_0)^2 - \frac{\nu_0 \sigma_0^2}{2\sigma^2} \right\}$

$f(\mu, \sigma^2 | \underline{y}) = \underbrace{f(\mu | \sigma^2, \underline{y})}_{\text{Normal}} \cdot \underbrace{f(\sigma^2 | \underline{y})}_{\chi^2_{inv}}$

$f(\mu, \sigma^2 | \underline{y}) \propto \exp\left\{ -\frac{n(\mu-\bar{y})^2}{2\sigma^2} - \frac{k_0(\mu-\mu_0)^2}{2\sigma^2} \right\} \cdot (\sigma^2)^{-\left(\frac{n}{2} + \frac{1}{2} + \frac{\nu_0}{2} + 1\right)} \exp\left\{ -\frac{(n-1)s^2 + \nu_0\sigma_0^2}{2\sigma^2} \right\}$

$\propto \exp\left\{ -\frac{1}{2\sigma^2} \left[ n(\mu - \bar{y})^2 + k_0(\mu - \mu_0)^2 \right] \right\} \cdot (\sigma^2)^{-\left(\frac{n}{2} + \frac{1}{2} + \frac{\nu_0}{2} + 1\right)} \exp\left\{ -\frac{(n-1)s^2 + \nu_0\sigma_0^2}{2\sigma^2} \right\}$

$n(\mu - \bar{y})^2 + k_0(\mu - \mu_0)^2 = n(\mu^2 - 2\mu\bar{y} + \bar{y}^2) + k_0(\mu^2 - 2\mu\mu_0 + \mu_0^2) = n\mu^2 - 2n\mu\bar{y} + n\bar{y}^2 + k_0\mu^2 - 2k_0\mu\mu_0 + k_0\mu_0^2$

$= (n+k_0)\mu^2 - 2\mu(n\bar{y} + k_0\mu_0) + n\bar{y}^2 + k_0\mu_0^2 = (n+k_0) \left( \mu^2 - 2\mu \left( \frac{n\bar{y} + k_0\mu_0}{n+k_0} \right) + \frac{n\bar{y}^2 + k_0\mu_0^2}{n+k_0} \right)$

### 18. Modelo normal - Caso 2: Distribución a priori conjugada

![foto 18](../fotos/18-261203-WA0206.jpg)

Modelo normal

Caso 2. Dist. a priori conjugada

$$= (n + k_0) \left( \mu^2 - 2\mu\mu_n + \mu_n^2 - \mu_n^2 + \frac{n\bar{y}^2 + k_0\mu_0^2}{n + k_0} \right)$$

$$= (n + k_0) \left( (\mu - \mu_n)^2 - \mu_n^2 + \frac{n\bar{y}^2 + k_0\mu_0^2}{n + k_0} \right)$$

$$f(\mu, \sigma^2 | \underline{y}) \propto (\sigma^2)^{-\frac{1}{2}} \exp\left\{ -\frac{n + k_0}{2\sigma^2} (\mu - \mu_n)^2 \right\} \cdot (\sigma^2)^{-\left(\frac{n + \nu_0}{2} + 1\right)} \cdot \exp\left\{ -\frac{(n - 1)s^2 + \nu_0\sigma_0^2 - (n + k_0)\mu_n^2 + n\bar{y}^2 + k_0\mu_0^2}{2\sigma^2} \right\}$$

$$\mu | \sigma^2, \underline{y} \sim \text{N}\left(\mu_n, \frac{\sigma^2}{k_n}\right)$$

$-(n + k_0)\mu_n^2 + n\bar{y}^2 + k_0\mu_0^2 = -(n + k_0)\frac{(n\bar{y} + k_0\mu_0)^2}{(n + k_0)^2} + n\bar{y}^2 + k_0\mu_0^2 = -\frac{(n^2\bar{y}^2 + 2n\bar{y}k_0\mu_0 + k_0^2\mu_0^2)}{n + k_0} + n\bar{y}^2 + k_0\mu_0^2$

$$= \frac{-n^2\bar{y}^2 - 2n\bar{y}k_0\mu_0 - k_0^2\mu_0^2 + n\bar{y}^2(n + k_0) + k_0\mu_0^2(n + k_0)}{n + k_0}$$

$$= \frac{-n^2\bar{y}^2 - 2n\bar{y}k_0\mu_0 - k_0^2\mu_0^2 + n^2\bar{y}^2 + n k_0 \bar{y}^2 + k_0 n \mu_0^2 + k_0^2 \mu_0^2}{n + k_0}$$

$$= \frac{n k_0 (\bar{y}^2 - 2\bar{y}\mu_0 + \mu_0^2)}{n + k_0} = \frac{n k_0 (\bar{y} - \mu_0)^2}{n + k_0}$$

### 19. Modelo normal y distribución predictiva a posteriori

![foto 19](../fotos/19-261210-WA0087.jpg)

Modelo normal

$$f(\tilde{y} | \underline{y}) \propto \left[ \frac{(\tilde{y} - \hat{\theta})^2 + v_n \sigma_n^2}{v_n + 1} \right]^{-\frac{v_n+1}{2}}$$

$$\propto \left[ (\tilde{y} - \hat{\theta})^2 + v_n \sigma_n^2 \right]^{-\frac{v_n+1}{2}}$$

$$\propto \left[ \frac{(\tilde{y} - \hat{\theta})^2 + v_n \sigma_n^2}{v_n \sigma_n^2} \right]^{-\frac{v_n+1}{2}}$$

$$f(\tilde{y} | \underline{y}) \propto \left[ 1 + \frac{1}{v_n} \left( \frac{\tilde{y} - \hat{\theta}}{\sigma_n} \right)^2 \right]^{-\frac{v_n+1}{2}}$$

$$\tilde{y} | \underline{y} \sim \mathcal{T}_{v_n} (\theta, \sigma_n^2)$$

$$\tilde{y} = \sum_{i=1}^m \tilde{y}_i \qquad \tilde{y} | \sigma^2 \sim \mathcal{N}(m\theta, m\sigma^2)$$

## Multinomial (Ejemplo 17)

### 20. Ejemplo 14: Modelo multinomial

![foto 20](../fotos/20-261203-WA0187.jpg)

Ejemplo 14. Modelo multinomial

$$\underline{y} \mid \underline{\pi} \sim \mathcal{M}(n, \underline{\pi}), \quad \underline{\pi} = (\pi_1, \pi_2, \pi_3), \quad \underline{y} = (y_1, y_2, y_3)$$

$$f(y_1, y_2, y_3 \mid \underline{\pi}) = \frac{n!}{y_1! y_2! y_3!} \pi_1^{y_1} \pi_2^{y_2} \pi_3^{y_3}$$

$$0 \le \pi_i \le 1, \quad i=1, 2, 3$$
$$\pi_1 + \pi_2 + \pi_3 = 1$$
$$0 \le y_i \le n, \quad i=1, 2, 3$$
$$y_1 + y_2 + y_3 = n$$

$$\log f \propto y_1 \log \pi_1 + y_2 \log \pi_2 + y_3 \log \pi_3$$

$$y_i \mid \underline{\pi} \sim \mathcal{BI}(n, \pi_i), \quad i=1, 2, 3$$

---

$$J_{11}: \quad \frac{\partial \log f}{\partial \pi_1} = \frac{y_1}{\pi_1}$$

$$\frac{\partial^2 \log f}{\partial \pi_1^2} = -\frac{y_1}{\pi_1^2}$$

$$J_{11} = -E\left[-\frac{y_1}{\pi_1^2} \mid \underline{\pi}\right] = \frac{1}{\pi_1^2} E[y_1 \mid \underline{\pi}] = \frac{1}{\pi_1^2} \cdot n \pi_1 = \frac{n}{\pi_1}$$

---

$$J_{12}: \quad \frac{\partial \log f}{\partial \pi_1} = \frac{y_1}{\pi_1}$$

$$\frac{\partial^2 \log f}{\partial \pi_1 \partial \pi_2} = 0$$

$$J_{12} = -E[0 \mid \underline{\pi}] = 0$$

---

$$J_{22} = \frac{n}{\pi_2}$$

$$J_{33} = \frac{n}{\pi_3}$$

$$J_{13} = J_{23} = J_{21} = J_{31} = J_{32} = 0$$

---

### Pantalla (PDF: Distribuciones Gelman.pdf)

**Density function**

$$p(\theta) = \frac{1}{\theta!} \lambda^\theta \exp(-\lambda), \quad \theta = 0, 1, 2, \dots$$

$$p(\theta) = \binom{n}{\theta} p^\theta (1-p)^{n-\theta}, \quad \theta = 0, 1, 2, \dots, n$$

$$p(\theta) = \binom{n}{\theta_1 \theta_2 \dots \theta_k} p_1^{\theta_1} \dots p_k^{\theta_k}, \quad \theta_j = 0, 1, 2, \dots, n; \; \sum_{j=1}^k \theta_j = n$$

$$p(\theta) = \binom{\theta + a - 1}{a - 1} \left(\frac{\beta}{\beta + 1}\right)^\alpha \left(\frac{1}{\beta + 1}\right)^\theta, \quad \theta = 0, 1, 2, \dots$$

### 21. Modelos multiparamétricos: Priori de Jeffreys para la distribución multinomial

![foto 21](../fotos/21-261203-WA0190.jpg)

eys para el vector de parámetros de las

$\beta^{-1}$

I

ys para el vector de parámetros de las

$- 1)^{\frac{1}{2}} \beta^{-1}$

siendo $y|\mu, \sigma^2 \sim \text{lognormal}(\mu, \sigma^2)$, $\sigma^{-3}$

s sedimentos glaciales. Uno de los
os involucra la medición del cloro
taron la cantidad de cloro en varios

---

Modelos multiparamétricos

$$J(\pi) = \begin{pmatrix} \frac{n}{\pi_1} & 0 & 0 \\ 0 & \frac{n}{\pi_2} & 0 \\ 0 & 0 & \frac{n}{\pi_3} \end{pmatrix}$$

$$\det(J(\pi)) = \frac{n^3}{\pi_1 \pi_2 \pi_3}$$

da dist. a priori no inf. de Jeffreys

$$f(\pi) \propto \left| \frac{n^3}{\pi_1 \pi_2 \pi_3} \right|^{\frac{1}{2}}$$

$$f(\pi) \propto \pi_1^{-\frac{1}{2}} \pi_2^{-\frac{1}{2}} \pi_3^{-\frac{1}{2}}, \quad 0 \le \pi_i \le 1, \quad i=1,2,3, \quad \pi_1 + \pi_2 + \pi_3 = 1$$

$$f(\pi) \propto \pi_1^{-\frac{1}{2}} \pi_2^{-\frac{1}{2}} (1 - \pi_1 - \pi_2)^{-\frac{1}{2}}$$

### 22. Problema 2: Modelo multinomial-Dirichlet y distribución posterior marginal

![foto 22](../fotos/22-261203-WA0263.jpg)

P.2: $y_1 = \text{Número de fallas críticas en Disco.}$
$\vdots$
a. $y_5 = \text{Número de fallas críticas en Software.}$

$\underline{y} = (y_1, y_2, \dots, y_5)$

$\underline{\theta} = (\theta_1, \theta_2, \dots, \theta_5)$

Dist. fund: $\underline{y} \mid \underline{\theta} \sim M(n=3000, \underline{\theta})$

Dist. a priori: $\underline{\theta} \sim D(\alpha_1=5, \alpha_2=3, \alpha_3=8, \alpha_4=6, \alpha_5=7)$

Dist. post: $\underline{\theta} \mid \underline{y} \sim D(\alpha_1^*=525, \alpha_2^*=313, \alpha_3^*=878, \alpha_4^*=646, \alpha_5^*=667)$

b. Dist. post. marginal: $\theta_3 \mid \underline{y} \sim \text{Be}(878, 2151)$

$\Pr(\theta_3 > 0.30 \mid \underline{y}) = 0.1099588$

c. $\Pr(\text{logit}(\theta_5) > -1.25 \mid \underline{y}) \cong 0.3604$

### 23. Ejercicio 8: Modelo multinomial con priori Dirichlet y simulación Monte Carlo

![foto 23](../fotos/23-261203-WA0239.jpg)

8. Según una teoría genética, un cruce de una especie de conejos resultará en una descendencia blanca (1), negra (2) y gris (3). En una muestra de 8 conejos descendientes se obtuvieron 5 blancos, 2 negros y uno gris. Se desea calcular $\Pr(\theta_1 > \theta_2 + \theta_3|\mathbf{y})$ usando un proceso de simulación con 5000 números pseudoaleatorios.

a. Calcular aproximadamente la probabilidad mencionada considerando una distribución a priori no informativa Dirichlet con parámetros $(\alpha_1 = 1, \alpha_2 = 1, \alpha_3 = 1)$ y $\texttt{set.seed}(4813)$. Respuesta: $0.6326$

b. Calcular aproximadamente la probabilidad mencionada considerando una distribución a priori Dirichlet con parámetros $(\alpha_1 = 8, \alpha_2 = 4, \alpha_3 = 4)$ y $\texttt{set.seed}(7902)$. Respuesta: $0.6464$

### 24. Modelo multinomial

![foto 24](../fotos/24-261210-WA0032.jpg)

## Modelo multinomial

Dist. fnd: $\underline{y} = (y_1, y_2, \ldots, y_k)$, $\underline{\theta} = (\theta_1, \theta_2, \ldots, \theta_k)$

$$f(\underline{y}, \underline{\theta}) \sim M(n, \underline{\theta})$$

$$f(\underline{y}, \underline{\theta}) \propto \theta_1^{y_1} \cdot \theta_2^{y_2} \cdot \ldots \cdot \theta_k^{y_k}$$

| Categorías | 1 | 2 | 3 | $\ldots$ | $k$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0 | 1 | 0 | $\ldots$ | 0 |
| 2 | 0 | 0 | 1 | $\ldots$ | 0 |
| 3 | 0 | 0 | 0 | $\ldots$ | 1 |
| $\vdots$ | | | | | |
| $n$ | 1 | 0 | 0 | $\ldots$ | 0 |
| | $y_1$ | $y_2$ | $y_3$ | $\ldots$ | $y_k$ |

Dist. a priori: $\underline{\theta} \sim D(\alpha_1, \alpha_2, \ldots, \alpha_k)$

$$f(\underline{\theta}) \propto \theta_1^{\alpha_1-1} \cdot \theta_2^{\alpha_2-1} \cdot \ldots \cdot \theta_k^{\alpha_k-1}$$

Dist. posterior:

$$f(\underline{\theta} \mid \underline{y}) \propto f(\underline{y} \mid \underline{\theta}) f(\underline{\theta})$$

$$\propto \theta_1^{\alpha_1+y_1-1} \cdot \theta_2^{\alpha_2+y_2-1} \cdot \ldots \cdot \theta_k^{\alpha_k+y_k-1}$$

$$\underline{\theta} \mid \underline{y} \sim D(\alpha_1'' = \alpha_1+y_1, \alpha_2'' = \alpha_2+y_2, \ldots, \alpha_k'' = \alpha_k+y_k)$$

### 25. Ejemplo 17: Modelo multinomial y distribución Dirichlet en encuesta electoral

![foto 25](../fotos/25-261210-WA0035.jpg)

Ejemplo 17: $\underline{y} = (y_1, y_2, y_3) \quad \underline{\theta} = (\theta_1, \theta_2, \theta_3)$

$y_1 = \text{número de personas encuestadas que apoyan al candidato } A.$
$y_2 = \text{número de personas encuestadas que apoyan al candidato } B.$
$y_3 = \text{número de personas encuestadas que votarían en blanco o anularían su voto.}$

1. $\text{Dist. fund:} \quad \underline{y} \mid \underline{\theta} \sim \mathcal{M}(n = 1570, \underline{\theta})$

$\text{Dist. a priori:} \quad \underline{\theta} \sim \mathcal{D}(\alpha_1 = 2, \alpha_2 = 2, \alpha_3 = 2)$

$\text{Dist. posterior:} \quad \underline{\theta} \mid \underline{y} \sim \mathcal{D}(\alpha_1^{1570} = 662, \alpha_2^{1570} = 583, \alpha_3^{1570} = 331)$

2. $\text{La diferencia estimada:} \quad \hat{\theta}_1 - \hat{\theta}_2 = 0.05011503$

### 26. Modelo Multinomial-Dirichlet aplicado a haplotipos de vacas

![foto 26](../fotos/26-261210-WA0042.jpg)

$$\underline{y} = (y_1, y_2, \dots, y_5)$$
$$\underline{\theta} = (\theta_1, \theta_2, \dots, \theta_5)$$

- $y_1$: # de vacas portadoras del haplotipo HH1
- $y_2$: # de vacas portadoras del haplotipo HH2
- $y_5$: # de vacas portadoras del haplotipo HH5

$$\underline{y} \mid \underline{\theta} \sim \mathcal{M}(n = 28174, \underline{\theta})$$

$$\underline{\theta} \sim \mathcal{D}(\alpha_1 = 1, \alpha_2 = 4, \alpha_3 = 4, \alpha_4 = 1, \alpha_5 = 1)$$

$$\underline{\theta} \mid \underline{y} \sim \mathcal{D}(\alpha_1^n = 1139, \alpha_2^n = 259, \alpha_3^n = 845, \alpha_4^n = 831, \alpha_5^n = 537)$$

$$\theta_3 \mid \underline{y} \sim \mathcal{B}e(845, \alpha_0^n - 845) \quad \text{o bien} \quad \theta_3 \mid \underline{y} \sim \mathcal{B}e(845, 2766)$$

$$P(\theta_3 > 0.23 \mid \underline{y}) = 1 - P(\theta_3 \le 0.23 \mid \underline{y}) = 0.7136314$$

$$P\left(\frac{\theta_1}{\theta_2} - \frac{\theta_3}{\theta_4} \le 3.5 \mid \underline{y}\right) \cong 0.6333333$$

## Intervalos y ejercicios con la normal

### 27. Problema 1: diámetro de eje metálico, modelo normal con media y varianza desconocidas

![foto 27](../fotos/27-261203-WA0269.jpg)

P.1: $y = \text{diámetro (mm) de un tipo de eje metálico.}$

a.
- $\text{Dist. fund.: } y \mid \mu, \sigma^2 \sim N(\mu, \sigma^2)$
- $\text{Dist. a priori: } \mu, \sigma^2 \sim N\chi^2_{ie}(\mu_0 = 12.6, \frac{\sigma_0^2}{\kappa_0} = \frac{\sigma^2}{8}, \nu_0 = 6, \sigma_0^2 = 0.04)$
- $\text{Dist. post: } \mu, \sigma^2 \mid \underline{y} \sim N\chi^2_{ie}(\mu_{14} = 12.61818, \frac{\sigma_{14}^2}{\kappa_{14}} = \frac{\sigma^2}{22}, \nu_{14} = 20, \sigma_{14}^2 = 0.02693636)$
- $\text{Dist. marg. para } \mu\text{: } \mu \mid \underline{y} \sim t_{\nu_{14}}\left(\mu_{14}, \frac{\sigma_{14}^2}{\kappa_{14}}\right)$
- $\text{Dist. marg. para } \sigma^2\text{: } \sigma^2 \mid \underline{y} \sim \chi^2_{ie}(\nu_{14}, \sigma_{14}^2)$

b.
$\Pr(12.53643 \le \mu \le 12.69993 \mid \underline{y}) = 0.97$

c.
$\Pr(0.01639726 \le \sigma^2 \le 0.05297662 \mid \underline{y}) = 0.93$

### 28. Intervalos de credibilidad para media y varianza (normal con media y varianza desconocidas) - Ej. 4.1

![foto 28](../fotos/28-261203-WA0234.jpg)

# 4.1) $y = \text{Cantidad de cloro en el sedimento}$

**Distribución fundante (verosimilitud):**
$$y \mid \mu, \sigma^2 \sim \text{Normal}(\mu, \sigma^2)$$
con $n = 9$, $\bar{y} = 77.6$, $s^2 = 13.7^2$.

**Priori:**
$$f(\theta) \propto \sigma^{-2}$$

**Distribución posterior:**
- Distribución posterior para $\mu$:
  $$\mu \mid y \sim t_{n-1}\left(\bar{y} = 77.6, \frac{13.7^2}{9}\right)$$

- Distribución posterior para $\sigma$:
  $$\sigma \mid y \sim \chi^2_{ie}(8, 13.7^2)$$

## 4a. Intervalo de credibilidad para $\mu$
$$P(64.3728 < \mu < 90.82716 \mid y) = 0.98$$

## Intervalo de credibilidad para $\sigma^2$
$$P(74.7388 < \sigma^2 < 911.748 \mid y) = 0.98$$

---

*(Notas laterales / Modelo con priori conjugada)*

- Parámetros a priori: $\mu_0 = 75$, $\frac{\sigma^2}{k_0} = \frac{\sigma^2}{4}$, $\nu_0 = 2$, $\sigma_0^2 = 8$
- Distribución posterior:
  $$\chi^2_{ie}\left(\mu_n = 76.8, \frac{\sigma^2}{k_n} = \frac{\sigma^2}{13}, \nu_n = 11, \sigma_n^2 = 139.6582\right)$$

- Intervalos posteriores:
  $$P_r(69.92961 < \mu < 83.6703 \mid y) = 0.98$$
  $$P_r(71.9834 < \sigma^2 < 384.3328 \mid y) = 0.98$$

### 29. Intervalos de credibilidad posterior para la media y varianza en modelo normal bivariado (desconocidas $\mu$ y $\sigma^2$)

![foto 29](../fotos/29-261203-WA0238.jpg)

$y = \text{mediciones realizadas sobre las esporas (micras)}$

$\underline{\theta} = (\mu, \sigma^2)$

$\text{Dist. fund: } y | \underline{\theta} \sim N(\mu, \sigma^2)$

$\llcorner n = 9, \, \bar{y} = 8.5485, \, s^2 = 0.975782$

$\text{Priori: } \underline{\theta} \sim \text{IN}\chi^2_{ie} \left(\mu_0 = 8.2, \, \frac{\sigma^2}{\kappa_0} = \frac{\sigma^2}{10}, \, \nu_0 = 5, \, \sigma_0^2 = 1.6\right)$

$\text{Posterior: } \underline{\theta} | y \sim \text{IN}\chi^2_{ie} \left(\mu_9 = 8.4033, \, \frac{\sigma^2}{\kappa_9} = \frac{\sigma^2}{24}, \, \nu_9 = 19, \, \sigma_9^2 = 1.125996\right)$

$6.9:$

$\text{Intervalo de credibilidad posterior para } \mu:$

$$P_t(7.925790 \le \mu \le 8.880877 | y) = 0.96$$

$\text{Intervalo de credibilidad posterior para } \sigma^2:$

$$P_i(0.6652814 \le \sigma^2 \le 2.325316 | y) = 0.94$$

### 30. Intervalos de credibilidad para ventas de impresoras A y B (modelo normal con media y varianza desconocidas)

![foto 30](../fotos/30-261203-WA0233.jpg)

> [!warning] Hay partes ilegibles: revisar con la foto.

$y_A$: monto semanal de las ventas (soles) para la marca A  
$y_B$: monto semanal de las ventas (soles) para la marca B  

$\underline{\theta} = (M, \sigma^2)$

* Para la impresora A:
- Dist. Fund.: $f(y_A | \underline{\theta}) \sim N(M, \sigma^2)$
- Dist. Priori: $f(\underline{\theta}) \propto \sigma^{-2}$
- Dist. Post. para $M$: $M | \underline{y} \sim T_{n-1} \left(\bar{y} = 468.111, \frac{8593.361}{9}\right)$

- Intervalo para la media:
$$P(406.1826 < M < 530.0396 | \underline{y}) = 0.92$$

- Intervalo para $\sigma^2$:
$$P(3783.907 \le \sigma^2 < 3384.19 | \underline{y})$$ [ilegible]

* Para la impresora B:
- Dist. Fund.: $f(y_B | \underline{\theta}) \sim N(M, \sigma^2)$
- Dist. Priori: $\underline{\theta} \sim N\chi_c^2 \left(M_0 = 390, \frac{\sigma^2}{k_0}, \nu_0 = 3, \sigma_0^2 = 7\right)$
- Dist. posterior: $\underline{\theta} | \underline{y} \sim N\chi_c^2 \left(M_9 = 391.533, \frac{\sigma^2}{k_9}, \nu_9 = 12, \sigma_9^2 = 304.3944\right)$

- Intervalo de credibilidad para $M$:
$$P(382.988 \le M \le 400.1479 | \underline{y}) = 0.92$$

- Intervalo de credibilidad para $\sigma^2$:
$$P(151.8553 \le \sigma^2 \le 874.2179 | \underline{y}) = 0.96$$

## Exámenes

### 31. Tercera Práctica Calificada - Problema 1: Modelo Normal con media y varianza desconocidas

![foto 31](../fotos/31-260615-WA0109.jpg)

Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026-0
Grupo A

**Tercera Práctica Calificada de Estadística Bayesiana**

1. En un proceso de control de calidad industrial, se evalúa el diámetro (en milímetros) de un tipo de eje metálico producido por una máquina CNC (Computer Numerical Control), ya que desviaciones pequeñas en el diámetro pueden afectar el ensamblaje final del producto. Se seleccionan 14 ejes al azar y se obtienen las siguientes mediciones (en mm):

| | | | | | | |
|---|---|---|---|---|---|---|
| $12.45$ | $12.62$ | $12.38$ | $12.71$ | $12.56$ | $12.80$ | $12.67$ |
| $12.59$ | $12.74$ | $12.41$ | $12.69$ | $12.53$ | $12.77$ | $12.88$ |

Asumir que las mediciones tienen una distribución aproximadamente normal, con media y varianza desconocidas, y que la distribución a priori conjunta es normal chi-cuadrado inversa de escala con parámetros: $\mu_0 = 12.6, k_0 = 8, \nu_0 = 6 \text{ y } \sigma_0^2 = 0.04$.

a. Presentar las distribuciones marginales posteriores indicando los valores correspondientes para sus parámetros. (2.0 ptos.)

**Resolución manuscrita:**
- $Y$: Diámetro de un tipo de eje metálico (en milímetros)
- Dist. fund.: $Y \mid \mu, \sigma^2 \sim \mathcal{N}(\mu, \sigma^2), \, y \in \mathbb{R}$
  - Muestra: $\mathbf{y} = (y_1, y_2, \dots, y_{14})$
- Dist. a priori: $\mu, \sigma^2 \sim \chi_{ic}^2 \left( \mu_0 = 12.6, k_0 = 8, \nu_0 = 6, \sigma_0^2 = 0.04 \right); \, \mu, \sigma^2 > 0$
- Dist. marginales post.:
  - $\mu \mid \mathbf{y} \sim \mathcal{T}_{20} \left( \mu_{14} = 12.61818, \, \tilde{\sigma}_{14}^2 = \frac{\sigma_{14}^2}{k_{14}} = 0.00122438 \right)$
  - $\sigma^2 \mid \mathbf{y} \sim \chi_{ic}^2 \left( \nu_{14} = 20, \, \sigma_{14}^2 = 0.02693636 \right)$

b. Hallar el intervalo de credibilidad posterior del $97\%$ para la media. (1.0 pto.)

**Resolución manuscrita:**
$$\Pr(12.53643 \le \mu \le 12.69993 \mid \mathbf{y}) = 0.97$$

c. Hallar el intervalo de credibilidad posterior del $93\%$ para la varianza. (1.0 pto.)

**Resolución manuscrita:**
$$\Pr(0.01639726 \le \sigma^2 \le 0.05297662 \mid \mathbf{y}) = 0.93$$

### 32. Examen - Modelo normal multiparamétrico y distribución multinomial

![foto 32](../fotos/32-260615-WA0108.jpg)

d. Calcular la probabilidad posterior que la desviación estándar del diámetro de uno de los ejes metálicos sea mayor de 0.15 mm. Presentار los códigos en R. 1.0 pto.
$$\Pr(\sigma > 0.15 \mid Y) = 1 - \Pr(\sigma^2 \le 0.0225 \mid Y)$$
$$= 0.7551282$$
`1 - pinvchisq(0.0225, nu = 20, tau = 0.02693636)`

e. ¿Cuál es la probabilidad posterior que el diámetro promedio de los ejes metálicos sea mayor de 12.6 mm? Presentar los códigos en R. 1.0 pto.
$$\Pr(\mu > 12.6 \mid Y) = 1 - \Pr(\mu \le 12.6 \mid Y)$$
$$= 0.6954813$$
`1 - pst(12.6, mu = mu.n, sigma = sqrt(sigma2.n / kn), nu = vn)`

2. Un centro de datos corporativo monitorea de manera continua el desempeño de sus servidores con el objetivo de mejorar la confiabilidad del sistema, reducir tiempos de inactividad y optimizar los planes de mantenimiento preventivo. Durante un período de observación de 6 meses, cada vez que ocurre una falla crítica en un servidor, esta se clasifica de acuerdo con el componente principal involucrado. Durante el período analizado se registraron 3000 fallas críticas en total, con los siguientes resultados:

| Tipo de falla | Disco (1) | Memoria (2) | Red (3) | Energía (4) | Software (5) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Portadores | 520 | 310 | 870 | 640 | 660 |

a. Hallar la distribución posterior considerando una distribución priori conjugada con parámetros $\alpha_1 = 5, \alpha_2 = 3, \alpha_3 = 8, \alpha_4 = 6$ y $\alpha_5 = 7$. 2.0 ptos.
$y_1$: Falla crítica en el Disco
$y_2$: " " " Memoria
$y_3$: " " " Red
$y_4$: " " " Energía
$y_5$: " " " Software

Dist. fund. $y \mid \underline{\theta} \sim M(3000, \underline{\theta}) \quad, y_j = 0, 1, 2, \dots, n$
Dist. a priori: $\underline{\theta} \sim D(\alpha_1 = 5, \alpha_2 = 3, \alpha_3 = 8, \alpha_4 = 6, \alpha_5 = 7)$

Dist. posterior: $\underline{\theta} \mid Y \sim D\left(\alpha_1^{(3000)} = 525, \alpha_2^{(3000)} = 313, \alpha_3^{(3000)} = 878, \alpha_4^{(3000)} = 646, \alpha_5^{(3000)} = 667\right)$

b. Calcular la probabilidad posterior de que la proporción de fallas de red sea mayor del 30%. 1.5 ptos.
$$\Pr(\theta_3 > 0.3 \mid Y) = 1 - \Pr(\theta_3 \le 0.3 \mid Y)$$
Sabemos: $\theta_3 \sim \text{Beta}\left(\alpha_3^{(3000)} = 878, \alpha_0^{(3000)} - \alpha_3^{(3000)} = 2151\right)$
$$\text{Donde } x_0^* = \sum_{i=1}^5 x_i$$
$$= 0.1099588$$

### 33. Examen - Modelos multiparamétricos (Normal y Multinomial-Dirichlet), Preguntas 1d, 1e y 2a, 2b

![foto 33](../fotos/33-261211-WA0020.jpg)

d. Calcular la probabilidad posterior que la desviación estándar del diámetro de uno de los ejes metálicos sea mayor de 0.15 mm. Presentar los códigos en R. $\quad$ 1.0 pto.
$$\Pr(\sigma > 0.15 \mid Y) = 1 - \Pr(\sigma^2 \le 0.0225 \mid Y)$$
$$= 0.7551282$$
`1 - pinvchisq(0.0225, nu=20, tau=0.02693636)`

e. ¿Cuál es la probabilidad posterior que el diámetro promedio de los ejes metálicos sea mayor de 12.6 mm? Presentar los códigos en R. $\quad$ 1.0 pto.
$$\Pr(\mu > 12.6 \mid Y) = 1 - \Pr(\mu \le 12.6 \mid Y)$$
$$= 0.6954813$$
`1 - pst(12.6, mu=mu.n, sigma=sqrt(sigma2.n/Kn), nu=vn)`

2. Un centro de datos corporativo monitorea de manera continua el desempeño de sus servidores con el objetivo de mejorar la confiabilidad del sistema, reducir tiempos de inactividad y optimizar los planes de mantenimiento preventivo. Durante un período de observación de 6 meses, cada vez que ocurre una falla crítica en un servidor, esta se clasifica de acuerdo con el componente principal involucrado. Durante el período analizado se registraron 3000 fallas críticas en total, con los siguientes resultados:

| Tipo de falla | Disco (1) | Memoria (2) | Red (3) | Energía (4) | Software (5) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Portadores | 520 | 310 | 870 | 640 | 660 |

a. Hallar la distribución posterior considerando una distribución priori conjugada con parámetros $\alpha_1 = 5, \alpha_2 = 3, \alpha_3 = 8, \alpha_4 = 6$ y $\alpha_5 = 7$. $\quad$ 2.0 ptos.
$y_1$ : Falla crítica en el Disco
$y_2$ : " $\quad$ " $\quad$ " Memoria
$y_3$ : " $\quad$ " $\quad$ " Red
$y_4$ : " $\quad$ " $\quad$ " Energía
$y_5$ : " $\quad$ " $\quad$ " Software

Dist. fund.: $y \mid \theta \sim \mathcal{M}(3000, \theta) \quad , \quad y_j = 0, 1, 2, \dots, n$
Dist. a priori: $\theta \sim \mathcal{D}(\alpha_1 = 5, \alpha_2 = 3, \alpha_3 = 8, \alpha_4 = 6, \alpha_5 = 7)$
Dist. posterior: $\theta \mid Y \sim \mathcal{D}(\alpha_1^{(3000)} = 525, \alpha_2^{(3000)} = 313, \alpha_3^{(3000)} = 878, \alpha_4^{(3000)} = 646, \alpha_5^{(3000)} = 667)$

b. Calcular la probabilidad posterior de que la proporción de fallas de red sea mayor del 30%. $\quad$ 1.5 ptos.
$$\Pr(\theta_3 > 0.3 \mid Y) = 1 - \Pr(\theta_3 \le 0.3 \mid Y)$$
Sabemos: $\theta_3 \sim \text{Beta}\left(\alpha_3^{(3000)} = 878, \alpha_0^{(3000)} - \alpha_3^{(3000)} = 2151\right)$
$$= 0.1099588$$
Donde $x_3^\star = \sum_{i=1}^5 x_i$

### 34. Pregunta 3 y simulación: distribución posterior, pérdida esperada y decisión bayesiana

![foto 34](../fotos/34-261211-WA0030.jpg)

c. Usar un proceso de simulación sobre la distribución posterior con $5000$ números pseudoaleatorios y `set.seed(2763)` para calcular aproximadamente $\Pr\left(\frac{\theta_5}{1-\theta_5} > 0.28\right)$. Presentar los códigos utilizados en R. $1.5\text{ ptos.}$

```R
library(LaplacesDemon)
RNGkind(sample.kind = "Rejection")
set.seed(2763)
theta <- rdirichlet(5000, alpha = c(alpha.post.1, alpha.post.2, alpha.post.3, alpha.post.4, alpha.post.5))
head(theta)
mean(theta[,5] / (1 - theta[,5]) > 0.28)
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

$a_1 = \text{No realizar mantenimiento}$  
$a_2 = \text{Sí realizar mantenimiento}$  

$\theta_1 = \text{Alto}$  
$\theta_2 = \text{Medio}$  
$\theta_3 = \text{Bajo}$  

Se sabe además que en la planta el $40\%$ de las máquinas tiene alto desgaste, el $35\%$ tiene desgaste medio y el resto tiene bajo desgaste.

a. Hallar la distribución posterior. Mostrar las operaciones necesarias para calcular las pérdidas esperadas posteriores. $3.0\text{ ptos.}$

$$f(\theta) = \begin{cases} 0.4 & \text{si } \theta = \theta_1 \\ 0.35 & \text{si } \theta = \theta_2 \\ 0.25 & \text{si } \theta = \theta_3 \end{cases}$$

Como $\theta$ es discreto:

$$\mathcal{D}(a, y) = \sum L(\theta, a) \cdot f(\theta | y)$$

Ejemplo:
$$\mathcal{D}(a_1, y_1) = L(\theta_1, a_1) \cdot f(\theta_1 | y_1) + L(\theta_2, a_1) \cdot f(\theta_2 | y_1) + L(\theta_3, a_1) \cdot f(\theta_3 | y_1)$$

$$\mathcal{D}(a_1, y_1) = 15 \cdot (0.21621622) + 7 \cdot (0.37837838) + 0 \cdot (0.40540541) = 5.89189189$$

De esta manera armamos nuestro cuadro de pérdidas esperadas posteriores:

| | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $a_1$ | $5.89189189$ | $8.99270037$ | $9.62594737$ |
| $a_2$ | $6.21621622$ | $4.68613139$ | $4.65789434$ |
| Óptimo | $a_1$ | $a_2$ | $a_2$ |

Tabla auxiliar de cálculo de la distribución posterior $f(\theta | y) \propto f(y | \theta) f(\theta)$:

| | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $\theta_1$ | $0.21621622$ | $0.40875912$ | $0.52631579$ |
| $\theta_2$ | $0.37837838$ | $0.40875912$ | $0.27631579$ |
| $\theta_3$ | $0.40540541$ | $0.18248175$ | $0.19736842$ |

Suma $1$ (Normalizado con Excel).

Para $f(\theta, y)$ y $f(y)$:
- $\theta_1: 0.15 \cdot 0.4 = 0.06$
- $\theta_2: 0.3 \cdot 0.35 = 0.105$
- $\theta_3: 0.45 \cdot 0.25 = 0.1125$

Suma: $0.06 + 0.105 + 0.1125 = 0.2775$ (Tiene que sumar $1$ por lo que se normaliza).

Cálculos por fila:
- $\theta_1: \frac{0.06}{0.2775} = 0.21621622$
- $\theta_2: \frac{0.105}{0.2775} = 0.37837838$
- $\theta_3: \frac{0.1125}{0.2775} = 0.40540541$

Y así en todos los casos.

### 35. Tercera Práctica Calificada - Problema 1: Modelo normal con media y varianza desconocidas (control de calidad industrial)

![foto 35](../fotos/35-261211-WA0031.jpg)

Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026 - 0
Grupo A

**Tercera Práctica Calificada de Estadística Bayesiana**

1. En un proceso de control de calidad industrial, se evalúa el diámetro (en milímetros) de un tipo de eje metálico producido por una máquina CNC (Computer Numerical Control), ya que desviaciones pequeñas en el diámetro pueden afectar el ensamblaje final del producto. Se seleccionan 14 ejes al azar y se obtienen las siguientes mediciones (en mm):

| 12.45 | 12.62 | 12.38 | 12.71 | 12.56 | 12.80 | 12.67 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 12.59 | 12.74 | 12.41 | 12.69 | 12.53 | 12.77 | 12.88 |

Asumir que las mediciones tienen una distribución aproximadamente normal, con media y varianza desconocidas, y que la distribución a priori conjunta es normal chi-cuadrado inversa de escala con parámetros: $\mu_0 = 12.6$, $k_0 = 8$, $\nu_0 = 6$ y $\sigma_0^2 = 0.04$.

a. Presentar las distribuciones marginales posteriores indicando los valores correspondientes para sus parámetros. (2.0 ptos.)

* $Y$: Diámetro de un tipo de eje metálico (en milímetros)
* $y \mid \mu, \sigma^2 \sim \mathcal{N}(\mu, \sigma^2)$, $y \in \mathbb{R}$
* Muestra: $\underline{y} = (y_1, y_2, \dots, y_{14})$
* Dist. a priori: $\mu, \sigma^2 \sim \mathcal{X}_{ic}^2 \left( \mu_0 = 12.6, \frac{\sigma^2}{k_0}, \nu_0 = 6, \hat{\sigma}_0^2 = 0.04 \right)$, $\mu, \sigma^2 > 0$
* Dist. marginales post.:
  * $\mu \mid \underline{y} \sim t_{20} \left( \mu_{14} = 12.61818, \sigma_{14}^2 = 0.00122438 \right)$
  * $\sigma^2 \mid \underline{y} \sim \chi_{ic}^2 \left( \nu_{14} = 20, \hat{\sigma}_{14}^2 = 0.02693636 \right)$

b. Hallar el intervalo de credibilidad posterior del 97% para la media. (1.0 pto.)

$$\Pr(12.53643 \le \mu \le 12.699931 \mid \underline{y}) = 0.97$$

c. Hallar el intervalo de credibilidad posterior del 93% para la varianza. (1.0 pto.)

$$\Pr(0.01639726 \le \sigma^2 \le 0.05247662 \mid \underline{y}) = 0.93$$
