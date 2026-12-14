# Teoría complementaria

## La secuencia para resolver

### 0. Cómo se conecta todo el capítulo

![Mapa del capítulo: se escribe la posterior y, según si es una distribución conocida o no, se calculan integrales, Monte Carlo o muestreo de rechazo](diagramas/mapa.svg)

**La idea que une el capítulo:** la posterior siempre es priori × verosimilitud. Lo que cambia es **cómo se sacan números de ella**.

| Situación | Qué se usa |
|---|---|
| parámetro entero (N) | sumas con un `for` |
| continuo, sin forma conocida | `integrate`, `uniroot`, `optimize` |
| se sabe simular de la posterior | Monte Carlo |
| no se sabe simular de ella | muestreo de rechazo y luego Monte Carlo |

*Resumen para estudiar; en el examen no se puede dar por sabido.*

### 0. Las etapas, ahora con la constante

[[f Fundamental]] → [[v F.V.]] × [[a A priori]] → [[p Posterior con k]] → [[n Resúmenes]]

Hasta el capítulo 5 la priori casi siempre era conjugada: el núcleo se reconocía y la constante salía de la tabla. Aquí no, así que aparece un paso nuevo: **calcular k**.

$$\po{f(\theta\mid\y)=k\,f(\y\mid\theta)\,f(\theta)}$$

| | θ discreto | θ continuo |
|---|---|---|
| constante | $k=1/\sum f(\underline y\mid\theta)f(\theta)$ | $k=1/\int f(\underline y\mid\theta)f(\theta)\,d\theta$ |

En el núcleo se puede tachar **todo lo que no tenga θ**: k se encarga. Por eso dos personas pueden obtener constantes distintas y la misma posterior.

### 0. Resumir una posterior sin fórmula

| Se pide | En R |
|---|---|
| media, varianza | `integrate` de $\theta f$ y $\theta^2 f$ |
| mediana, cuantiles, intervalo central | `uniroot` sobre la acumulada menos q |
| moda | `optimize` con `maximum = TRUE` |
| máxima densidad (HPD) | `hpd` con una función cuantil hecha con `uniroot` |
| otra pérdida | derivar $\rho(a)$, o probar muchos valores de a y quedarse con el menor |

Tres cuidados: el límite «infinito» de un `for` tiene que ser suficientemente grande; los factoriales se desbordan a partir de 171; y hay que leer si un parámetro es **escala** o **tasa** (escala inversa).

## Simulación explicada

### 0. Método de Monte Carlo

[[p Posterior]] → [[r Simular θ]] → [[n Promediar h(θ)]]

Lo que se quiere es una integral:

$$E[h(\theta)\mid\y]=\int_\Theta h(\theta)\,\po{f(\theta\mid\y)}\,d\theta$$

Si se simulan $\theta^{(1)},\dots,\theta^{(m)}$ de la posterior, el promedio de $h(\theta^{(j)})$ se acerca a esa integral cuando m crece.

$$\bar h=\frac1m\sum_{j=1}^m h(\theta^{(j)})$$

**El error estándar** dice cuánto puede moverse $\bar h$ de una simulación a otra. Se deduce de que las $m$ simulaciones son independientes:

$$Var(\bar h)=\frac{Var\big(h(\theta)\big)}{m}$$

y se estima con la varianza muestral, $EE_h=\sqrt{\dfrac{1}{m(m-1)}\sum(h(\theta^{(j)})-\bar h)^2}$. En R: `sqrt(var(h)/m)`. Para tener la mitad del error hacen falta **cuatro veces** más simulaciones.

### 0. Muestreo de rechazo

Sirve cuando no hay una función de R que simule la posterior. Se simula de una distribución fácil, $g$, y se descarta una parte.

1. Elegir $g$ y $m$ con $f(\theta\mid\underline y)<m\,g(\theta)$ en todo θ.
2. Simular $\theta^{(j)}\sim g$ y $u\sim\mathcal U(0,1)$.
3. Calcular $R=f(\theta^{(j)}\mid\underline y)\,/\,m\,g(\theta^{(j)})$.
4. Aceptar $\theta^{(j)}$ si $u<R$.

![Muestreo de rechazo del Ejemplo 25: la envolvente con m igual a 2 cubre la posterior y con m igual a 1 no](diagramas/rechazo.svg)

**Por qué funciona** (no está en las diapositivas: se deduce). Dado θ, se acepta con probabilidad R. Entonces:

$$\Pr(\text{aceptar})=\int g(\theta)\,\frac{f(\theta\mid\y)}{m\,g(\theta)}\,d\theta=\frac1m$$

y la densidad de los que quedan es

$$\frac{g(\theta)\,\dfrac{f(\theta\mid\y)}{m\,g(\theta)}}{1/m}=f(\theta\mid\y)$$

**Qué sale de ahí:**

- se acepta cerca de $1/m$ de los valores: conviene la **m más pequeña** que cubra;
- $m$ se halla con el máximo de $f/g$;
- si $m\,g$ no cubre la posterior, los aceptados **no** siguen la posterior y el resultado queda sesgado sin que R avise.
