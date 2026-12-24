# Los 12 libros del mapa

Cuál usar, dónde leerlo y qué capítulo sirve para cada tema de [Más allá del sílabo](mas-alla-del-silabo.md).

[Los libros](#los-libros) · [Qué libro para cada rama](#qué-libro-para-cada-rama) · [Capítulo por capítulo](#capítulo-por-capítulo) · [Lo que no cubren](#lo-que-estos-libros-no-cubren)

## Los libros

**Haz clic en el nombre de un libro, aquí o en la lista de temas, para leerlo:**

| | Libros | Al hacer clic |
|---|---|---|
| **Completos y gratis** | Gelman, Barber | se abre el PDF que el autor ofrece gratis, en la página citada |
| **Vista previa** | Kruschke, Christensen, Lesaffre, Lynch, Berger, Migon | se abre Google Books en la página citada; algunas páginas no se muestran |
| **Vista previa, sin página** | Ntzoufras, Casella, Correa | se abre el libro: la página se busca con el número citado. Casella y Correa son de una edición más nueva, y sus páginas pueden cambiar |
| **Sin lectura en línea** | Lee | se abre la página del autor, con el índice y datos del libro |

El PDF de Barber se abre desde una copia de Internet Archive, porque la página del autor no siempre responde. Es el mismo archivo que se usó para citar. Algunos navegadores de celular abren los PDF en la primera página.

| Libro | Para qué sirve mejor | Programa | Ten en cuenta |
|---|---|---|---|
| **[Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ)**, 2015, *Doing Bayesian Data Analysis*, 2.ª ed. | empezar: paso a paso y con pocos requisitos | R, JAGS y Stan | poca demostración |
| **[Gelman y otros](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf)**, 2014, *Bayesian Data Analysis*, 3.ª ed. | teoría y referencia para casi todo el mapa | R y Stan | exigente; mejor como segundo libro |
| **[Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm)**, 2012, *Bayesian Statistics: An Introduction*, 4.ª ed. | el más parecido al curso; respuestas a los ejercicios | R y BUGS | edición electrónica sin páginas |
| **[Christensen y otros](https://books.google.com/books?id=PBnSBQAAQBAJ)**, 2011, *Bayesian Ideas and Data Analysis* | supervivencia, diagnóstico y regresión logística | R y WinBUGS | |
| **[Lesaffre y Lawson](https://books.google.com/books?id=WV7KVjEQnJMC)**, 2012, *Bayesian Biostatistics* | salud: selección de variables, medidas repetidas, mapas | WinBUGS y SAS | |
| **[Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC)**, 2009, *Bayesian Modeling Using WinBUGS* | comparar modelos y elegir variables, con código | WinBUGS | |
| **[Lynch](https://books.google.com/books?id=JN0rPpEpw3IC)**, 2007, *Introduction to Applied Bayesian Statistics and Estimation for Social Scientists* | programar Gibbs y Metropolis a mano | R | |
| **[Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf)**, *Bayesian Reasoning and Machine Learning* (borrador del 20 de junio de 2020) | redes, series de tiempo y aprendizaje automático | MATLAB (BRMLtoolbox) | otra notación |
| **[Berger](https://books.google.com/books?id=oY_x7dE15_AC)**, 1985, *Statistical Decision Theory and Bayesian Analysis*, 2.ª ed. | teoría de la decisión y prioris robustas | ninguno | muy teórico; anterior al uso general de MCMC |
| **[Correa](https://books.google.com/books?id=A8tMDwAAQBAJ)**, 2013, *Introducción a la Estadística Bayesiana con R* | repasar en español | R | breve |
| **[Migon, Gamerman y Louzada](https://books.google.com/books?id=PRwbBAAAQBAJ)**, 2015, *Statistical Inference: An Integrated Approach*, 2.ª ed. | ver lo clásico y lo bayesiano lado a lado | | cubre poco del mapa |
| **[Casella y Berger](https://books.google.com/books?id=LhgFEQAAQBAJ)**, 2002, *Statistical Inference*, 2.ª ed. | base de inferencia; lo bayesiano ocupa pocas secciones (p. 324, 379 y 435) | | no es un libro bayesiano |

**WinBUGS ya no se desarrolla.** El código de esos libros se puede pasar a JAGS casi sin cambios: es el mismo lenguaje, con pequeñas diferencias.

## Qué libro para cada rama

A la derecha de cada rama están sus libros, empezando por el que abre más temas. Bajo el nombre, lo que puedes hacer al terminarla. Al final, en cuántos temas ayuda cada libro.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/mapa-libros-celular.svg">
<img src="../../assets/mapa-libros.svg" width="100%" alt="Las ramas de cada capítulo, con sus libros y lo que puedes hacer al terminarlas">
</picture>

## Capítulo por capítulo

Sirve al revés: si abres un libro, aquí ves en qué bloque del mapa entra cada capítulo. Del 7 en adelante son las áreas: machine learning (7), diseños experimentales (8), no paramétrica (9), series de tiempo (10) y «Más lejos del curso» (11). En Casella solo se usan las secciones bayesianas.

<!-- libros -->

| Libro | Lo que ya cubre el curso, o es introducción | Lo que abre: capítulo del libro → bloque del mapa |
|---|---|---|
| [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ) | 1, 2, 3, 4, 5, 6, 15 | 7 → 6 · 8 → 6 · 9 → 3 · 10 → 4 · 11 → 1, 4 · 12 → 4 · 13 → 8 · 14 → 6 · 16 → 5, 8 · 17 → 5 · 18 → 5 · 19 → 3 · 20 → 3, 8 · 21 → 5 · 22 → 5 · 23 → 5 · 24 → 5 · 25 → 2 |
| [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf) | 1, 2, 3, 10, 14 | 2 → 2 · 3 → 5 · 4 → 6 · 5 → 1, 3 · 6 → 5 · 7 → 5 · 8 → 1, 2, 5, 8 · 9 → 4 · 10 → 6 · 11 → 6 · 12 → 6 · 13 → 6 · 14 → 5 · 15 → 5, 8 · 16 → 5 · 17 → 5 · 18 → 3 · 19 → 5 · 20 → 9 · 21 → 9, 10 · 22 → 7 · 23 → 9 |
| [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm) | 1, 2, 3, 4, 5, 6 | 3 → 2 · 6 → 3 · 7 → 1, 3 · 8 → 3 · 9 → 6 · 10 → 6 |
| [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ) | 1, 2, 3, 4, 5, 6, 7, 9 | 4 → 4 · 5 → 8 · 8 → 5 · 9 → 3, 5 · 10 → 3, 5 · 11 → 5 · 12 → 2 · 13 → 5 · 14 → 1 · 15 → 9 |
| [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC) | 1, 2, 3, 4, 5, 17 | 3 → 1, 6 · 5 → 2 · 6 → 6 · 7 → 6 · 8 → 6 · 9 → 3, 5 · 10 → 5 · 11 → 4, 5 · 12 → 5 · 13 → 1, 5 · 14 → 2 · 15 → 3, 5, 11 · 16 → 11 |
| [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC) | 1, 5 | 2 → 6 · 3 → 6 · 4 → 6 · 5 → 3 · 6 → 3, 5 · 7 → 5 · 8 → 5 · 9 → 3, 5, 8 · 10 → 5 · 11 → 4, 5, 6 |
| [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC) | 1, 2, 3, 7, 11 | 4 → 6 · 5 → 6 · 6 → 6 · 7 → 3 · 8 → 5 · 9 → 5 · 10 → 5 |
| [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf) | 1, 8 | 2 → 1 · 3 → 1, 5 · 4 → 1 · 5 → 1 · 6 → 1 · 7 → 4, 7 · 9 → 1 · 10 → 7 · 11 → 6 · 12 → 4 · 13 → 7 · 14 → 7 · 15 → 7 · 16 → 7 · 17 → 7 · 18 → 7 · 19 → 7, 9 · 20 → 7 · 21 → 7 · 22 → 5 · 23 → 10 · 24 → 10 · 25 → 10 · 26 → 11 · 27 → 6 · 28 → 6 |
| [Berger](https://books.google.com/books?id=oY_x7dE15_AC) | 1, 4 | 1 → 1 · 2 → 4 · 3 → 2 · 4 → 2, 3, 4 · 5 → 4 · 6 → 4 · 7 → 8 · 8 → 4 |
| [Correa](https://books.google.com/books?id=A8tMDwAAQBAJ) | 1, 2, 3, 4, 6, 7, 8, 12 | 5 → 2 · 9 → 6 · 10 → 6 · 11 → 5 · 13 → 5 |
| [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ) | 1, 2, 4, 6, 7 | 2 → 1 · 3 → 2 · 4 → 3 · 5 → 6 · 8 → 5, 10 |
| [Casella](https://books.google.com/books?id=LhgFEQAAQBAJ) | - | 7 → 6 |

<!-- /libros -->

## Lo que estos libros no cubren

El más reciente es de 2020 y la mayoría tiene más de diez años. Para estos temas hay que buscar en otro lado:

- **PSIS-LOO**, la forma actual de comparar modelos por su predicción. Gelman llega hasta WAIC y validación cruzada (cap. 7). Papers en [Bayes e inteligencia artificial](bayes-e-ia.md#5-avances-de-la-propia-estadística-bayesiana).
- **Calibración basada en simulación**, para comprobar que el programa simula bien. Papers en [Bayes e inteligencia artificial](bayes-e-ia.md#5-avances-de-la-propia-estadística-bayesiana).
- **`brms` y `rstanarm`**, que ajustan estos modelos en R con una fórmula parecida a la de `lm`.
- **Experimentos que se adaptan mientras corren** (*bandits*). Kruschke solo trata cuándo parar (cap. 13). Es lo que más falta hace para pruebas A/B; hay papers en [Experimentos, pruebas A/B y no paramétrica](bayes-experimentos-no-parametrica.md).
- **Redes neuronales y *deep learning*.** Solo hay menciones sueltas, sobre todo en Barber. Los papers están en [Bayes e inteligencia artificial](bayes-e-ia.md).
- **Árboles y bosques aleatorios.** Ningún libro les dedica un capítulo. La versión bayesiana se llama BART. Papers en [Bayes e inteligencia artificial](bayes-e-ia.md#5-avances-de-la-propia-estadística-bayesiana).

Se comprobó buscando esos términos en el texto de diez libros; Berger y Casella están escaneados y se revisaron por su índice y su fecha.

## De dónde salen las páginas

Son las impresas en cada libro. En los nueve libros en PDF con texto se comprobó que el capítulo o apartado empieza donde dice su índice; en Berger y Casella, que están escaneados, se miraron las páginas. La edición electrónica de Lee no las trae, así que se cita el capítulo o apartado. Los libros no están en este repositorio.
