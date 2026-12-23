# Teoría complementaria

## La secuencia para resolver

### 0. Cómo se conecta todo el capítulo

![Mapa del capítulo: la posterior y la pérdida llevan a decisión, estimación e hipótesis; los intervalos describen la posterior](diagramas/mapa.svg)

**La idea que une el capítulo:** casi todo es elegir la `a` con menor pérdida esperada posterior. Lo que cambia es **qué es `a`**.

**Un solo ejemplo, las cuatro respuestas** (Ejemplo 20, incendios: $\po{\theta\mid\y\sim G(6,11)}$)

| Pregunta | Qué es $a$ | Respuesta |
|---|---|---|
| ¿Cuántos incendios por semana, en un número? | un valor de θ | media 0.5455, mediana 0.5155 o moda 0.4545 |
| ¿Entre qué valores está? | no se elige | HPD del 98 %: (0.126, 1.117) |
| ¿Es menor que 1? | $H_1:\theta<1$ o $H_0:\theta\ge1$ | $\alpha_1=0.962$: se elige $H_1$ |
| ¿Cuánto ayudaron los datos? | no se elige | $B=71.43$ |

### 0. La inferencia parte de la posterior

[[f Fundamental]] → [[v F.V.]] × [[a A priori]] → [[p Posterior]] → [[n Pérdida o hipótesis]] → [[n Decisión]]

| Paso | Qué se hace aquí |
|---|---|
| [[f 1. Variable y fundamental]] | qué se observa y con qué distribución |
| [[v 2. Verosimilitud]] | lo que tiene θ, multiplicado sobre la muestra |
| [[a 3. A priori]] | la que dan, o la que se arma con media, moda o varianza |
| [[p 4. Posterior]] | priori × verosimilitud, y reconocer el núcleo |
| [[n 5. Inferencia]] | estimar, dar un intervalo, probar una hipótesis o decidir |

### 0. Qué piden y con qué se responde

| Si piden | Se calcula |
|---|---|
| «pérdidas esperadas», «regla de Bayes» | $\rho(a,y)$ para cada acción y se elige la menor |
| «riesgo de Bayes» | $\rho$ de la acción elegida, promediada con $f(y)$ |
| «estimar» con una pérdida | media, mediana o moda posterior; si la pérdida es otra, derivar |
| «intervalo de credibilidad central» | los cuantiles de las dos colas |
| «máxima densidad posterior» | `hpd` |
| «se puede afirmar que…» | odds a priori, odds posterior y factor de Bayes |

> [!note] Tabla de **resumen para estudiar**. En el examen no se puede dar por sabida: solo valen las diapositivas, el código del profesor y las distribuciones de Gelman; lo demás se deduce.

## Decisión, intervalos e hipótesis explicados

### 0. Teoría de decisión

[[n Estados θ]] → [[f Observación y]] → [[p Posterior de cada estado]] → [[n Pérdida de cada acción]] → [[n Regla d(y)]]

**Qué queremos:** elegir una acción sin saber cuál es el estado verdadero.

- La **pérdida** $L(\theta,a)$ dice cuánto cuesta hacer $a$ si la verdad es $\theta$.
- Como $\theta$ no se conoce, se promedia con lo que se sabe de él después de ver el dato:

$$\rho(a,y)=\int_\Theta L(\theta,a)\,\po{f(\theta\mid y)}\,d\theta$$

- La **regla de Bayes** $d(y)$ toma, para cada $y$ posible, la acción de menor $\rho$.
- El **riesgo de Bayes** dice cuánto cuesta en promedio usar esa regla, antes de saber qué dato saldrá:

$$RB(d)=\int_y\rho(d(y),y)\,\pr{f(y)}\,dy$$

Con estados u observaciones discretos, las integrales son sumas.

**No confundir:** $\rho(d(y),y)$ es el costo esperado con **el dato que ya salió**; $RB(d)$ promedia ese costo sobre **todos** los datos posibles. En la pregunta 5 de la práctica la hoja llama riesgo de Bayes al primero (77.8); con la definición de la diapositiva sale 18.75.

### 0. La regla de decisión y el riesgo de Bayes

[[f cada y posible]] → [[p posterior]] → [[n acción de menor ρ]] → [[n regla d(y)]] → [[r riesgo de Bayes]]

Una **regla de decisión** $d$ dice, **antes de ver el dato**, qué acción se tomará para cada valor que pueda salir: es una función $y\mapsto a$. En el Ejemplo 18 hay 4 reacciones y 2 acciones, así que existen $2^4=16$ reglas.

:::paso n Por qué la regla de Bayes es la mejor
? Encontrar la regla $d$ con menor riesgo. La diapositiva solo da el resultado: se deduce.
+ El riesgo de una regla cualquiera
$$RB(d)=\sum_y\rho(d(y),y)\,\pr{f(y)}$$
+ Cada sumando depende **solo** de la acción que se elige para ese $y$, y su peso $f(y)$ no es negativo.
+ Entonces la suma es mínima si cada sumando es mínimo: se decide $y$ por $y$
$$d_B(y)=\arg\min_a\;\rho(a,y)$$
+ Queda: ninguna otra estrategia tiene menor costo esperado, como dice la diapositiva
$$\boxed{RB(d_B)\le RB(d)\quad\text{para toda regla }d}$$
:::

**Con los números del Ejemplo 18**

| Regla (insignificante, suave, moderada, fuerte) | $RB$ en soles |
|---|---|
| Vacunar a todos | $8(0.6)=4.80$ |
| No vacunar a nadie | $20(0.4)=8.00$ |
| Vacunar solo si es fuerte | $4.75$ |
| **Bayes:** vacunar si es moderada o fuerte | **3.76** |

**Cuando y es continua (Ejemplo 19)**

En clase se decidió solo para $y=4$. La regla completa sale repitiendo el cálculo con un $y$ cualquiera (añadido en la revisión).

:::paso n La regla para cualquier y
? $d(y)$ para todo $y>0$, con la posterior $\theta\mid y\sim U(0,y)$.
+ Si $y\le1$, todo θ posible es de tipo A: no hay pérdida al decir A.
+ Si $1<y\le2$, solo hay tipos A y B, con probabilidades $1/y$ y $(y-1)/y$
$$\rho(a_1)=\frac{y-1}{y},\qquad\rho(a_2)=\frac{2}{y},\qquad\rho(a_3)=\frac{y+3}{y}$$
+ Como $y-1<2$, gana A.
+ Si $y>2$, las probabilidades son $1/y$, $1/y$ y $(y-2)/y$
$$\rho(a_1)=\frac{2y-3}{y},\qquad\rho(a_2)=1,\qquad\rho(a_3)=\frac{5}{y}$$
+ A gana a B mientras $2y-3<y$, o sea $y<3$ (y ahí también gana a C, porque $2y-3<5$).
+ B gana a C mientras $1<5/y$, o sea $y<5$. Desde ahí gana C.
+ Queda (en $y=3$ y $y=5$ hay empate)
$$\boxed{d(y)=\begin{cases}\text{tipo A}&y\le3\\\text{tipo B}&3<y\le5\\\text{tipo C}&y>5\end{cases}}$$
:::

Con $y=4$ da tipo B, igual que en clase.

### 0. Estimar es decidir con infinitas acciones

Estimación puntual no es un tema aparte: es **teoría de decisión** cuando las acciones son todos los valores que puede tomar θ.

| | Decisión (Ejemplo 18) | Estimación (Ejemplo 20) |
|---|---|---|
| Estados θ | inmune, vulnerable | cualquier $\theta>0$ |
| Acciones | vacunar, no vacunar | cualquier número $a>0$ |
| Pérdida | una tabla | una función $L(\theta,a)$ |
| Pérdida esperada | una **suma** | una **integral** |
| Cómo se elige | comparar las columnas | **derivar** e igualar a 0 |
| Resultado | regla $d(y)$ | estimador $\hat\theta(y)$ |

![Diagrama: la pérdida esperada ρ(a) del Ejemplo 20 con cada función de pérdida y su punto mínimo](diagramas/rho.svg)

Cada curva es $\rho(a)$ con la **misma** posterior $G(6,11)$. Cambia la pérdida, cambia dónde está el fondo de la curva, y ese punto es el estimador.

### 0. Las tres pérdidas y su estimador

![Diagrama: las tres funciones de pérdida según el error](diagramas/perdidas.svg)

- La **cuadrática** castiga mucho los errores grandes: por eso el estimador es la **media**, que se deja arrastrar por la cola.
- La de **valor absoluto** castiga en proporción al error: el estimador es la **mediana**.
- La **0-1** solo pregunta si se acertó: el estimador es el valor más probable, la **moda**.

![Diagrama: moda, mediana y media de la posterior del Ejemplo 20](diagramas/estimadores.svg)

En una posterior con un solo pico y cola a la derecha, como las Gamma del capítulo, quedan en ese orden: moda < mediana < media. Si la posterior es simétrica (normal), las tres coinciden. Las demostraciones están en los apuntes, más abajo.

### 0. Intervalo central y de máxima densidad

![Diagrama: intervalo central y de máxima densidad del 98 % del Ejemplo 20](diagramas/intervalos.svg)

Los dos encierran 98 % de probabilidad. El central es fácil de calcular (dos cuantiles). El **HPD** toma los valores más densos: con una posterior asimétrica se corre hacia la moda y sale **más corto**. Con una posterior simétrica de un solo pico (normal) los dos coinciden. Si la densidad solo baja (o solo sube), el HPD empieza (o termina) en el extremo.

### 0. Probar una hipótesis también es decidir

Hay dos acciones: quedarse con $H_0$ o con $H_1$. Sea $k_0$ el costo de elegir $H_1$ cuando era cierta $H_0$, y $k_1$ el de elegir $H_0$ cuando era cierta $H_1$. Acertar no cuesta.

:::paso n De la pérdida a la regla
? Saber cuándo conviene elegir $H_1$. (No está en las diapositivas: se deduce de la pérdida esperada.)
+ Solo cuesta equivocarse, así que en cada acción sobrevive un término
$$\rho(\text{elegir }H_0)=k_1\,\alpha_1,\qquad\rho(\text{elegir }H_1)=k_0\,\alpha_0$$
+ Se elige $H_1$ si cuesta menos
$$k_0\alpha_0<k_1\alpha_1\iff\frac{\alpha_1}{\alpha_0}>\frac{k_0}{k_1}$$
+ Con pérdida 0-1 ($k_0=k_1$) queda la regla de la diapositiva: gana la de mayor probabilidad posterior
$$\boxed{\text{elegir }H_1\iff\alpha_1>\alpha_0}$$
:::

Si equivocarse hacia un lado cuesta más, ya no basta con ser más probable: con $k_0=4k_1$ se exige $\alpha_1/\alpha_0>4$.

### 0. Odds y factor de Bayes

![Diagrama: probabilidad de θ menor que 1 antes y después de los datos](diagramas/hipotesis.svg)

- Los **odds posterior** $\alpha_1/\alpha_0$ responden **qué hipótesis es más probable ahora**.
- El **factor de Bayes** responde **cuánto cambiaron los datos** esa relación:

$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}\qquad\Longleftrightarrow\qquad\text{odds posterior}=B\times\text{odds a priori}$$

No son lo mismo. En la práctica hay casos donde apuntan distinto:

| Caso | Odds posterior | $B$ | Lectura |
|---|---|---|---|
| Pregunta 18 | 1.0065 | 3144 | casi empate, aunque los datos cambiaron muchísimo la creencia |
| Pregunta 19 | 1.18 | 0.064 | $H_1$ apenas gana, aunque los datos favorecen a $H_0$ |
| Pregunta 21 | 73.6 | 0.013 | $H_1$ muy probable, aunque los datos la debilitaron |

Se **elige** la hipótesis con mayor probabilidad posterior; $B$ se usa para decir cuánta evidencia aportaron los datos.

**Si las hipótesis no cubren todo** (preguntas 15 y 17: $H_1$ es un tramo), $\alpha_0+\alpha_1<1$: hay que calcular cada una por separado, sin usar $1-\alpha_1$. Los odds dicen cuál de las **dos** es mejor, no que sea lo más probable: en la pregunta 15 gana $H_1$ con 0.41, pero lo que queda fuera ($\theta>4$) tiene 0.57.
