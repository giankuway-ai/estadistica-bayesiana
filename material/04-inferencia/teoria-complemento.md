# Teoría complementaria

## La secuencia para resolver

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

### 0. La regla de decisión y el riesgo de Bayes

[[f cada y posible]] → [[p posterior]] → [[n acción de menor ρ]] → [[n regla d(y)]] → [[r riesgo de Bayes]]

Una **regla de decisión** $d$ dice, **antes de ver el dato**, qué acción se tomará para cada valor que pueda salir: es una función $y\mapsto a$. En el Ejemplo 18 hay 4 reacciones y 2 acciones, así que existen $2^4=16$ reglas.

:::paso n Por qué la regla de Bayes es la mejor
? Encontrar la regla $d$ con menor riesgo.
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
+ Si $y\le1$, todo θ es de tipo A: no hay pérdida al decir A.
+ Si $1<y\le2$, solo hay tipos A y B, con probabilidades $1/y$ y $(y-1)/y$
$$\rho(a_1)=\frac{y-1}{y},\qquad\rho(a_2)=\frac{2}{y},\qquad\rho(a_3)=\frac{y+3}{y}$$
+ Como $y-1<2$, gana A.
+ Si $y>2$, las probabilidades son $1/y$, $1/y$ y $(y-2)/y$
$$\rho(a_1)=\frac{2y-3}{y},\qquad\rho(a_2)=1,\qquad\rho(a_3)=\frac{5}{y}$$
+ A gana a B mientras $2y-3<y$, o sea $y<3$. B gana a C mientras $1<5/y$, o sea $y<5$.
+ Queda (en $y=3$ y $y=5$ hay empate)
$$\boxed{d(y)=\begin{cases}\text{tipo A}&y\le3\\\text{tipo B}&3<y\le5\\\text{tipo C}&y>5\end{cases}}$$
:::

Con $y=4$ da tipo B, igual que en clase.

### 0. Las tres pérdidas y su estimador

![Diagrama: las tres funciones de pérdida según el error](diagramas/perdidas.svg)

- La **cuadrática** castiga mucho los errores grandes: por eso el estimador es la **media**, que se deja arrastrar por la cola.
- La de **valor absoluto** castiga en proporción al error: el estimador es la **mediana**.
- La **0-1** solo pregunta si se acertó: el estimador es el valor más probable, la **moda**.

![Diagrama: moda, mediana y media de la posterior del Ejemplo 20](diagramas/estimadores.svg)

En una posterior con cola a la derecha quedan en ese orden: moda < mediana < media. Si la posterior es simétrica (normal), las tres coinciden. Las demostraciones están en los apuntes, más abajo.

### 0. Intervalo central y de máxima densidad

![Diagrama: intervalo central y de máxima densidad del 98 % del Ejemplo 20](diagramas/intervalos.svg)

Los dos encierran 98 % de probabilidad. El central es fácil de calcular (dos cuantiles). El **HPD** toma los valores más densos: con una posterior asimétrica se corre hacia la moda y sale **más corto**. Si la densidad solo baja (o solo sube), el HPD empieza (o termina) en el extremo.

### 0. Odds y factor de Bayes

![Diagrama: probabilidad de θ menor que 1 antes y después de los datos](diagramas/hipotesis.svg)

- Los **odds posterior** $\alpha_1/\alpha_0$ responden **qué hipótesis es más probable ahora**.
- El **factor de Bayes** responde **cuánto cambiaron los datos** esa relación:

$$B=\frac{\alpha_1/\alpha_0}{\pi_1/\pi_0}\qquad\Longleftrightarrow\qquad\text{odds posterior}=B\times\text{odds a priori}$$

No son lo mismo. En la práctica hay casos donde apuntan distinto:

| Caso | Odds posterior | $B$ | Lectura |
|---|---|---|---|
| Pregunta 18 | 1.0065 | 3144 | casi empate, aunque los datos cambiaron muchísimo la creencia |
| Pregunta 21 | 73.6 | 0.013 | $H_1$ muy probable, aunque los datos la debilitaron |

Se **elige** la hipótesis con mayor probabilidad posterior; $B$ se usa para decir cuánta evidencia aportaron los datos.
