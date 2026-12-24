# Bayes e inteligencia artificial, en papers

Tus libros llegan hasta 2020 y casi no tratan redes neuronales. Esta página cubre lo que siguió, **solo con papers**, y siempre ligado a la estadística bayesiana. Revisada en diciembre de 2026. Las pruebas A/B y los cruces con no paramétrica están en [otra página](bayes-experimentos-no-parametrica.md).

La pregunta de fondo es la del curso: **¿cuánta duda queda después de ver los datos?** Una red neuronal común da una respuesta; una bayesiana da una posterior.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/bayes-ia-celular.svg">
<img src="../../assets/bayes-ia.svg" width="100%" alt="Línea de tiempo de 1982 a 2026 con cinco líneas: redes neuronales bayesianas, generar datos y calcular posteriores, modelos de lenguaje, decidir y actuar, y avances de la propia estadística bayesiana. Un rombo marca los papers que mejoran la estadística bayesiana. En punteado, lo que los autores creen o proponen">
</picture>

**Cómo leerlo:** cada fila es una línea de trabajo y avanza de izquierda a derecha. Los papers se marcan así:

- **Con ◆: mejoran la propia estadística bayesiana**, es decir, cómo se calcula, se revisa o se entiende una posterior.
- **Con ◇: de apoyo.** No proponen un método bayesiano, pero miden la duda y sirven para comparar.
- **Sin marca: usan estadística bayesiana que ya existía** para mejorar la IA o la robótica.

Casi todos los ◆ cambian el **cálculo** (capítulo 6). La regla de Bayes, las prioris y la interpretación de la posterior que ves en el curso siguen igual; solo unos pocos discuten los fundamentos (sección 5).

Lo punteado es lo que sus autores creen o proponen. **Preprint** significa que no encontramos una versión revisada por pares. Todos los símbolos: [Cómo leer](../00-curso/como-leer.md).

## 1. Redes neuronales bayesianas

En el curso pones una priori sobre $\theta$. Aquí $\theta$ son los pesos de la red, que pueden ser millones, y por eso la posterior casi nunca se calcula exacta.

| Año | Paper | Qué aportó | Se apoya en |
|---|---|---|---|
| 1992 | MacKay, [*A Practical Bayesian Framework for Backpropagation Networks*](https://doi.org/10.1162/neco.1992.4.3.448) | puso una priori sobre los pesos | caps. 2 y 5 |
| 2015 | Blundell y otros, [arXiv 1505.05424](https://arxiv.org/abs/1505.05424) | aproxima la posterior de los pesos mientras entrena | cap. 6 |
| 2015 | Gal y Ghahramani, [arXiv 1506.02142](https://arxiv.org/abs/1506.02142) | muestra que *dropout* se puede leer como una aproximación bayesiana | cap. 6 |
| 2016 | ◇ Lakshminarayanan y otros, [arXiv 1612.01474](https://arxiv.org/abs/1612.01474) | entrena varias redes y usa su desacuerdo como medida de duda | cap. 1, predictiva |
| 2017 | Lee y otros, [arXiv 1711.00165](https://arxiv.org/abs/1711.00165) | una red de ancho infinito equivale a un proceso gaussiano | cap. 5 |
| 2020 | Wenzel y otros, [arXiv 2002.02405](https://arxiv.org/abs/2002.02405) | **crítica:** la posterior de estas redes puede predecir peor que una estimación puntual | cap. 4 |
| 2021 | ◆ Izmailov y otros, [arXiv 2104.14421](https://arxiv.org/abs/2104.14421) | calcula la posterior con HMC: buena parte de esa crítica se debía al aumento de datos, pero estas redes fallan cuando cambian los datos | cap. 6 |
| 2024 | Papamarkou y otros, [arXiv 2402.00809](https://arxiv.org/abs/2402.00809) | **postura:** la IA a gran escala necesita métodos bayesianos | |
| 2026 | Sommer y Rügamer, [arXiv 2605.21765](https://arxiv.org/abs/2605.21765) | **postura:** muestrear la posterior ya cuesta lo mismo que optimizar | cap. 6 |

## 2. Generar datos y calcular posteriores

En vez de correr MCMC para cada base de datos, se entrena una red una sola vez para que devuelva la posterior.

| Año | Paper | Qué aportó | Se apoya en |
|---|---|---|---|
| 2013 | ◆ Kingma y Welling, [arXiv 1312.6114](https://arxiv.org/abs/1312.6114) | el autocodificador variacional: aprende una posterior aproximada para generar datos | cap. 6 |
| 2019 | ◆ Cranmer y otros, [arXiv 1911.01429](https://arxiv.org/abs/1911.01429) | resume cómo inferir cuando solo se tiene un simulador, sin verosimilitud escrita | caps. 1 y 6 |
| 2020 | ◆ Radev y otros, [arXiv 2003.06281](https://arxiv.org/abs/2003.06281) | BayesFlow: se entrena una vez y sirve para muchos conjuntos de datos | cap. 6 |
| 2021 | ◆ Müller y otros, [arXiv 2112.10510](https://arxiv.org/abs/2112.10510) | un *transformer* aprende a imitar la inferencia bayesiana | cap. 1, predictiva |
| 2025 | Hollmann y otros, [*Nature*](https://doi.org/10.1038/s41586-024-08328-6) | TabPFN: predice en tablas pequeñas sin volver a entrenar | cap. 5 |
| 2026 | ◆ Parnell y otros, [arXiv 2611.38583](https://arxiv.org/abs/2611.38583) (preprint) | reemplaza un MCMC de minutos u horas por menos de un segundo, con paquete en R; pierde algo de precisión | cap. 6 |

## 3. Modelos de lenguaje

¿Actualiza un modelo de lenguaje sus creencias como manda el teorema de Bayes? **No hay acuerdo**, y conviene leer los papers en este orden:

| Año | Paper | Qué dice |
|---|---|---|
| 2021 | Xie y otros, [arXiv 2111.02080](https://arxiv.org/abs/2111.02080) | **sí, en cierto modo:** aprender de los ejemplos del mensaje se puede explicar como inferencia bayesiana implícita |
| 2024 | Falck y otros, [arXiv 2406.00793](https://arxiv.org/abs/2406.00793) | **no:** ponen a prueba esa idea en tres experimentos y la rechazan |
| 2024 | ◇ Farquhar y otros, [*Nature*](https://doi.org/10.1038/s41586-024-07421-0) | detecta invenciones midiendo la duda sobre el *significado* de las respuestas |
| 2026 | Qiu y otros, [*Nature Communications*](https://doi.org/10.1038/s41467-025-67998-6) | quedan lejos de la regla de Bayes, pero mejoran mucho si se les enseña a imitar un modelo bayesiano |
| 2026 | Zou y un coautor, [arXiv 2611.27075](https://arxiv.org/abs/2611.27075) (preprint) | ¿sirven para elegir la priori? En cuatro pruebas: ayudaron claramente en una, poco en dos y empeoraron una |

El último es el más cercano al curso: pedirle una priori a un modelo de lenguaje **no reemplaza** justificarla.

## 4. Decidir y actuar

| Año | Paper | Qué aportó | Se apoya en |
|---|---|---|---|
| 2001 | Thrun y otros, [*Artificial Intelligence*](https://doi.org/10.1016/s0004-3702%2801%2900069-8) | un robot calcula dónde está actualizando una posterior con cada medida | caps. 1 y 6 |
| 2012 | Snoek y otros, [arXiv 1206.2944](https://arxiv.org/abs/1206.2944) | optimización bayesiana: usa la duda para elegir qué probar después | caps. 4 y 5 |
| 2017 | Russo y otros, [arXiv 1707.02038](https://arxiv.org/abs/1707.02038) | muestreo de Thompson, la base de los *bandits*: pruebas A/B que se adaptan mientras corren | caps. 2 y 4 |
| 2026 | Stenger y otros, [arXiv 2609.09403](https://arxiv.org/abs/2609.09403) (preprint) | revisión de diez años de optimización bayesiana en robots | caps. 4 y 5 |
| 2026 | Vazhentsev y otros, [arXiv 2611.35777](https://arxiv.org/abs/2611.35777) (preprint) | actualiza, con cada paso, la probabilidad de que un agente de IA termine bien su tarea | cap. 1 |

## 5. Avances de la propia estadística bayesiana

No vienen de la IA: son mejoras del método, y varias ya están en los programas que se usan a diario.

| Año | Paper | Qué aportó | Se apoya en |
|---|---|---|---|
| 1982 | Dawid, [*The Well-Calibrated Bayesian*](https://doi.org/10.1080/01621459.1982.10477856) | qué significa estar calibrado: de lo que anuncias con 80 %, debe ocurrir 8 de cada 10 veces | cap. 1, predictiva |
| 2010 | Chipman y otros, [arXiv 0806.3286](https://arxiv.org/abs/0806.3286) | BART: una regresión que suma muchos árboles pequeños, con priori y posterior | cap. 5 |
| 2011 | Hoffman y Gelman, [arXiv 1111.4246](https://arxiv.org/abs/1111.4246) | NUTS: un MCMC que se ajusta solo; es el que usa Stan | cap. 6 |
| 2016 | Bissiri y otros, [*A General Framework for Updating Belief Distributions*](https://doi.org/10.1111/rssb.12158) | actualizar creencias con una función de pérdida en vez de la verosimilitud | cap. 4 |
| 2017 | Vehtari y otros, [arXiv 1507.04544](https://arxiv.org/abs/1507.04544) | PSIS-LOO: comparar modelos por lo bien que predicen, sin ajustarlos de nuevo | caps. 4 y 5 |
| 2018 | Talts y otros, [arXiv 1804.06788](https://arxiv.org/abs/1804.06788) (preprint) | comprobar con datos simulados que el programa calcula bien la posterior | cap. 6 |
| 2020 | Gelman y otros, [arXiv 2011.01808](https://arxiv.org/abs/2011.01808) (preprint) | el flujo de trabajo completo: construir, revisar, comparar y corregir modelos | todos |
| 2021 | Vehtari y otros, [*Bayesian Analysis*](https://doi.org/10.1214/20-ba1221) | corrige el R-hat clásico, que podía no avisar cuando las cadenas no convergían | cap. 6 |
| 2023 | Fong y otros, [*Martingale Posterior Distributions*](https://doi.org/10.1093/jrsssb/qkad005) | obtener una posterior a partir de la predictiva, sin escribir una priori | cap. 1, predictiva |
| 2026 | Riha y otros, [arXiv 2606.22850](https://arxiv.org/abs/2606.22850) (preprint) | si la priori es sensata al predecir, un modelo flexible suele igualar o superar al más simple | caps. 2 y 5 |
| 2026 | Wang y otros, [arXiv 2609.30622](https://arxiv.org/abs/2609.30622) (preprint) | **advertencia:** los intervalos del método de Fong pueden salir demasiado cortos; propone cómo corregirlos | cap. 4 |
| 2026 | Vehtari y Bockting, [arXiv 2611.41286](https://arxiv.org/abs/2611.41286) (preprint) | cuándo se puede confiar en el cálculo de la validación cruzada | cap. 6 |

**Dos ideas parecidas que no son lo mismo:** la calibración de Dawid revisa las **predicciones**; la de Talts revisa el **cálculo**. Un modelo puede estar bien calculado y aun así predecir mal.

**Lo que sí toca los fundamentos:** ¿sigue siendo bayesiano actualizar sin verosimilitud? McAlinn y Takanashi (2026, [arXiv 2602.01573](https://arxiv.org/abs/2602.01573), preprint) responden que solo coincide con Bayes cuando la pérdida es, en esencia, la log-verosimilitud con signo negativo. En los demás casos es una regla para decidir, no una creencia.

## Lo que creen que viene

Son **opiniones de sus autores**, no resultados:

- **Muestrear reemplazará a optimizar** en redes bayesianas (Sommer y Rügamer, 2026, [arXiv 2605.21765](https://arxiv.org/abs/2605.21765)). Es una postura discutida: Wenzel y otros dudaban en 2020 de que valiera la pena.
- **Los modelos gigantes se unirán con la inferencia bayesiana**, en lugar de reemplazarla (Papamarkou y otros, 2024, [arXiv 2402.00809](https://arxiv.org/abs/2402.00809)).
- **Una IA que explique y reconozca su duda sería más segura que una que actúe sola.** Es la propuesta «Scientist AI» de Bengio y otros (2025, [arXiv 2502.15657](https://arxiv.org/abs/2502.15657)).
- **Pensar mejor la priori, en vez de elegir el modelo más simple** (Riha y otros, 2026, [arXiv 2606.22850](https://arxiv.org/abs/2606.22850)).
- **En robótica, medir bien la duda debería importar tanto como acertar** (Sansoni y un coautor, 2026, [arXiv 2602.15884](https://arxiv.org/abs/2602.15884)).

## Dónde se usa

| Área | Ejemplo | Del curso | Fuente |
|---|---|---|---|
| **Medicina** | El ensayo de la vacuna de Pfizer y BioNTech contra la COVID-19 usó una priori beta | cap. 2 | [arXiv 2103.05499](https://arxiv.org/abs/2103.05499) |
| | La FDA publicó en enero de 2026 una guía, **en borrador**, para usar métodos bayesianos en ensayos de medicamentos | caps. 2 a 4 | [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/use-bayesian-methodology-clinical-trials-drug-and-biological-products) |
| | Un asistente para patología actualiza la probabilidad de cada diagnóstico según lo confiable de cada observación | cap. 1 | [arXiv 2611.33935](https://arxiv.org/abs/2611.33935) (preprint) |
| **Robótica** | Un robot elige qué pregunta hacer para entender una orden ambigua | cap. 4 | [arXiv 2609.34270](https://arxiv.org/abs/2609.34270) |
| **Agricultura** | Mejora de plantas: los ensayos de años anteriores sirven de priori para los nuevos | caps. 2 y 3 | [arXiv 2604.16203](https://arxiv.org/abs/2604.16203) (preprint) |
| | Un robot arma el mapa de un campo de cultivo mientras se ubica en él | cap. 1 | [arXiv 2609.20604](https://arxiv.org/abs/2609.20604) (preprint) |
| **Ecología** | Estimar la dieta de animales a partir de isótopos | cap. 3 | [arXiv 2611.38583](https://arxiv.org/abs/2611.38583) (preprint) |
| **Minería** | Predecir en 3D dónde hay cobre, con datos geofísicos y de perforación | cap. 5 | [arXiv 2609.09246](https://arxiv.org/abs/2609.09246) (preprint) |
| **Búsqueda y rescate** | Hallar los restos del vuelo AF 447: tras dos años sin éxito, una posterior indicó dónde buscar y aparecieron en una semana | cap. 1 | [arXiv 1405.4720](https://arxiv.org/abs/1405.4720) |

### Un ejemplo que ya puedes resolver

En el ensayo de Pfizer, $\theta$ es la probabilidad de que un caso de COVID-19 sea del grupo vacunado. La priori fue $\theta \sim Beta(0.700102,\ 1)$ y hubo 8 casos con vacuna y 162 con placebo. Es la beta con Bernoulli del capítulo 2:

$$\theta \mid \underline{y} \sim Beta(0.700102 + 8,\ 1 + 162)$$

Si los dos grupos se observan el mismo tiempo, la eficacia es $VE = \dfrac{1-2\theta}{1-\theta}$.

```r
a <- 0.700102 + 8; b <- 1 + 162
ve <- function(t) (1 - 2*t) / (1 - t)
round(ve(qbeta(c(0.975, 0.5, 0.025), a, b)), 3)   # intervalo de 95 % y mediana
#> 0.904 0.949 0.976
pbeta(0.7/1.7, a, b)                              # P(VE > 30 %)
#> 1
```

<details>
<summary>🐍 Lo mismo en Python</summary>

```python
from scipy import stats
post = stats.beta(0.700102 + 8, 1 + 162)
ve = lambda t: (1 - 2*t)/(1 - t)
print(ve(post.ppf([0.975, 0.5, 0.025])).round(3))   # intervalo de 95 % y mediana
print(post.cdf(0.7/1.7).round(6))                   # P(VE > 30 %)
#> [0.904 0.949 0.976]
#> 1.0
```

</details>

La eficacia queda entre 90 % y 98 %. El análisis oficial ajusta además por el tiempo de seguimiento, por eso su límite inferior cambia un poco (90,3 %).

## Límites de esta página

- **Es una selección**, no una revisión completa: solo en 2026 hay cientos de papers bayesianos sobre IA.
- **Los preprints pueden cambiar** o contener errores.
- Se verificó que cada paper existe, y su autor, año y resumen. No se leyeron completos.
