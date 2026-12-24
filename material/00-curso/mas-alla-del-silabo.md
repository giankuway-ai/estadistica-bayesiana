# Más allá del sílabo

El curso llega hasta posteriores con fórmula conocida, regresión lineal y una primera simulación. De ahí salen **16 temas** que se pueden estudiar con 12 libros. Esta página dice qué responde cada uno, qué hace falta antes y en qué página empezar.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/mapa-celular.svg">
<img src="../../assets/mapa.svg" width="100%" alt="Mapa: del curso salen decisión avanzada, revisar modelos, MCMC y JAGS; luego regresión avanzada, logística, datos faltantes y jerárquicos; al final, ocho ramas">
</picture>

🟠 ya tiene ejercicios en el [material extra](../../README.md#material-extra). El orden de los niveles es una propuesta de este repositorio, no del profesor ni de los libros.

## Si solo vas a estudiar tres cosas

1. **MCMC.** Es la puerta: casi todo lo demás lo necesita. Sigue directo del capítulo 6, donde el muestreo de rechazo ya simula sin conocer la constante.
2. **JAGS o Stan.** Escribes la priori y la verosimilitud, y el programa simula. Evita programar cada modelo desde cero.
3. **Modelos jerárquicos.** Es donde el enfoque bayesiano aporta más: los grupos con pocos datos aprenden de los demás.

Con un solo libro alcanza para empezar: **Kruschke**, capítulos 7, 8 y 9. **Gelman**, capítulos 11 y 5, para la teoría.

## Hasta dónde llega el curso

| Capítulo | Lo que ya se ve | Lo que abre |
|---|---|---|
| 1. Introducción | teorema de Bayes, posterior y predictiva | redes bayesianas, pruebas diagnósticas |
| 2. Uniparamétricos | conjugadas, Jeffreys, mixtura de prioris | modelos de mezcla |
| 3. Multiparamétricos | normal y multinomial | jerárquicos, datos faltantes, series de tiempo |
| 4. Inferencia | pérdida, intervalos, factor de Bayes | decisión avanzada, comparar modelos |
| 5. Regresión | regresión lineal con priori no informativa, residuales | regresión avanzada, logística y Poisson |
| 6. Computacionales | Monte Carlo y rechazo | MCMC y todo lo que viene después |

## Nivel 1. Se abre desde el curso

| Tema | Qué responde | Antes | Empieza por | Para profundizar |
|---|---|---|---|---|
| 🟠 **Decisión avanzada** | ¿Cuántos datos necesito? ¿Conviene medir más antes de decidir? | cap. 4 | Gelman, cap. 9, p. 237 | Berger, cap. 7, p. 432 · Kruschke, cap. 13, p. 359 (usa JAGS) · Christensen, 5.4, p. 136 |
| **Revisar y comparar modelos** | ¿El modelo produce datos como los reales? ¿Cuál predice mejor? | caps. 4 y 5 | Gelman, caps. 6 y 7, p. 141 y 165 | Lesaffre, cap. 10, p. 267 · Ntzoufras, caps. 10 y 11, p. 341 y 389 |
| 🟠 **MCMC** | ¿Cómo simulo de una posterior sin forma conocida? | cap. 6 | Kruschke, cap. 7, p. 143 | Gelman, cap. 11, p. 275 · Lynch, caps. 4 a 6, p. 77 · Lee, cap. 9 · Correa, caps. 9 y 10, p. 103 (en español) |
| **JAGS y Stan** | ¿Cómo hago todo eso sin programar el algoritmo? | MCMC | Kruschke, caps. 8 y 14, p. 193 y 399 | Gelman, apéndice C, p. 589 |

## Nivel 2. Los modelos que más se usan

| Tema | Qué responde | Antes | Empieza por | Para profundizar |
|---|---|---|---|---|
| 🟠 **Regresión avanzada** | ¿Qué hago con datos atípicos? ¿Qué variables dejo? | cap. 5 y comparar modelos | Kruschke, caps. 17 y 18, p. 477 y 509 | Lesaffre, cap. 11, p. 319 · Gelman, 14.6 y cap. 17, p. 367 y 435 |
| 🟠 **Logística y Poisson** | ¿Y si la respuesta es sí/no, un conteo o una categoría? | cap. 5 y MCMC | Kruschke, caps. 21 a 24, p. 621 | Gelman, cap. 16, p. 405 · Christensen, cap. 8, p. 181 · Lynch, cap. 8, p. 193 · Correa, cap. 13, p. 183 (en español) |
| **Datos faltantes** | ¿Cómo uso filas incompletas sin inventar datos? | cap. 3 y MCMC | Gelman, cap. 18, p. 449 | Lynch, 7.4, p. 182 · Lesaffre, 15.3, p. 420 · Christensen, 10.5, p. 285 |
| 🟠 **Modelos jerárquicos** | ¿Cómo comparo muchos grupos si algunos tienen pocos datos? | cap. 3, MCMC y JAGS | Kruschke, cap. 9, p. 221 | Gelman, caps. 5 y 15, p. 101 y 381 · Lee, cap. 8 · Berger, 4.6, p. 180 · Lesaffre, cap. 9, p. 227 |

## Nivel 3. Ramas

Aquí no hay un orden: elige según lo que te interese.

| Tema | Qué responde | Antes | Empieza por | Para profundizar |
|---|---|---|---|---|
| **Curvas flexibles** (procesos gaussianos, splines, Dirichlet) | ¿Y si no sé qué forma tiene la relación? | regresión avanzada | Christensen, cap. 15, p. 385 | Gelman, caps. 20, 21 y 23, p. 487, 501 y 545 · Barber, cap. 19, p. 399 |
| **Redes bayesianas y aprendizaje automático** | ¿Cómo razono con muchas variables conectadas? | cap. 1; luego, regresión | Barber, caps. 3 y 10, p. 37 y 241 | Barber, cap. 18, p. 381 |
| **Supervivencia** | ¿Cuánto tarda en ocurrir algo, si algunos casos aún no terminan? | logística y Poisson | Christensen, caps. 12 y 13, p. 301 y 325 | Lesaffre, cap. 14, p. 390 |
| **Pruebas diagnósticas** | ¿Qué tan buena es una prueba si no hay una referencia perfecta? | caps. 1 y 2; luego, MCMC | Christensen, cap. 14, p. 365 | Lesaffre, 13.2, p. 382 |
| **Mezclas y grupos ocultos** | ¿Hay subgrupos que nadie registró? | MCMC | Gelman, cap. 22, p. 519 | Barber, cap. 20, p. 417 · algoritmo EM: Lee, 9.2, y Casella, 7.2.4, p. 326 |
| **Series de tiempo** | ¿Cómo sigo algo que cambia y no se observa directamente? | cap. 3; las mezclas ayudan | Barber, caps. 23 y 24, p. 469 y 497 | Migon, 8.5, p. 302 |
| **Datos en tiempo y espacio** | ¿Cómo trato medidas repetidas o mapas de enfermedades? | jerárquicos | Lesaffre, caps. 15 y 16, p. 407 y 430 | Christensen, cap. 10, p. 263 |
| **Modelos muy grandes** (inferencia variacional, ABC) | ¿Qué hago si simular tarda demasiado o no puedo escribir la verosimilitud? | cap. 6 y MCMC | Lee, cap. 10 | Gelman, 13.7, p. 331 · Barber, cap. 28, p. 585 |

## Los 12 libros

| Libro | Para qué sirve mejor | Programa | Ten en cuenta |
|---|---|---|---|
| **Kruschke**, 2015, *Doing Bayesian Data Analysis*, 2.ª ed. | empezar: paso a paso y con pocos requisitos | R, JAGS y Stan | poca demostración |
| **Gelman y otros**, 2014, *Bayesian Data Analysis*, 3.ª ed. | teoría y referencia para casi todo el mapa | R y Stan | exigente; mejor como segundo libro |
| **Lee**, 2012, *Bayesian Statistics: An Introduction*, 4.ª ed. | el más parecido al curso; respuestas a los ejercicios | R y BUGS | edición electrónica sin páginas |
| **Christensen y otros**, 2011, *Bayesian Ideas and Data Analysis* | supervivencia, diagnóstico y regresión logística | R y WinBUGS | |
| **Lesaffre y Lawson**, 2012, *Bayesian Biostatistics* | salud: selección de variables, medidas repetidas, mapas | WinBUGS y SAS | |
| **Ntzoufras**, 2009, *Bayesian Modeling Using WinBUGS* | comparar modelos y elegir variables, con código | WinBUGS | |
| **Lynch**, 2007, *Introduction to Applied Bayesian Statistics and Estimation for Social Scientists* | programar Gibbs y Metropolis a mano | R | |
| **Barber**, *Bayesian Reasoning and Machine Learning* (borrador del 20 de junio de 2020) | redes, series de tiempo y aprendizaje automático | MATLAB (BRMLtoolbox) | otra notación |
| **Berger**, 1985, *Statistical Decision Theory and Bayesian Analysis*, 2.ª ed. | teoría de la decisión y prioris robustas | ninguno | muy teórico; anterior al uso general de MCMC |
| **Correa**, 2013, *Introducción a la Estadística Bayesiana con R* | repasar en español | R | breve |
| **Migon, Gamerman y Louzada**, 2015, *Statistical Inference: An Integrated Approach*, 2.ª ed. | ver lo clásico y lo bayesiano lado a lado | | cubre poco del mapa |
| **Casella y Berger**, 2002, *Statistical Inference*, 2.ª ed. | base de inferencia; lo bayesiano ocupa pocas secciones (p. 324, 379 y 435) | | no es un libro bayesiano |

**WinBUGS ya no se desarrolla.** El código de esos libros se puede pasar a JAGS casi sin cambios: es el mismo lenguaje, con pequeñas diferencias.

## Lo que estos libros no cubren

El más reciente es de 2020 y la mayoría tiene más de diez años. Para estos temas hay que buscar en otro lado:

- **PSIS-LOO**, la forma actual de comparar modelos por su predicción. Gelman llega hasta WAIC y validación cruzada (cap. 7).
- **Calibración basada en simulación**, para comprobar que el programa simula bien.
- **`brms` y `rstanarm`**, que ajustan estos modelos en R con una fórmula parecida a la de `lm`.
- **Experimentos que se adaptan mientras corren** (*bandits*). Kruschke solo trata cuándo parar (cap. 13).

Se comprobó buscando esos términos en el texto de diez libros; Berger y Casella están escaneados y se revisaron por su índice y su fecha.

## De dónde salen las páginas

Son las impresas en cada libro, tomadas de su índice; en la mayoría se comprobó además que el tema empieza ahí. Para Lee se cita el capítulo. Los libros no están en este repositorio.
