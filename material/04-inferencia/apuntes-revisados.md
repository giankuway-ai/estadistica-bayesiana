# Inferencia bayesiana: apuntes revisados

## Los patrones del capítulo

### 1. Tres tipos de ejercicio, tres recetas

> [!note] Resumen añadido en la revisión. Toda la inferencia se hace sobre la distribución posterior.

**A. Decisión**

1. Definir los **estados** $\theta_i$, las **observaciones** $y_j$ y las **acciones** $a_k$ en palabras.
2. Tablas de $f(y\mid\theta)$, $f(\theta)$ y la **función pérdida** $L(\theta,a)$.
3. Conjunta $f(y,\theta)=f(y\mid\theta)f(\theta)$ y marginal $f(y)$.
4. **Dist. posterior** $f(\theta\mid y)$.
5. **Pérdida esperada posterior** $\rho(a,y)=\sum_\theta L(\theta,a)f(\theta\mid y)$
6. **Regla de Bayes** $d(y)$: la acción de menor $\rho$ para cada $y$.
7. **Riesgo de Bayes** $RB(d)=\sum_y\rho(d(y),y)\,f(y)$

**B. Estimación**

Variable → Dist. fundamental → F.V. → Priori → Posterior → estimador según la función pérdida → intervalo.

| Función pérdida | Estimador |
|---|---|
| Cuadrática $(\theta-a)^2$ | Media posterior |
| Valor absoluto $\lvert\theta-a\rvert$ | Mediana posterior |
| 0-1 | Moda posterior |

**C. Pruebas de hipótesis**

Hipótesis → probabilidades a priori y odds → probabilidades posteriores y odds → **factor de Bayes** → interpretación.

## Teoría de decisión

### 2. Ejemplo 18: política de vacunación

> [!note] Resuelto en la revisión con los datos de la diapositiva.

**Estados:** $\theta_1$ = inmune, $\theta_2$ = vulnerable. **Observación:** $y$ = reacción a la prueba. **Acciones:** $a_1$ = no vacunar, $a_2$ = vacunar.

**Dist. a priori:** $\Pr(\theta_1)=0.6$, $\Pr(\theta_2)=0.4$

**Pérdidas:** no vacunar a un vulnerable cuesta 20; vacunar a un inmune cuesta 8.

| | Insignificante | Suave | Moderada | Fuerte |
|---|---|---|---|---|
| $f(y)$ | 0.246 | 0.248 | 0.226 | 0.280 |
| $f(\theta_1\mid y)$ | 0.854 | 0.726 | 0.558 | 0.300 |
| $f(\theta_2\mid y)$ | 0.146 | 0.274 | 0.442 | 0.700 |
| $\rho(a_1,y)$ | **2.93** | **5.48** | 8.85 | 14.00 |
| $\rho(a_2,y)$ | 6.83 | 5.81 | **4.46** | **2.40** |
| Regla $d(y)$ | no vacunar | no vacunar | vacunar | vacunar |

$$RB(d)=3.76\text{ soles}$$

### 3. Práctica 4, ejercicio 1: polvo atmosférico

![foto 3](fotos-revisados/01-261203-WA0218.jpg)

**Estados:** $\theta_1$ = el distrito supera el estándar, $\theta_2$ = no lo supera. **Observación:** concentración baja ($y_1$), media ($y_2$) o alta ($y_3$). **Acciones:** $a_1$ = invertir en la campaña, $a_2$ = no invertir.

**Dist. a priori:** $\Pr(\theta_1)=0.3$. **Pérdidas:** invertir si no supera, 25; no invertir si supera, 60.

| | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $f(y)$ | 0.403 | 0.186 | 0.411 |
| $\rho(a_1,y)$ | 22.58 | **16.94** | **12.77** |
| $\rho(a_2,y)$ | **5.81** | 19.35 | 29.34 |
| Regla $d(y)$ | $a_2$ | $a_1$ | $a_1$ |

$$RB(d)=5.81(0.403)+16.94(0.186)+12.77(0.411)=10.74\text{ soles}$$

> [!note] La columna $y_2$ estaba mal transcrita. La tabla se recalculó y reproduce el riesgo 10.74 de la práctica.

### 4. Desgaste de máquinas (examen)

![foto 4](fotos-revisados/12-260615-WA0107.jpg)

**Estados:** $\theta$ = desgaste alto, medio o bajo. **Observación:** antigüedad menor de 5 años ($y_1$), de 5 a 10 ($y_2$), más de 10 ($y_3$). **Acciones:** $a_1$ = no hacer mantenimiento, $a_2$ = hacerlo.

**Dist. a priori:** 0.40, 0.35, 0.25

**a. Dist. posterior.** Para $y_1$: conjuntas $0.15(0.40)=0.06$, $0.30(0.35)=0.105$, $0.45(0.25)=0.1125$; suman $f(y_1)=0.2775$.

| $f(\theta\mid y)$ | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| Alto | 0.2162 | 0.4088 | 0.5263 |
| Medio | 0.3784 | 0.4088 | 0.2763 |
| Bajo | 0.4054 | 0.1825 | 0.1974 |

**Pérdidas esperadas posteriores**

| | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $\rho(a_1,y)$ | **5.892** | 8.993 | 9.829 |
| $\rho(a_2,y)$ | 6.216 | **4.686** | **4.658** |
| Regla $d(y)$ | $a_1$ | $a_2$ | $a_2$ |

> [!note] ✅ Puntaje completo (3.0 de 3.0).

### 5. Desgaste de máquinas: riesgo de Bayes

![foto 5](fotos-revisados/11-260615-WA0106.jpg)

**b.** Distribución marginal: $f(y)=(0.2775,\;0.3425,\;0.38)$

$$RB(d)=5.892(0.2775)+4.686(0.3425)+4.658(0.38)=5.01\text{ soles}$$

> [!note] ✅ Puntaje completo (2.0 de 2.0).

### 6. Problema con tres estados (examen)

![foto 6](fotos-revisados/02-261203-WA0267.jpg)

**Estados:** $\theta_1$ óptimo, $\theta_2$ degradado, $\theta_3$ crítico. **Observación:** $y_1$ normal, $y_2$ restringido, $y_3$ bloqueado. **Acciones:** $a_1$ implementar, $a_2$ no implementar.

| $\rho(a,y)$ | $y_1$ | $y_2$ | $y_3$ |
|---|---|---|---|
| $a_1$ | **9** | **10.5** | **10.5** |
| $a_2$ | 16 | 23 | 31 |
| Regla $d(y)$ | $a_1$ | $a_1$ | $a_1$ |

$$RB(d)=9.9\text{ soles}$$

> [!note] No verificado: el enunciado no está en el material.

### 7. Clasificación de pacientes: parámetro continuo

![foto 7](fotos-revisados/08-260615-WA0099.jpg)

**Variable:** $y$: lectura del dispositivo de filtración glomerular; $\theta$: valor verdadero. **Dominio:** $y,\theta\in\mathbb{R}$

**Dist. fundamental:** $y\mid\theta\sim N(\theta,25)$. **Dist. a priori:** $\theta\sim N(60,100)$

**Estados:** crítica ($\theta<40$), moderada ($40\le\theta<50$), inicial ($\theta\ge50$).

**Dist. posterior** con $y=40$: $\theta\mid y\sim N(44,\,20)$

**Pérdidas esperadas posteriores:** cada una es la suma de las pérdidas por la probabilidad de cada tramo.

| Clasificar como | $\rho(a,y=40)$ |
|---|---|
| Crítica | 0.9942 |
| **Moderada** | **0.5508** |
| Inicial | 1.2812 |

Se clasifica como **moderada**.

> [!note] ✅ Las tres pérdidas y la decisión coinciden con el recálculo (3.5 de 4.0). ❌ En la parte superior de la misma foto, el intervalo de la pregunta 1c está mal.

## Estimación puntual e intervalos

### 8. Ejemplo 20: incendios semanales

> [!note] Resuelto en la revisión con los datos de la diapositiva y el código R.

**Variable:** $y$: número de incendios por semana, $\underline{y}=(y_1,\dots,y_{10})$, $\sum y_i=4$. **Dominio:** $y\in\{0,1,2,\dots\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Poisson}(\theta)$. **Dist. a priori:** $\theta\sim\text{Gamma}(2,1)$

**Dist. posterior:** $\theta\mid\underline{y}\sim\text{Gamma}(6,11)$

| Función pérdida | Estimador |
|---|---|
| Cuadrática (media) | 0.5455 |
| Valor absoluto (mediana) | 0.5155 |
| 0-1 (moda) | 0.4545 |

**Intervalos del 98 %:** central (0.162, 1.192); de máxima densidad posterior (0.126, 1.117).

### 9. Calidad con priori gamma inversa (examen)

![foto 9](fotos-revisados/07-260615-WA0098.jpg)

**Variable:** $y$: medida de calidad, $\underline{y}=(1.31,\,2.16,\,1.82,\,3.21,\,2.81)$. **Dominio:** $y>0$

**Dist. fundamental:** $f(y\mid\theta)=\dfrac{y}{\theta}\exp\left\{-\dfrac{y^2}{2\theta}\right\}$

**F.V.:** $L(\theta\mid\underline{y})\propto\theta^{-n}\exp\left\{-\dfrac{\sum y_i^2}{2\theta}\right\}$

**Dist. a priori:** $\theta\sim\text{GI}(\alpha,\beta)$ con media 3 y varianza 9:

$$\frac{\beta}{\alpha-1}=3,\qquad\frac{\beta^2}{(\alpha-1)^2(\alpha-2)}=9\quad\Rightarrow\quad\alpha=3,\;\beta=6$$

**a. Dist. posterior:** $\theta\mid\underline{y}\sim\text{GI}\left(\alpha+n,\;\beta+\frac{\sum y_i^2}{2}\right)=\text{GI}(8,\;19.947)$

**b.** Valor absoluto (mediana): 2.601. Función 0-1 (moda): $\dfrac{19.947}{9}=2.216$

**c.** Intervalo de máxima densidad posterior del 90 %: (1.266, 4.411)

> [!note] ✅ Las partes a y b de este examen tienen puntaje completo. ❌ La parte c (en la página siguiente) está mal: dio (0.036, 0.074), tachado por el corrector. El intervalo de arriba se calculó en la revisión.

### 10. Tiempo de respuesta de un microservicio (práctica 4, ejercicio 15)

![foto 10](fotos-revisados/05-261210-WA0003.jpg)

**Variable:** $y$: tiempo de respuesta (segundos), $n=5$, $\sum y_i^2=28.50$. **Dominio:** $y>0$

**Dist. fundamental:** $f(y\mid\theta)=\sqrt{\dfrac{2}{\pi\theta}}\exp\left\{-\dfrac{y^2}{2\theta}\right\}$

**F.V.:** $L(\theta\mid\underline{y})\propto\theta^{-n/2}\exp\left\{-\dfrac{\sum y_i^2}{2\theta}\right\}$

**Dist. a priori:** $\theta\sim\text{GI}(\alpha,\beta)$ con media 4 y moda 2, así que $\alpha=3$, $\beta=8$.

**a. Dist. posterior:** $\theta\mid\underline{y}\sim\text{GI}\left(\alpha+\frac n2,\;\beta+\frac{\sum y_i^2}{2}\right)=\text{GI}(5.5,\;22.2514)$

**b.** Media 4.945, mediana 4.304, moda 3.423.

**c.** Intervalo central del 90 %: (2.262, 9.728). Máxima densidad posterior: (1.743, 8.171).

**d.** $H_0:\theta\le2$ contra $H_1:2<\theta\le4$. Odds posterior 18.24, factor de Bayes 9.90: evidencia moderada a favor de $H_1$.

> [!note] La transcripción tenía $\beta_n=\beta+\sum y_i^2$ (falta dividir entre 2) y $\beta_5=27.25$. La práctica y el cálculo dan 22.25.

### 11. Función pérdida lineal (práctica 4, ejercicio 8)

![foto 11](fotos-revisados/09-260615-WA0100.jpg)

$$L(\theta,a)=\begin{cases}k_0(\theta-a)&\theta\ge a\\k_1(a-\theta)&\theta<a\end{cases}$$

**Pérdida esperada posterior**

$$\rho(a,y)=\int_{-\infty}^{a}k_1(a-\theta)f(\theta\mid y)\,d\theta+\int_a^{\infty}k_0(\theta-a)f(\theta\mid y)\,d\theta$$

**Derivar e igualar a cero**

$$k_1F_{\theta\mid y}(a)=k_0\left(1-F_{\theta\mid y}(a)\right)$$

$$\boxed{\hat\theta=F_{\theta\mid y}^{-1}\left(\frac{k_0}{k_0+k_1}\right)}$$

Es un cuantil de la posterior. Con $k_0=k_1$ sale la mediana.

> [!note] ✅ Puntaje completo (3.0 de 3.0). ❌ **Ojo:** el modelo de regresión de la parte superior de esta foto (pregunta 4) tiene 0 puntos; no lo uses.

## Pruebas de hipótesis

### 12. Odds y factor de Bayes

![foto 12](fotos-revisados/03-261203-WA0268.jpg)

$$H_0:\theta\in\Omega_0,\qquad H_1:\theta\in\Omega_1$$

| | A favor de $H_0$ | A favor de $H_1$ | Odds |
|---|---|---|---|
| A priori | $\pi_0$ | $\pi_1$ | $\pi_1/\pi_0$ |
| Posterior | $\alpha_0$ | $\alpha_1$ | $\alpha_1/\alpha_0$ |

$$\boxed{B=\frac{\text{odds posterior}}{\text{odds a priori}}}$$

| Factor de Bayes | Evidencia a favor de $H_1$ |
|---|---|
| Más de 100 | Extrema |
| 30 a 100 | Muy fuerte |
| 10 a 30 | Fuerte |
| 3 a 10 | Moderada |
| 1 a 3 | Débil |

Por debajo de 1 la evidencia favorece a $H_0$, con la escala invertida (0.3, 0.1, 0.03, 0.01).

**Ejemplo 20: ¿el número medio de incendios es menor que 1?** $H_0:\theta\ge1$, $H_1:\theta<1$

Odds a priori 0.359, odds posterior 25.65, $B=71.43$: evidencia **muy fuerte** a favor de $H_1$.

### 13. Lubricante: hipótesis y estimador (examen)

![foto 13](fotos-revisados/10-260615-WA0101.jpg)

**Variable:** $y$ = 1 si el vehículo rinde por encima del promedio, 0 si no. $n=20$, $\sum y_i=12$. **Dominio:** $y\in\{0,1\}$

**Dist. fundamental:** $y\mid\theta\sim\text{Bernoulli}(\theta)$

**Dist. a priori:** Beta con media $\frac13$ y moda $\frac4{13}$:

$$\frac{\alpha}{\alpha+\beta}=\frac13,\qquad\frac{\alpha-1}{\alpha+\beta-2}=\frac4{13}\quad\Rightarrow\quad\alpha=5,\;\beta=10$$

**Dist. posterior:** $\theta\mid\underline{y}\sim\text{Beta}(17,18)$

**a.** $H_0:\theta\le0.45$, $H_1:\theta>0.45$

Odds a priori 0.201, odds posterior 1.958, $B=9.75$: evidencia moderada a favor de $H_1$.

> [!note] ❌ **La parte a de la foto está mal resuelta** (calificada con 1.0 de 3.0): los odds y el B = 208.8 aparecen tachados. Los valores de arriba son los recalculados. La parte b tiene puntaje completo.

**b.** Con $L(\theta,a)=\theta^{-4}+a(a-2\theta)\theta^{-6}$, derivando la pérdida esperada:

$$\hat\theta=\frac{E[\theta^{-5}\mid\underline{y}]}{E[\theta^{-6}\mid\underline{y}]}=\frac{11}{29}=0.3793$$

## Ejercicios con modelo normal

### 14. Bolsas de arroz (práctica 4, ejercicio 14)

![foto 14](fotos-revisados/04-261203-WA0150.jpg)

**Variable:** $y$: peso de una bolsa de arroz (gramos), $\underline{y}=(y_1,\dots,y_{10})$. **Dominio:** $y>0$ (se modela con una normal)

**Dist. fundamental:** $y\mid\theta\sim N(\theta,10^2)$. **Dist. a priori:** $\theta\sim N(1000,10^2)$

**a. Dist. posterior:** $\theta\mid\underline{y}\sim N(1006.18,\;9.09)$

**b.** $\Pr(\theta<1008\mid\underline{y})=0.7268$

**c.** $\tilde y=\sum_{i=1}^5\tilde y_i$. **Dist. predictiva posterior:** $N(5\mu_{10},\;25\tau_{10}^2+5(100))$

$$\Pr\left(\tfrac15\tilde y>1005\right)=\Pr(\tilde y>5025\mid\underline{y})=0.5867$$

### 15. Longitud de tornillos

![foto 15](fotos-revisados/06-261210-WA0015.jpg)

**Variable:** $y$: longitud de un tornillo (cm), $\underline{y}=(y_1,\dots,y_{12})$. **Dominio:** $y>0$

**Dist. fundamental:** $y\mid\sigma^2\sim N(5,\sigma^2)$ (media conocida)

**Dist. a priori:** $\sigma^2\sim\chi^2\text{-inv}(2,\;0.065)$

**a. Dist. posterior:** $\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}(14,\;0.009464)$, con $\Pr(\sigma^2\le0.1^2\mid\underline{y})=0.5070$

**b. Dist. predictiva posterior:** $\tilde y\mid\underline{y}\sim t_{14}(5,\;0.009464)$, con $\Pr(\tilde y>5.05\mid\underline{y})=0.3076$
