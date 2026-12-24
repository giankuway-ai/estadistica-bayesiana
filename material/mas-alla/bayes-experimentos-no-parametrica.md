# Experimentos, pruebas A/B y no paramétrica con Bayes, en papers

Tres temas donde la estadística bayesiana responde preguntas que ya conoces de otros cursos. **Solo papers**, revisados en diciembre de 2026. Los papers sobre IA están en [Bayes e inteligencia artificial](bayes-e-ia.md).

<picture>
<source media="(max-width: 600px)" srcset="../../assets/bayes-metodos-celular.svg">
<img src="../../assets/bayes-metodos.svg" width="100%" alt="Línea de tiempo de 1956 a 2026 con tres líneas: diseñar experimentos, pruebas A/B, y cruces entre no paramétrica y estadística bayesiana">
</picture>

**Cómo leerlo:** cada fila es un tema y avanza de izquierda a derecha. **◇** marca un paper de apoyo, que no propone un método bayesiano. **Preprint** significa que no encontramos una versión revisada por pares. Todos los símbolos: [Cómo leer](../00-curso/como-leer.md).

**Para estudiar con libros:** diseño y pruebas A/B son los temas 8.1 a 8.13 del [mapa](README.md); no paramétrica, del 9.1 al 9.11.

## 1. Diseñar experimentos

La idea es del capítulo 4: **diseñar es decidir**. Antes de tener datos, se elige el experimento del que se espera aprender más.

| Año | Paper | Qué aportó |
|---|---|---|
| 1956 | Lindley, [*On a Measure of the Information Provided by an Experiment*](https://doi.org/10.1214/aoms/1177728069) | mide cuánta información se espera de un experimento |
| 1995 | Chaloner y Verdinelli, [*Bayesian Experimental Design: A Review*](https://doi.org/10.1214/ss/1177009939) | reúne los criterios de diseño bajo la teoría de decisión |
| 2021 | Foster y otros, [arXiv 2103.02438](https://arxiv.org/abs/2103.02438) | una red entrenada antes elige la siguiente medición en milisegundos |
| 2024 | Rainforth y otros, [*Modern Bayesian Experimental Design*](https://doi.org/10.1214/23-sts915) | **el mejor para empezar:** repasa los avances recientes |
| 2026 | Kerrigan y otros, [arXiv 2611.06633](https://arxiv.org/abs/2611.06633) (preprint) | TestBED: programa libre para diseñar y comparar métodos |
| 2026 | ◇ Branchini y Pérez-Vieites, [arXiv 2612.14449](https://arxiv.org/abs/2612.14449) (taller de NeurIPS) | detecta si el proceso cambió en medio de una serie de experimentos |

**Para verlo en práctica:** [Diseño de experimentos con enfoque bayesiano](diseno-de-experimentos.md), con cuatro casos en R.

## 2. Pruebas A/B

Una prueba A/B es un experimento al azar con dos grupos. Si se mide quién compra y quién no, es la **beta con binomial del capítulo 2**, una vez por versión.

| Año | Paper | Qué aportó |
|---|---|---|
| 2010 | Scott, [*A modern Bayesian look at the multi-armed bandit*](https://doi.org/10.1002/asmb.874) | reparte más visitas a la versión que va ganando |
| 2016 | Deng y otros, [arXiv 1602.05549](https://arxiv.org/abs/1602.05549) | se puede mirar antes de terminar, **si** la regla para parar es adecuada |
| 2017 | De Heide y Grünwald, [arXiv 1708.08278](https://arxiv.org/abs/1708.08278) | **advertencia:** con prioris por defecto, esa protección puede fallar |
| 2020 | Azevedo y otros, [*A/B Testing with Fat Tails*](https://doi.org/10.1086/710607) | cuándo conviene hacer muchas pruebas chicas en vez de pocas grandes |
| 2025 | Zaidi y otros, [arXiv 2511.06320](https://arxiv.org/abs/2511.06320) | con datos de Instagram, usa la predictiva para decidir a medio camino |
| 2026 | Mudd y otros, [arXiv 2603.12867](https://arxiv.org/abs/2603.12867) (preprint) | las versiones ganadoras parecen mejores de lo que son; en Meta lo corrigen con Bayes empírico |
| 2026 | Schultzberg y Frånberg, [arXiv 2608.12949](https://arxiv.org/abs/2608.12949) (preprint) | **el mejor para empezar:** ordena los métodos según la garantía que dan contra el error |

### Ejemplo: ¿B es mejor que A?

Datos inventados: compran 120 de 1000 con A y 145 de 1000 con B. Priori $Beta(1,1)$ para cada versión.

```r
set.seed(1)
yA <- 120; nA <- 1000; yB <- 145; nB <- 1000
tA <- rbeta(100000, 1 + yA, 1 + nA - yA)
tB <- rbeta(100000, 1 + yB, 1 + nB - yB)
round(mean(tB > tA), 2)                        # P(B mejor que A)
#> 0.95
round(quantile(tB - tA, c(0.025, 0.975)), 3)   # cuánto mejor
#> -0.005 0.055
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
import numpy as np
rng = np.random.default_rng(1)
yA, nA, yB, nB = 120, 1000, 145, 1000
tA = rng.beta(1 + yA, 1 + nA - yA, 100000)
tB = rng.beta(1 + yB, 1 + nB - yB, 100000)
print((tB > tA).mean().round(2))                            # P(B mejor que A)
print(np.quantile(tB - tA, [0.025, 0.975]).round(3))        # cuánto mejor
#> 0.95
#> [-0.005  0.055]
```

</details>

B es mejor con probabilidad 0,95, pero la diferencia podría ser casi nula. **Mira siempre las dos cosas.**

### ¿Puedo mirar antes de terminar?

Se suele decir que con Bayes no importa cuántas veces mires. **No es tan simple.** Aquí A y B son iguales, y se declara ganadora a B en cuanto $P(B > A) > 0.95$:

```r
set.seed(1)
mira <- function(veces, n = 10000, p = 0.10) {
  k <- round(seq(n / veces, n, length.out = veces)); m <- diff(c(0, k))
  yA <- cumsum(rbinom(veces, m, p)); yB <- cumsum(rbinom(veces, m, p))
  a <- (1 + yA) / (2 + k); b <- (1 + yB) / (2 + k)
  # posterior beta aproximada con una normal
  pr <- pnorm((b - a) / sqrt(a * (1 - a) / (k + 3) + b * (1 - b) / (k + 3)))
  any(pr > 0.95)
}
round(mean(replicate(20000, mira(1))), 2)    # se mira una vez, al final
#> 0.05
round(mean(replicate(20000, mira(20))), 2)   # se mira 20 veces
#> 0.22
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
from scipy import stats
def mira(veces, n=10000, p=0.10, S=20000):                  # las 20000 pruebas a la vez
    k = np.linspace(n/veces, n, veces).round().astype(int); m = np.diff(k, prepend=0)
    yA = rng.binomial(m, p, (S, veces)).cumsum(axis=1); yB = rng.binomial(m, p, (S, veces)).cumsum(axis=1)
    a, b = (1 + yA)/(2 + k), (1 + yB)/(2 + k)
    # posterior beta aproximada con una normal
    pr = stats.norm.cdf((b - a)/np.sqrt(a*(1 - a)/(k + 3) + b*(1 - b)/(k + 3)))
    return (pr > 0.95).any(axis=1).mean().round(2)
print(mira(1))      # se mira una vez, al final
print(mira(20))     # se mira 20 veces
#> 0.05
#> 0.21
```

</details>

Mirar 20 veces sube el falso ganador de 5 % a 22 %. La posterior sigue bien calculada; lo que falla es usar esa regla para parar como si controlara el error. De eso discuten Deng y De Heide.

**¿Y si la prueba no sale como esperabas, o no hubo experimento?** Está en [otra página](ab-cuando-algo-falla.md), con cuatro casos en R.

## 3. No paramétrica y Bayes

**Ojo con el nombre: no significa lo mismo en los dos cursos.**

| | No paramétrica clásica | No paramétrica bayesiana |
|---|---|---|
| Qué evita | suponer una distribución, por ejemplo la normal | lo mismo |
| Cómo | usa rangos, signos o conteos | pone una priori sobre **la distribución entera** |
| Qué entrega | un valor p | una posterior o un factor de Bayes |

### Cada clase de No Paramétrica y su versión bayesiana

Las clases son las de [Estadística No Paramétrica](https://github.com/giankuway-ai/estadistica-no-parametrica).

| Clase | Prueba que conoces | Versión bayesiana |
|---|---|---|
| 1. Datos categóricos | χ² de independencia | factor de Bayes para tablas: Gunel y Dickey (1974), [*Biometrika*](https://doi.org/10.2307/2334738) |
| 2. Una muestra | bondad de ajuste | un modelo contra alternativas no paramétricas: Berger y Guglielmi (2001), [*JASA*](https://doi.org/10.1198/016214501750333045) |
| 2 y 3. Una muestra y pareadas | Wilcoxon de rangos con signo | con proceso de Dirichlet: Benavoli y otros (2014), [*ICML*](https://proceedings.mlr.press/v32/benavoli14.html) |
| 3. Dos independientes | Mann-Whitney | con rangos: Van Doorn y otros (2020), [*Journal of Applied Statistics*](https://doi.org/10.1080/02664763.2019.1709053) |
| 3. Dos independientes | ¿misma distribución? | con árboles de Pólya: Holmes y otros (2015), [*Bayesian Analysis*](https://doi.org/10.1214/14-ba914) |
| 4. Varias muestras | la pregunta de Kruskal-Wallis | comparar $k$ muestras: Chen y Hanson (2014), [*Computational Statistics & Data Analysis*](https://doi.org/10.1016/j.csda.2012.11.003) |

**Las bases:** Ferguson (1973, [*A Bayesian Analysis of Some Nonparametric Problems*](https://doi.org/10.1214/aos/1176342360)) creó el proceso de Dirichlet, y Rubin (1981, [*The Bayesian Bootstrap*](https://doi.org/10.1214/aos/1176345338)), el bootstrap bayesiano. **Lo reciente:** Fong y otros (2023, [*Martingale Posterior Distributions*](https://doi.org/10.1093/jrsssb/qkad005)) y Decker y Kemp (2026, [arXiv 2612.23373](https://arxiv.org/abs/2612.23373), preprint), que estudian radiación y cáncer sin fijar de antemano la forma de la curva.

### Ejemplo: la misma pregunta, de las dos formas

Datos inventados, 8 por grupo. ¿Los valores de $y$ tienden a ser mayores que los de $x$?

```r
x <- c(12, 15, 11, 18, 14, 10, 13, 16)
y <- c(17, 21, 14.5, 19, 23, 15.5, 20, 18.5)

wilcox.test(x, y)$p.value                    # Mann-Whitney
#> 0.004662005

set.seed(1)                                  # bootstrap bayesiano de Rubin
gana  <- outer(x, y, "<")
pesos <- function(n) { w <- rexp(n); w / sum(w) }
theta <- replicate(20000, drop(pesos(8) %*% gana %*% pesos(8)))
round(c(mean(gana), quantile(theta, c(0.025, 0.975))), 3)
#> 0.906 0.725 0.989
```

<details>
<summary>🐍 Lo mismo en Python (simulación: sale parecido, no igual)</summary>

```python
x = np.array([12, 15, 11, 18, 14, 10, 13, 16])
y = np.array([17, 21, 14.5, 19, 23, 15.5, 20, 18.5])
print(stats.mannwhitneyu(x, y, method='exact').pvalue.round(9))   # Mann-Whitney
gana = x[:, None] < y                                       # bootstrap bayesiano de Rubin
wx, wy = rng.dirichlet(np.ones(8), (2, 20000))
theta = np.einsum('si,ij,sj->s', wx, gana, wy)
print(gana.mean().round(3), np.quantile(theta, [0.025, 0.975]).round(3))
#> 0.004662005
#> 0.906 [0.732 0.989]
```

</details>

- **Mann-Whitney** dice que hay diferencia (p = 0,005).
- **La versión bayesiana** dice cuánta: $P(X < Y)$ es cerca de 0,91, y está entre 0,73 y 0,99 con 95 % de probabilidad.

Con muestras tan chicas, el bootstrap bayesiano puede dar intervalos algo cortos, porque solo considera los valores observados.

## Límites de esta página

- **Es una selección**, no una revisión completa, y los preprints pueden cambiar.
- Se verificó que cada paper existe, con su autor y año. De los de 2016 en adelante se leyó el resumen, salvo el de Azevedo; de los anteriores, solo el de Holmes. Ninguno se leyó completo.
