# Modelos uniparamétricos: apuntes revisados

## El esquema del capítulo

### 1. Etapas y tabla de modelos conjugados

> [!note] Resumen añadido en la revisión.

**Etapas:** Variable (en palabras, $\underline{y}=(y_1,\dots,y_n)$ y dominio) → Dist. fundamental → F.V. → Dist. a priori → Dist. posterior → Dist. predictiva posterior.

| Dist. fundamental | Dist. a priori | Dist. posterior | Predictiva posterior |
|---|---|---|---|
| Bernoulli$(\theta)$ | Beta$(\alpha,\beta)$ | Beta$(\alpha+\sum y_i,\;\beta+n-\sum y_i)$ | Beta-binomial |
| Normal, $\sigma^2$ conocida | $N(\mu_0,\tau_0^2)$ | $N(\mu_n,\tau_n^2)$ | $N(\mu_n,\tau_n^2+\sigma^2)$ |
| Normal, $\theta$ conocida | $\chi^2$-inv$(\nu_0,\sigma_0^2)$ | $\chi^2$-inv$(\nu_n,\sigma_n^2)$ | $t_{\nu_n}(\theta,\sigma_n^2)$ |
| Poisson$(\theta)$ | Gamma$(\alpha,\beta)$ | Gamma$(\alpha+\sum y_i,\;\beta+n)$ | Binomial negativa |
| Exponencial$(\theta)$ | Gamma$(\alpha,\beta)$ | Gamma$(\alpha+n,\;\beta+\sum y_i)$ | Pareto |

## Modelo Bernoulli

### 2. Ejemplo 6: tratamiento para el cáncer

> [!note] Resuelto en la revisión con los datos de la diapositiva y el código R.

**Variable**

$y$: condición del paciente que recibió el tratamiento.

$$y=\begin{cases}1&\text{sobrevive más de 6 meses}\\0&\text{caso contrario}\end{cases}$$

$$\underline{y}=(y_1,y_2,\dots,y_{15}),\qquad\sum y_i=9$$

**Dominio:** $y\in\{0,1\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**F.V.:** $L(\theta\mid\underline{y})=\theta^{9}(1-\theta)^{6}$

**Dist. a priori:** $\theta\sim\text{Beta}(3,7)$

**1. Dist. posterior:** $\theta\mid\underline{y}\sim\text{Beta}(\alpha_{15}=12,\;\beta_{15}=13)$

**2.** $\Pr(\theta>0.6\mid\underline{y})=0.1143$

### 3. Ejemplo 6: predictiva posterior

![foto 3](fotos-revisados/16-261210-WA0018.jpg)

**Variable:** $\tilde y=\sum_{i=1}^5\tilde y_i$, número de pacientes que sobreviven en una nueva muestra de 5.

**Dominio:** $\tilde y\in\{0,1,\dots,5\}$

**Dist. predictiva posterior:** $\tilde y\mid\underline{y}\sim\text{BB}(m=5,\;\alpha_{15}=12,\;\beta_{15}=13)$

$$\boxed{\Pr(\tilde y=2\mid\underline{y})=0.2989}$$

## Normal con varianza conocida (caso 1)

### 4. Variable, dist. fundamental y F.V.

![foto 4](fotos-revisados/01-261203-WA0122.jpg)

Hay dos casos del modelo normal con un parámetro:

- **Caso 1:** se desconoce la media $\theta$; $\sigma^2$ es conocida.
- **Caso 2:** se desconoce $\sigma^2$; la media $\theta$ es conocida.

**Variable**

$y$: observación continua, $\underline{y}=(y_1,y_2,\dots,y_n)$. **Dominio:** $y\in\mathbb{R}$

**Dist. fundamental:** $y\mid\theta\sim N(\theta,\sigma^2)$

$$f(y\mid\theta)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{1}{2\sigma^2}(y-\theta)^2\right\}$$

**F.V.**

$$L(\theta\mid\underline{y})\propto\exp\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^n(y_i-\theta)^2\right\}$$

### 5. Simplificar la F.V.

![foto 5](fotos-revisados/02-260905-WA0003.jpg)

$$\sum(y_i-\theta)^2=\sum y_i^2-2\theta\sum y_i+n\theta^2$$

El término $\sum y_i^2$ no depende de $\theta$, así que pasa a la constante:

$$\boxed{L(\theta\mid\underline{y})\propto\exp\left\{-\frac{n}{2\sigma^2}\left(\theta^2-2\theta\bar y\right)\right\}}$$

### 6. Dist. a priori y planteo de la posterior

![foto 6](fotos-revisados/03-261203-WA0115.jpg)

**Dist. a priori** (conjugada): $\theta\sim N(\mu_0,\tau_0^2)$

$$f(\theta)\propto\exp\left\{-\frac{1}{2\tau_0^2}\left(\theta^2-2\theta\mu_0\right)\right\}$$

**Dist. posterior**

$$f(\theta\mid\underline{y})\propto L(\theta\mid\underline{y})\,f(\theta)\propto\exp\left\{-\frac{n}{2\sigma^2}(\theta^2-2\theta\bar y)-\frac{1}{2\tau_0^2}(\theta^2-2\theta\mu_0)\right\}$$

### 7. Dist. posterior: completar la normal

![foto 7](fotos-revisados/04-261203-WA0123.jpg)

Con denominador común $\sigma^2\tau_0^2$:

$$f(\theta\mid\underline{y})\propto\exp\left\{-\frac{n\tau_0^2+\sigma^2}{2\sigma^2\tau_0^2}\left(\theta^2-2\theta\,\frac{n\tau_0^2\bar y+\sigma^2\mu_0}{n\tau_0^2+\sigma^2}\right)\right\}$$

Es el núcleo de una normal:

$$\boxed{\theta\mid\underline{y}\sim N(\mu_n,\tau_n^2)}$$

$$\mu_n=\frac{\frac{1}{\tau_0^2}\mu_0+\frac{n}{\sigma^2}\bar y}{\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}},\qquad\tau_n^2=\frac{1}{\frac{1}{\tau_0^2}+\frac{n}{\sigma^2}}$$

### 8. Predictiva posterior: planteo

![foto 8](fotos-revisados/05-261203-WA0116.jpg)

**Variable:** $\tilde y$, una nueva observación. **Dominio:** $\tilde y\in\mathbb{R}$

**Dist. predictiva posterior**

$$f(\tilde y\mid\underline{y})=\int_{-\infty}^{\infty}f(\tilde y\mid\theta)\,f(\theta\mid\underline{y})\,d\theta$$

$$\propto\exp\left\{-\frac{\tilde y^2}{2\sigma^2}\right\}\int_{-\infty}^{\infty}\exp\left\{-\frac{1}{2\sigma^2}(\theta^2-2\theta\tilde y)-\frac{1}{2\tau_n^2}(\theta^2-2\theta\mu_n)\right\}d\theta$$

El exponente se agrupa como una normal en $\theta$:

$$-\frac{1}{2\,\frac{\sigma^2\tau_n^2}{\tau_n^2+\sigma^2}}\left(\theta^2-2\theta\,\frac{\tilde y\tau_n^2+\mu_n\sigma^2}{\tau_n^2+\sigma^2}\right)$$

### 9. Predictiva posterior: integrar θ

![foto 9](fotos-revisados/07-261210-WA0006.jpg)

Se completa el cuadrado y la integral de la normal vale 1. Queda:

$$f(\tilde y\mid\underline{y})\propto\exp\left\{-\frac{\tilde y^2}{2\sigma^2}+\frac{(\tilde y\tau_n^2+\mu_n\sigma^2)^2}{2\sigma^2\tau_n^2(\tau_n^2+\sigma^2)}\right\}$$

### 10. Predictiva posterior: resultado

![foto 10](fotos-revisados/06-261203-WA0103.jpg)

$$f(\tilde y\mid\underline{y})\propto\exp\left\{-\frac{1}{2(\tau_n^2+\sigma^2)}\left(\tilde y^2-2\tilde y\mu_n\right)\right\}$$

$$\boxed{\tilde y\mid\underline{y}\sim N\left(\mu_n,\;\tau_n^2+\sigma^2\right)}$$

### 11. Ejemplo 7: presión sanguínea

> [!note] Resuelto en la revisión con los datos de la diapositiva y el código R.

**Variable**

$y$: cambio en la presión sanguínea (mmHg) de un paciente tras tomar la droga; negativo significa que bajó.

$$\underline{y}=(3.7,\,-6.7,\,10.5,\,-6.1,\,-17.6,\,2.3,\,-7.9,\,-8.9)$$

**Dominio:** $y\in\mathbb{R}$

**Dist. fundamental:** $y\mid\theta\sim N(\theta,25)$, con $n=8$, $\bar y=-3.84$

**Dist. a priori:** $\theta\sim N(0,100)$

**1. Dist. posterior:** $\theta\mid\underline{y}\sim N(-3.72,\;3.03)$

**2.** $\Pr(\theta<0\mid\underline{y})=0.9837$

**3. Dist. predictiva posterior:** $\tilde y\mid\underline{y}\sim N(-3.72,\;28.03)$, y la probabilidad de que la droga le baje la presión es $\Pr(\tilde y<0\mid\underline{y})=0.7589$

## Normal con media conocida (caso 2)

### 12. F.V., priori y posterior

> [!note] Resumen de la diapositiva "Caso 2: modelo normal con media conocida".

**Variable:** $y$ continua, $\underline{y}=(y_1,\dots,y_n)$. **Dominio:** $y\in\mathbb{R}$

**Dist. fundamental:** $y\mid\sigma^2\sim N(\theta,\sigma^2)$, con $\theta$ conocido

**F.V.**

$$L(\sigma^2\mid\underline{y})\propto(\sigma^2)^{-n/2}\exp\left\{-\frac{1}{2\sigma^2}\sum(y_i-\theta)^2\right\}$$

**Dist. a priori:** $\sigma^2\sim\chi^2\text{-inv}(\nu_0,\sigma_0^2)$

**Dist. posterior**

$$\boxed{\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(\nu_n=\nu_0+n,\;\;\sigma_n^2=\frac{\nu_0\sigma_0^2+\sum(y_i-\theta)^2}{\nu_n}\right)}$$

### 13. Predictiva posterior con varianza desconocida

![foto 13](fotos-revisados/08-261210-WA0007.jpg)

**Variable:** $\tilde y$, una nueva observación. **Dominio:** $\tilde y\in\mathbb{R}$

**Dist. predictiva posterior**

$$f(\tilde y\mid\underline{y})\propto\left[(\tilde y-\theta)^2+\nu_n\sigma_n^2\right]^{-\frac{\nu_n+1}{2}}\propto\left[1+\frac{1}{\nu_n}\left(\frac{\tilde y-\theta}{\sigma_n}\right)^2\right]^{-\frac{\nu_n+1}{2}}$$

$$\boxed{\tilde y\mid\underline{y}\sim t_{\nu_n}(\theta,\;\sigma_n^2)}$$

### 14. Ejemplo 8: máquina empaquetadora

![foto 14](fotos-revisados/09-261210-WA0016.jpg)

**Variable**

$y$: peso (gramos) de un paquete, $\underline{y}=(y_1,\dots,y_{14})$. **Dominio:** $y>0$ (se modela con una normal)

**Dist. fundamental:** $y\mid\sigma^2\sim N(500,\sigma^2)$

**Dist. a priori:** $\sigma^2\sim\chi^2\text{-inv}(\nu_0=4,\;\sigma_0^2=0.025)$

**1. Dist. posterior:** $\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(\nu_{14}=18,\;\sigma_{14}^2=0.0441)$

**2.** El proceso está fuera de control si la varianza supera 0.05:

$$\Pr(\sigma^2>0.05\mid\underline{y})=0.3977$$

## Poisson y exponencial

### 15. Ejemplo 9: incendios semanales

> [!note] Resuelto en la revisión con los datos de la diapositiva y el código R.

**Variable:** $y$: número de incendios por semana en una ciudad, $\underline{y}=(y_1,\dots,y_{10})$ con $\sum y_i=4$.

**Dominio:** $y\in\{0,1,2,\dots\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Poisson}(\theta)$

**Dist. a priori:** $\theta\sim\text{Gamma}(2,1)$

**1. Dist. posterior:** $\theta\mid\underline{y}\sim\text{Gamma}(6,\,11)$

**2.** $\Pr(\theta<1\mid\underline{y})=0.9625$

**3. Dist. predictiva posterior:** $\tilde y\mid\underline{y}\sim\text{BN}(6,\,11)$, con $\Pr(\tilde y<3\mid\underline{y})=0.9765$

### 16. Ejemplo 10: tiempo de vida de un componente

![foto 16](fotos-revisados/10-261210-WA0004.jpg)

**Variable**

$y$: tiempo de vida de un componente eléctrico (miles de horas), $\underline{y}=(y_1,y_2,\dots,y_{10})$ con $\sum y_i=1.066$.

**Dominio:** $y>0$

**Dist. fundamental:** $y\mid\theta\sim\text{Exp}(\theta)$, con $f(y\mid\theta)=\theta e^{-\theta y}$ y $E[y\mid\theta]=1/\theta$

**Dist. a priori:** $\theta\sim\text{Gamma}(45,\,5)$

**a. Dist. posterior:** $\theta\mid\underline{y}\sim\text{Gamma}(\alpha_{10}=55,\;\beta_{10}=6.066)$

**b.** Probabilidad de que el tiempo medio supere 100 horas (0.1 miles):

$$\Pr\left(\tfrac1\theta>0.1\mid\underline{y}\right)=\Pr(\theta<10\mid\underline{y})=0.7832$$

> [!note] La transcripción decía $\beta_{10}=60.66$. Con $\beta+\sum y_i=5+1.066=6.066$ sale la probabilidad de la pizarra.

### 17. Dato censurado: solo se sabe que y ≥ 100

![foto 17](fotos-revisados/12-261210-WA0012.jpg)

**Variable:** $y$: tiempo de espera. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\theta\sim\text{Exp}(\theta)$, con acumulada $F(y\mid\theta)=1-e^{-\theta y}$

**F.V.** Como no se observó el valor, se usa la probabilidad del suceso:

$$\Pr(y\ge100\mid\theta)=e^{-100\theta}$$

**Dist. a priori:** $\theta\sim\text{Gamma}(\alpha,\beta)$

**a. Dist. posterior**

$$f(\theta\mid y\ge100)\propto e^{-100\theta}\,\theta^{\alpha-1}e^{-\beta\theta}$$

$$\boxed{\theta\mid y\ge100\sim\text{Gamma}(\alpha,\;\beta+100)}$$

$$E[\theta]=\frac{\alpha}{\beta+100},\qquad\text{Var}(\theta)=\frac{\alpha}{(\beta+100)^2}$$

### 18. Si en cambio se observa y = 100

![foto 18](fotos-revisados/14-261203-WA0181.jpg)

**F.V.** Ahora se usa la densidad: $f(y=100\mid\theta)=\theta e^{-100\theta}$

**b. Dist. posterior**

$$\boxed{\theta\mid y=100\sim\text{Gamma}(\alpha+1,\;\beta+100)}$$

$$E[\theta]=\frac{\alpha+1}{\beta+100},\qquad\text{Var}(\theta)=\frac{\alpha+1}{(\beta+100)^2}$$

## Priori no informativa de Jeffreys

### 19. La receta

![foto 19](fotos-revisados/11-261203-WA0177.jpg)

**Principio de invarianza:** la regla para elegir la priori debe dar un resultado equivalente si se aplica al parámetro transformado.

1. $\log f(y\mid\theta)$
2. Derivar dos veces respecto de $\theta$.
3. **Información de Fisher:**

$$J(\theta)=-E\left[\frac{d^2}{d\theta^2}\log f(y\mid\theta)\,\Big|\,\theta\right]$$

4. **Priori:**

$$\boxed{f(\theta)\propto[J(\theta)]^{1/2}}$$

### 20. Práctica 2, ejercicio 16c: media de una normal

![foto 20](fotos-revisados/21-261210-WA0008.jpg)

**Variable:** $y$ continua, $y\in\mathbb{R}$. **Dist. fundamental:** $y\mid\mu\sim N(\mu,\sigma^2)$, con $\sigma^2$ conocida.

$$\log f=\text{cte}-\frac{(y-\mu)^2}{2\sigma^2},\qquad\frac{d\log f}{d\mu}=\frac{y-\mu}{\sigma^2},\qquad\frac{d^2\log f}{d\mu^2}=-\frac{1}{\sigma^2}$$

$$J(\mu)=\frac{1}{\sigma^2}$$

**Dist. a priori**

$$f(\mu)\propto\left[\frac{1}{\sigma^2}\right]^{1/2}\propto1,\qquad\mu\in\mathbb{R}$$

Es una distribución **impropia**: no integra 1.

### 21. Escala de una distribución Laplace

![foto 21](fotos-revisados/30-261203-WA0210.jpg)

**Variable:** $y$ continua, $y\in\mathbb{R}$. **Parámetro:** $\sigma>0$, con $\mu$ conocido.

**Dist. fundamental**

$$f(y\mid\sigma)=\frac{1}{2\sigma}\exp\left\{-\frac{|y-\mu|}{\sigma}\right\}$$

$$\frac{d^2\log f}{d\sigma^2}=\frac{1}{\sigma^2}-\frac{2|y-\mu|}{\sigma^3}$$

**Cambio de variable** $w=|y-\mu|$, con $w>0$: hay dos ramas ($y=\mu+w$ y $y=\mu-w$), ambas con jacobiano en valor absoluto 1. Sumando:

$$f(w\mid\sigma)=\frac1\sigma e^{-w/\sigma}\quad\Rightarrow\quad E[w\mid\sigma]=\sigma$$

$$J(\sigma)=-\frac{1}{\sigma^2}+\frac{2\sigma}{\sigma^3}=\frac{1}{\sigma^2}$$

**a. Dist. a priori:** $f(\sigma)\propto\sigma^{-1}$

**b. Dist. posterior:** $\sigma\mid\underline{y}\sim\text{GI}\left(n,\;\sum|y_i-\mu|\right)$

### 22. Ejemplo 11: tratamiento sin información previa

![foto 22](fotos-revisados/15-261203-WA0167.jpg)

**Variable**

$$y=\begin{cases}1&\text{sobrevive más de 6 meses}\\0&\text{caso contrario}\end{cases},\qquad\underline{y}=(y_1,\dots,y_{15}),\;\;\sum y_i=9$$

**Dominio:** $y\in\{0,1\}$. **Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**1. Dist. a priori de Jeffreys**

$$f(\theta)\propto\theta^{-1/2}(1-\theta)^{-1/2},\qquad\theta\sim\text{Beta}\left(\tfrac12,\tfrac12\right)$$

**2. Dist. posterior:** $\theta\mid\underline{y}\sim\text{Beta}(9.5,\;6.5)$

### 23. Ejemplo 11: predictiva posterior

![foto 23](fotos-revisados/18-261203-WA0165.jpg)

**3.** $\tilde y=\sum_{i=1}^5\tilde y_i$, con $\tilde y\in\{0,\dots,5\}$

**Dist. predictiva posterior:** $\tilde y\mid\underline{y}\sim\text{BB}(5,\;9.5,\;6.5)$

$$\boxed{\Pr(\tilde y=2\mid\underline{y})=0.2222}$$

## Mixtura de prioris

### 24. La idea

![foto 24](fotos-revisados/17-261203-WA0171.jpg)

Se usa cuando la información previa tiene más de un "pico".

**Dist. a priori**

$$f(\theta)=w_1f_1(\theta)+w_2f_2(\theta)+\dots+w_kf_k(\theta),\qquad w_i>0,\;\sum w_i=1$$

**Dist. posterior:** cada componente se actualiza por separado y los pesos cambian según qué tan bien explica los datos:

$$\boxed{f(\theta\mid\underline{y})=\sum_{i=1}^k w_i^*\,f_i(\theta\mid\underline{y})}$$

**Predictiva posterior:** la misma mezcla, con los pesos $w_i^*$.

### 25. Ejemplo 12: moneda con imperfecciones

> [!note] Resultados calculados en la revisión (coinciden con el código R). El enunciado se ve en la foto anterior.

**Variable:** $y$: resultado de hacer girar la moneda (1 = cara, 0 = sello). $n=10$, $\sum y_i=4$.

**Dominio:** $y\in\{0,1\}$. **Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**Dist. a priori:** $f(\theta)=\tfrac14\,\text{Be}_1(6,14)+\tfrac34\,\text{Be}_2(7,3)$

**1. Dist. posterior:** $f(\theta\mid\underline{y})=0.4720\,\text{Be}_1(10,20)+0.5280\,\text{Be}_2(11,9)$

**2.** $\Pr(0.3<\theta<0.7\mid\underline{y})=0.7783$

### 26. Ejercicio 26: accidentes de tránsito

![foto 26](fotos-revisados/22-261021-WA0042.jpg)

**Variable:** $y$: número de accidentes de tránsito por semana. $n=20$, $\sum y_i=8$.

**Dominio:** $y\in\{0,1,2,\dots\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Poisson}(\theta)$

**Dist. a priori:** $f(\theta)=\tfrac23\,G_1(8,2)+\tfrac13\,G_2(9,3)$

**a. Dist. posterior:** $f(\theta\mid\underline{y})=0.3786\,G_1(16,22)+0.6214\,G_2(17,23)$

**b.** $\Pr(\theta<0.6\mid\underline{y})=0.2374$

**c.** $\tilde y=\tilde y_i$. **Dist. predictiva posterior:** $0.3786\,\text{BN}_1(16,22)+0.6214\,\text{BN}_2(17,23)$

$$\Pr(\tilde y<2\mid\underline{y})=0.8301$$

### 27. Ejercicio 27: inspección técnica vehicular

![foto 27](fotos-revisados/23-261021-WA0041.jpg)

**Variable:** $y$: número de vehículos atendidos por día. $n=8$, $\sum y_i=40$ (los días 4 y 5 solo se conoce su total, 15).

**Dominio:** $y\in\{0,1,2,\dots\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Poisson}(\theta)$

**Dist. a priori:** $f(\theta)=0.2\,G_1(27,3)+0.8\,G_2(16,2)$

**a. Dist. posterior:** $f(\theta\mid\underline{y})=0.0638\,G_1(67,11)+0.9362\,G_2(56,10)$

**b.** $\Pr(3<\theta<6\mid\underline{y})=0.6987$

**c.** $\tilde y=\sum_{i=1}^5\tilde y_i$. **Dist. predictiva posterior:** $0.0638\,\text{BN}_1\left(67,\tfrac{11}{5}\right)+0.9362\,\text{BN}_2\left(56,\tfrac{10}{5}\right)$

$$\Pr(\tilde y>23\mid\underline{y})=0.7549$$

### 28. Ejercicio 30: gastos en Navidad

![foto 28](fotos-revisados/24-261021-WA0040.jpg)

**Variable:** $y$: gasto de una persona en Navidad (miles de soles). $n=10$, $\bar y=1.112$.

**Dominio:** $y>0$ (se modela con una normal)

**Dist. fundamental:** $y\mid\theta\sim N(\theta,\,0.3^2)$

**Dist. a priori:** $f(\theta)=0.6\,N_1(1.5,\,0.2^2)+0.4\,N_2(1.0,\,0.1^2)$

**a. Dist. posterior:** $f(\theta\mid\underline{y})=0.2185\,N_1(1.1833,\,0.00735)+0.7815\,N_2(1.0589,\,0.00474)$

**b.** $\Pr(\theta>1.1\mid\underline{y})=0.3976$

**c. Dist. predictiva posterior:** $0.2185\,N_1(1.1833,\,0.00735+0.09)+0.7815\,N_2(1.0589,\,0.00474+0.09)$

$$\Pr(\tilde y<1.008\mid\underline{y})=0.4021$$

### 29. Bacterias resistentes a un antibiótico

![foto 29](fotos-revisados/31-261203-WA0211.jpg)

**Variable**

$$y=\begin{cases}1&\text{bacteria resistente al antibiótico}\\0&\text{no resistente}\end{cases},\qquad n=20,\;\;\sum y_i=9$$

**Dominio:** $y\in\{0,1\}$. **Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**Dist. a priori:** $f(\theta)=0.7\,\text{Be}_1(5,15)+0.3\,\text{Be}_2(12,4)$

**a. Dist. posterior:** $f(\theta\mid\underline{y})=0.8515\,\text{Be}_1(14,26)+0.1485\,\text{Be}_2(21,15)$, con $\Pr(\theta<0.3\mid\underline{y})=0.2217$

**b.** $\tilde y=\sum_{i=1}^{10}\tilde y_i$. **Dist. predictiva posterior:** $0.8515\,\text{BB}_1(10,14,26)+0.1485\,\text{BB}_2(10,21,15)$

$$\Pr(\tilde y>5\mid\underline{y})=0.1886$$

> [!note] La transcripción decía $\tilde y\ge5$, que daría 0.344. El 0.1886 corresponde a $\tilde y>5$.

## Ejercicios de práctica y examen

### 30. Concentración en muestras de agua

![foto 30](fotos-revisados/29-261203-WA0146.jpg)

**Variable**

$$y=\begin{cases}1&\text{la muestra supera el límite de concentración}\\0&\text{caso contrario}\end{cases},\qquad n=60,\;\;\sum y_i=18$$

**Dominio:** $y\in\{0,1\}$. **Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**Dist. a priori:** $\theta\sim\text{Beta}(6,14)$

**a. Dist. posterior:** $\theta\mid\underline{y}\sim\text{Beta}(24,56)$

**b.** $\tilde y=\sum_{i=1}^8\tilde y_i$. **Dist. predictiva posterior:** $\tilde y\mid\underline{y}\sim\text{BB}(8,24,56)$

$$\Pr(\tilde y=3\mid\underline{y})=0.2430$$

> [!note] La transcripción decía $\tilde y=2$, que daría 0.285. El 0.2430 corresponde a $\tilde y=3$.

En la misma foto, el problema 2: con $f(y\mid\sigma)=\sqrt{\dfrac{\sigma}{2\pi}}\dfrac{\exp\{-\sigma/[2(y-2)]\}}{(y-2)^{3/2}}$ para $y>2$ y priori Gamma$(\alpha,\beta)$:

$$\sigma\mid\underline{y}\sim\text{Gamma}\left(\alpha+\frac n2,\;\;\beta+\frac12\sum\frac{1}{y_i-2}\right)$$

### 31. Parámetro con tres valores posibles

![foto 31](fotos-revisados/28-261203-WA0147.jpg)

**Variable:** $y$ continua con $y>\mu$. **Parámetro:** $\mu\in\{2,4,6\}$

**Dist. fundamental**

$$f(y\mid\mu)=\frac{1}{\sqrt\pi}\,\frac{\exp\{-1/(y-\mu)\}}{(y-\mu)^{3/2}}$$

**Dist. a priori:** probabilidades 0.5, 0.3 y 0.2.

**a. Distribución marginal:** $f(y)=0.5f(y\mid2)+0.3f(y\mid4)+0.2f(y\mid6)=f_1(y)+f_2(y)+f_3(y)$

**b. Dist. posterior:** $f(\mu\mid y)=f_j(y)/f(y)$ para cada valor de $\mu$.

**c.** $\Pr(\mu=4\mid y=8)=0.2895$

### 32. Varianza de la posterior frente a la priori

![foto 32](fotos-revisados/25-261203-WA0240.jpg)

**Variable:** $y\in\{0,1\}$, $\underline{y}=(y_1,\dots,y_n)$ con $\sum y_i=k$.

**Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**Dist. a priori:** $\theta\sim U(0,1)=\text{Beta}(1,1)$, con $\text{Var}(\theta)=\frac1{12}$

**Dist. posterior:** $\theta\mid\underline{y}\sim\text{Beta}(\alpha_n=k+1,\;\beta_n=n-k+1)$

**Demostrar que la varianza disminuye:**

$$\text{Var}(\theta\mid\underline{y})=\frac{\alpha_n\beta_n}{(\alpha_n+\beta_n)^2}\cdot\frac{1}{n+3}$$

El primer factor es como máximo $\frac14$ (media geométrica y aritmética) y, como $n>0$, $\frac1{n+3}<\frac13$. Entonces:

$$\boxed{\text{Var}(\theta\mid\underline{y})<\frac1{12}=\text{Var}(\theta)}$$

La parte de arriba de la foto es la deducción de la predictiva binomial negativa con exposición (ejercicio 14 de la práctica 1).

### 33. Exponencial con media θ y priori Gamma inversa

![foto 33](fotos-revisados/26-261203-WA0086.jpg)

**Variable:** $y>0$, $\underline{y}=(y_1,\dots,y_n)$

**Dist. fundamental:** exponencial con media $\theta$: $f(y\mid\theta)=\frac1\theta e^{-y/\theta}$

**F.V.:** $L(\theta\mid\underline{y})=\theta^{-n}\exp\left\{-\sum y_i/\theta\right\}$

**Dist. a priori:** $\theta\sim\text{GI}(\alpha,\beta)$

**Dist. posterior**

$$\boxed{\theta\mid\underline{y}\sim\text{GI}\left(\alpha+n,\;\;\beta+\sum y_i\right)}$$

### 34. Laplace con priori Gamma inversa

![foto 34](fotos-revisados/27-261203-WA0133.jpg)

**Variable:** $y\in\mathbb{R}$, $\underline{y}=(y_1,\dots,y_n)$

**Dist. fundamental:** $f(y\mid\theta)=\dfrac{1}{2\theta}\exp\left\{-\dfrac{|y|}{\theta}\right\}$

**F.V.:** $L(\theta\mid\underline{y})\propto\theta^{-n}\exp\left\{-\sum|y_i|/\theta\right\}$

**Dist. a priori:** $\theta\sim\text{GI}(\alpha,\beta)$

**Dist. posterior**

$$\boxed{\theta\mid\underline{y}\sim\text{GI}\left(\alpha+n,\;\;\beta+\sum|y_i|\right)}$$

### 35. Tiempo de respuesta de una API

![foto 35](fotos-revisados/32-261203-WA0208.jpg)

**Variable:** $y$: tiempo de respuesta (segundos) de una API crítica. $n=16$. **Dominio:** $y>0$ (se modela con una normal)

**Dist. fundamental:** $y\mid\sigma^2\sim N(0.2,\;\sigma^2)$

**Dist. a priori:** $\sigma^2\sim\chi^2\text{-inv}(5,\;0.004)$

**a. Dist. posterior:** $\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(21,\;0.00095957)$

**b.** $\Pr(\sigma<0.03\mid\underline{y})=0.3773$

**c.** $\tilde y=\sum_{i=1}^5\tilde y_i$. **Dist. predictiva posterior:** $\tilde y\mid\underline{y}\sim t_{21}(1,\;5\times0.00095957)$

$$\Pr(\tilde y>1.005\mid\underline{y})=0.4716$$

### 36. Tiempo activo de un microservicio

![foto 36](fotos-revisados/32-261203-WA0208.jpg)

**Variable:** $y$: tiempo (en horas) que permanece activo un microservicio. $n=10$. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\lambda\sim\text{Exp}(\lambda)$

**Dist. a priori:** $\lambda\sim\text{Gamma}(6,\,2)$

**a. Dist. posterior:** $\lambda\mid\underline{y}\sim\text{Gamma}(16,\;42.1)$

**b.** $\Pr(0.2<\lambda<0.5\mid\underline{y})=0.8781$

**c.** $\tilde y=\sum_{i=1}^5\tilde y_i$. **Dist. predictiva posterior:** $\tilde y/42.1\sim\text{Beta prima}(5,\,16)$

$$\Pr(12<\tilde y<25\mid\underline{y})=0.4517$$
