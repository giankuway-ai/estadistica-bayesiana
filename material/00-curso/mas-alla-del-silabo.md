# Más allá del sílabo

El curso llega hasta posteriores con fórmula conocida, regresión lineal y una primera simulación. A partir de ahí se abren **108 temas**, ordenados por capítulo del curso y por área. De ellos, 93 salen de recorrer todos los capítulos de los 12 libros disponibles: cada uno quedó ubicado en el curso o en un tema. Los otros 15 vienen de papers.

Hay dos mapas, y cada uno responde una pregunta:

| Mapa | Pregunta |
|---|---|
| [1. Mapa completo](#1-mapa-completo-del-curso-a-todo-lo-que-sigue) | ¿Dónde va lo que ya vi, qué sigue y qué necesita MCMC? |
| [2. Por libros](#2-por-libros-cuál-uso-y-a-qué-llego) | ¿Cuál uso y a qué llego? |

¿Buscas en qué orden avanzar? Ve a [Por dónde ir](#por-dónde-ir).

## 1. Mapa completo: del curso a todo lo que sigue

**Cómo leerlo:** hay un bloque por capítulo del curso. La primera fila son los 25 temas vistos con el profesor, según sus diapositivas; debajo van los que siguen, agrupados en ramas.

- **Placa con código (2f):** un tema del curso. El número es el capítulo y la letra, su orden.
- **← 2f junto a una rama:** de qué tema del curso sale. Por ejemplo, «Elegir la priori ← 2f 2g» continúa las prioris de Jeffreys y las mixturas. Sirve también para las áreas: las pruebas A/B salen de Bernoulli (2a) y de las pruebas de hipótesis (4e).
- **M blanca:** el tema suele necesitar MCMC, es decir, simular la posterior cuando no tiene fórmula conocida. Son 34 de los 108; algunos tienen casos sencillos que se resuelven sin MCMC.
- **Círculo naranja relleno:** ya tiene ejercicios en este repositorio.
- **⚪ y círculo punteado:** el libro lo presenta sin priori. Son 6 métodos clásicos, para comparar; la pregunta de cada uno dice dónde está la versión con priori, si está en el mapa.
- **Machine learning:** tiene su propio bloque, porque continúa varios capítulos. Separa lo supervisado (hay una respuesta conocida) de lo no supervisado (nadie la dio). Hay [seis casos resueltos en R](machine-learning-bayesiano.md).
- **Diseños experimentales:** incluye las pruebas A/B. Hay [cuatro casos de diseño](diseno-de-experimentos.md) y [cuatro de pruebas que fallan](ab-cuando-algo-falla.md).
- **No paramétrica:** la versión bayesiana de las pruebas de ese curso, y las prioris sobre una distribución o una curva entera. Hay [papers y un ejemplo](bayes-experimentos-no-parametrica.md#3-no-paramétrica-y-bayes).
- **Series de tiempo:** pronosticar y detectar cambios. Hay [cuatro casos en R](series-de-tiempo-bayesianas.md).
- **Más lejos del curso:** cuatro temas que piden varios de los anteriores.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/mapa-celular.svg">
<img src="../../assets/mapa.svg" width="100%" alt="Mapa con 25 temas vistos en el curso y 108 para seguir: cada uno de los seis capítulos empieza con lo visto con el profesor, y otros bloques son para machine learning, diseños experimentales, no paramétrica, series de tiempo y temas más lejanos. Una M marca los que suelen necesitar MCMC">
</picture>

## 2. Por libros: ¿cuál uso y a qué llego?

**Cómo leerlo:** son las mismas ramas, en los mismos bloques. A la derecha están los libros de cada una, empezando por el que abre más temas. Bajo el nombre, lo que puedes hacer al terminarla. Al final, en cuántos temas ayuda cada libro.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/mapa-libros-celular.svg">
<img src="../../assets/mapa-libros.svg" width="100%" alt="Las ramas de cada capítulo, con sus libros y lo que puedes hacer al terminarlas">
</picture>

🟠 ya tiene ejercicios en el [material extra](../../README.md#material-extra) o un caso resuelto en R. **MCMC (6.2 y 6.3)** y **JAGS (6.4)** ya tienen material completo: [MCMC](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html) y [JAGS](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-jags.html). Quince temas no están en los libros y empiezan por un paper. El orden, el capítulo de cada tema y de qué tema del curso sale son una propuesta de este repositorio, no del profesor ni de los libros.

## Por dónde ir

Nadie necesita los 108. **MCMC (6.2)** es la puerta: otros 33 temas suelen necesitarlo.

| Si quieres… | Recorrido | Libro principal |
|---|---|---|
| lo esencial | MCMC (6.2) → JAGS (6.4) → modelo jerárquico (3.4) | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ), caps. 7 a 9 |
| analizar datos en el trabajo | lo esencial → revisión predictiva (5.7) → logística (5.3) → tamaño de muestra (8.2) | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ) y [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf) |
| experimentos y pruebas A/B | prueba A/B (8.8) → tamaño de muestra (8.2) → cuándo parar (8.9) → ¿da igual? (4.5) → factoriales (8.4) | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ), caps. 11 a 13, 16 y 20 |
| salud | pruebas diagnósticas (1.3) → MCMC (6.2) → 5.2 → 2.5 → 5.15 → 5.19 | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ) y [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC) |
| machine learning | redes (1.4) → Naive Bayes (7.1) → clasificar (7.2) → procesos gaussianos (9.9) → factores (7.9) → mezclas (7.10) → 6.9 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf) |
| series de tiempo | autorregresivos (10.1) → dinámicos (10.2) → Kalman (10.3) → estacionalidad (10.4) → cambios de régimen (10.8) | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf), [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ) y [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf) |
| no paramétrica | Mann-Whitney (9.4) → bootstrap bayesiano (9.7) → procesos de Dirichlet (9.8) → procesos gaussianos (9.9) | papers, [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ) y [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf) |
| teoría o posgrado | elegir la priori (2.1 a 2.3) → 4.4 → 4.6 → 3.2 → 9.8 | [Berger](https://books.google.com/books?id=oY_x7dE15_AC) y [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf) |

«6.2» es el tema 2 del capítulo 6. Del 7 en adelante son áreas: 7, machine learning; 8, diseños experimentales; 9, no paramétrica; 10, series de tiempo; 11, «Más lejos del curso».

## Los 108 temas

🟠 ya tiene ejercicios · Ⓜ️ suele necesitar MCMC · ⚪ clásico, para comparar

<!-- temas -->

### 1. Introducción

**✅ [En el curso](../01-introduccion):** **1a** Teorema de Bayes · **1b** De la priori a la posterior · **1c** Predictiva posterior.

**Fundamentos.** Sale de 1b (De la priori a la posterior). Al terminar puedes justificar por qué el método funciona y cuándo dejar de tomar datos.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1.1 | **Intercambiabilidad** | ¿Por qué puedo tratar los datos como iid dado θ? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA58), 3.5, p. 58 | [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA37), 2.4, p. 37 · [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=114), 5.2, p. 104 |
| 1.2 | 🟠 **Principio de verosimilitud y reglas de parada** | ¿Importa por qué dejé de tomar datos? | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 7.1 | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA27), 1.6, p. 27 · [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA297), cap. 11, p. 297 |

**Diagnosticar.** Sale de 1a (Teorema de Bayes). Al terminar puedes decir qué tan buena es una prueba.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1.3 | **Pruebas diagnósticas** | ¿Qué tan buena es una prueba? | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA365), cap. 14, p. 365 | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA382), 13.2, p. 382 |

*Proyecto para cerrar:* estimar la sensibilidad de una prueba sin una referencia perfecta y ver cuánto cambia con la prevalencia.

**Muchas variables conectadas.** Sale de 1a (Teorema de Bayes). Al terminar puedes razonar con muchas variables a la vez.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1.4 | **Redes bayesianas** | ¿Cómo aplico Bayes con diez variables conectadas? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=61), cap. 3, p. 37 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=53), cap. 2, p. 29 |
| 1.5 | **Calcular en una red** | ¿Cómo se hace la cuenta sin sumar todo? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=107), cap. 5, p. 83 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=89), cap. 4, p. 65 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=131), cap. 6, p. 107 |
| 1.6 | **Aprender la red de los datos** | ¿Quién está conectado con quién? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=227), cap. 9, p. 203 | - |
| 1.7 | **Causas con una red** | ¿Qué pasa si intervengo, en vez de solo mirar? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=77), 3.4, p. 53 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=230), 8.6, p. 220 |

*Proyecto para cerrar:* construir una red bayesiana de cinco variables y usarla para responder preguntas.

### 2. Un parámetro

**✅ [En el curso](../02-uniparametricos):** **2a** Bernoulli · **2b** Normal: varianza conocida · **2c** Normal: media conocida · **2d** Poisson · **2e** Exponencial · **2f** Prioris de Jeffreys · **2g** Mixturas de prioris.

**Elegir la priori.** Sale de 2f (Prioris de Jeffreys) y 2g (Mixturas de prioris). Al terminar puedes defender una priori ante alguien que no está de acuerdo.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 2.1 | **Elicitar prioris** | ¿Cómo convierto lo que sabe un experto en una distribución? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA121), 5.5, p. 121 | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA74), cap. 3, p. 74 · [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA65), 3.1, p. 65 |
| 2.2 | **Prioris de referencia y poco informativas** | ¿Qué uso cuando sé poco, además de Jeffreys? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=65), 2.9, p. 55 | [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA80), 3.4, p. 80 · [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 3.11 |
| 2.3 | **Sensibilidad y robustez** | ¿Cambia mi conclusión si cambio la priori? | [Correa](https://books.google.com/books?id=A8tMDwAAQBAJ), cap. 5, p. 51 | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA195), 4.7, p. 195 |

*Proyecto para cerrar:* preguntar a tres personas lo que creen de una proporción, convertirlo en tres betas y ver cuántos datos hacen falta para que coincidan.

**Tiempos y censura.** Sale de 2e (Exponencial). Al terminar puedes analizar tiempos aunque algunos casos no hayan terminado.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 2.4 | 🟠 **Censura y truncamiento** | ¿Y si solo sé que el valor es mayor que un límite? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=234), 8.7, p. 224 | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA732), 25.4, p. 732 |
| 2.5 | **Supervivencia** | ¿Cuánto tarda en ocurrir algo, si algunos casos no terminaron? | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA301), cap. 12, p. 301 | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA390), cap. 14, p. 390 |

### 3. Varios parámetros

**✅ [En el curso](../03-multiparametricos):** **3a** Jeffreys, varios parámetros · **3b** Normal no informativa · **3c** Normal conjugada · **3d** Multinomial.

**Varios grupos a la vez.** Sale de 3c (Normal conjugada). Al terminar puedes comparar muchos grupos aunque algunos tengan pocos datos.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 3.1 | 🟠 **Comparar grupos (ANOVA)** | ¿Qué grupos difieren y cuánto? | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 6.5 | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA553), cap. 19, p. 553 · [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA583), cap. 20, p. 583 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), 5.4, p. 167 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 6, p. 189 · [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA243), 9.5, p. 243 |
| 3.2 | 🟠 **Encoger hacia el promedio (Stein)** | ¿Por qué estimar cada grupo por separado es peor? | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 8.3 | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA245), 9.3, p. 245 |
| 3.3 | **Bayes empírico** | ¿Puedo sacar la priori de los mismos datos? | [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA119), 4.4, p. 119 | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA167), 4.5, p. 167 · [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA238), 9.3, p. 238 · [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 7.8 |
| 3.4 | 🟠 **El modelo jerárquico** Ⓜ️ | ¿Cómo aprenden unos grupos de otros? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA221), cap. 9, p. 221 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=111), cap. 5, p. 101 · [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 8 · [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA227), cap. 9, p. 227 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 9, p. 305 · [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA180), 4.6, p. 180 |
| 3.5 | **Metaanálisis** Ⓜ️ | ¿Cómo junto varios estudios del mismo tema? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=134), 5.6, p. 124 | - |

*Proyecto para cerrar:* estimar la tasa de cada distrito o tienda con un modelo jerárquico y ver cuáles se mueven más hacia el promedio.

**Datos incompletos.** Sale de 1c (Predictiva posterior). Al terminar puedes completar los datos que faltan sin inventar información.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 3.6 | **Datos faltantes** Ⓜ️ | ¿Cómo uso filas incompletas? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=459), cap. 18, p. 449 | [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC&pg=PA182), 7.4, p. 182 · [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA420), 15.3, p. 420 · [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA285), 10.5, p. 285 |

*Proyecto para cerrar:* borrar a propósito el 20 % de una base, completarla de dos formas y comparar con la verdadera.

### 4. Inferencia

**✅ [En el curso](../04-inferencia):** **4a** Pérdida esperada · **4b** Riesgo de Bayes · **4c** Estimación puntual · **4d** Intervalos de credibilidad · **4e** Pruebas de hipótesis.

**Decidir mejor.** Sale de 4a (Pérdida esperada) y 4b (Riesgo de Bayes). Al terminar puedes elegir la mejor acción y saber cuánto vale medir más.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 4.1 | 🟠 **Utilidad y valor de la información** | ¿Vale la pena medir más antes de decidir? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=247), cap. 9, p. 237 | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA46), cap. 2, p. 46 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=155), cap. 7, p. 131 |
| 4.2 | **Decisiones en cadena** | ¿Qué hago hoy si mañana vuelvo a decidir? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=255), 9.3, p. 245 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=167), 7.5, p. 143 |
| 4.3 | **Decidir en grupo** | ¿Cómo junto opiniones de varios expertos? | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA271), 4.11, p. 271 | - |
| 4.4 | **Minimax y admisibilidad** | ¿Qué reglas nunca conviene usar, y por qué las bayesianas suelen salvarse? | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA308), cap. 5, p. 308 | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA253), 4.8, p. 253 · [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA388), cap. 6, p. 388 · [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA521), cap. 8, p. 521 |

**Hipótesis y modelos.** Sale de 4e (Pruebas de hipótesis). Al terminar puedes comparar explicaciones sin depender de un valor p.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 4.5 | **Hipótesis sin valor p** | ¿La diferencia es tan chica que da igual? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA335), cap. 12, p. 335 | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA297), cap. 11, p. 297 |
| 4.6 | 🟠 **Factor de Bayes a fondo** | ¿Por qué depende tanto de la priori, y cómo se calcula? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA265), cap. 10, p. 265 | [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 11, p. 389 · [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA74), 4.8, p. 74 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=303), cap. 12, p. 279 |
| 4.7 | **Promediar modelos** | ¿Y si no elijo uno, sino que los combino? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA289), 10.4, p. 289 | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA357), 11.11, p. 357 |

### 5. Regresión

**✅ [En el curso](../05-regresion):** **5a** Regresión lineal · **5b** Regresión bayesiana · **5c** Validar el modelo.

**Otro tipo de respuesta.** Sale de 5b (Regresión bayesiana). Al terminar puedes modelar una respuesta sí/no, un conteo, un orden o una categoría.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 5.1 | **Varias respuestas a la vez** | ¿Y si predigo dos cosas que están relacionadas? | [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC), cap. 10, p. 271 | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA278), 10.3, p. 278 · [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=82), 3.6, p. 72 |
| 5.2 | 🟠 **Dosis y respuesta** | ¿Qué dosis afecta a la mitad? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=84), 3.7, p. 74 | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA365), cap. 12, p. 365 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), 6.3, p. 203 |
| 5.3 | 🟠 **Logística y probit** Ⓜ️ | ¿Y si la respuesta es sí o no? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA621), cap. 21, p. 621 | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA181), cap. 8, p. 181 · [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=415), cap. 16, p. 405 · [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC&pg=PA193), cap. 8, p. 193 · [Correa](https://books.google.com/books?id=A8tMDwAAQBAJ), cap. 13, p. 183 |
| 5.4 | 🟠 **Poisson y conteos con demasiada variación** Ⓜ️ | ¿Y si cuento eventos y varían más de lo esperado? | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA287), cap. 11, p. 287 | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA703), cap. 24, p. 703 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 7, p. 229 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 8, p. 275 |
| 5.5 | **Categorías y órdenes** Ⓜ️ | ¿Y si la respuesta es una categoría o una escala de satisfacción? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA671), cap. 23, p. 671 | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA649), cap. 22, p. 649 · [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC&pg=PA217), 8.2, p. 217 · [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=433), 16.6, p. 423 |
| 5.6 | **Modelos no lineales** Ⓜ️ | ¿Y si la ciencia me da la fórmula de la curva? | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA259), 9.8, p. 259 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=481), cap. 19, p. 471 |

*Proyecto para cerrar:* predecir una respuesta sí/no con datos públicos y explicar cada coeficiente en probabilidades.

**Revisar y elegir el modelo.** Sale de 5c (Validar el modelo). Al terminar puedes decir si un modelo sirve y por qué lo prefieres a otro.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 5.7 | **Revisión predictiva** | ¿El modelo produce datos como los reales? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=151), cap. 6, p. 141 | [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 10, p. 341 · [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA288), 10.3, p. 288 · [Correa](https://books.google.com/books?id=A8tMDwAAQBAJ), cap. 11, p. 151 |
| 5.8 | **DIC, WAIC y validación cruzada** | ¿Cuál modelo predice mejor? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=175), cap. 7, p. 165 | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA267), cap. 10, p. 267 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), 11.11, p. 424 |
| 5.9 | **Regresión robusta** Ⓜ️ | ¿Qué distribución evita que un dato raro mueva la recta? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA477), cap. 17, p. 477 | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA449), cap. 16, p. 449 · [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=445), cap. 17, p. 435 |
| 5.10 | 🟠 **Regularizar** Ⓜ️ | ¿Qué priori evita que muchos coeficientes se disparen? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=377), 14.6, p. 367 | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA345), 11.8, p. 345 · [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA530), 18.3, p. 530 |
| 5.11 | **Selección de variables** Ⓜ️ | ¿Qué probabilidad tiene cada variable de estar en el modelo? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA536), 18.4, p. 536 | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA319), cap. 11, p. 319 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), 11.5, p. 405 |
| 5.12 | 🟠 **Calibración** | Si digo 80 %, ¿acierto 8 de cada 10 veces? | [Dawid (1982)](https://doi.org/10.1080/01621459.1982.10477856) | [Guo (2017)](https://arxiv.org/abs/1706.04599) · [caso en R](machine-learning-bayesiano.md#2-le-creo-al-modelo) |

*Proyecto para cerrar:* ajustar tres regresiones a los mismos datos, revisar qué falla en cada una y elegir con dos criterios distintos.

**Datos difíciles y causas.** Sale de 5b (Regresión bayesiana). Al terminar puedes usar mediciones imperfectas y decir qué no se puede concluir.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 5.13 | **Estudios observacionales y causas** | ¿Cuándo puedo decir que algo causa otra cosa? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=230), 8.6, p. 220 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=368), 14.3, p. 358 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=77), 3.4, p. 53 |
| 5.14 | 🟠 **Error de medición** Ⓜ️ | ¿Y si la variable X también se midió mal? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA375), cap. 13, p. 375 | - |
| 5.15 | **Regresión de supervivencia** Ⓜ️ | ¿Qué acelera o retrasa el evento? | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA325), cap. 13, p. 325 | - |

**Datos con grupos.** Sale de 5b (Regresión bayesiana) y 3c (Normal conjugada). Al terminar puedes darle una recta a cada grupo sin perder lo que comparten.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 5.16 | **Rankings y habilidad** | ¿Quién juega mejor? ¿Qué pregunta es más difícil? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=483), cap. 22, p. 459 | - |
| 5.17 | **Regresión jerárquica** Ⓜ️ | ¿Y si cada grupo tiene su propia recta? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA490), 17.3, p. 490 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=391), cap. 15, p. 381 · [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC&pg=PA231), cap. 9, p. 231 · [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA281), cap. 8, p. 281 · [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA244), 9.5, p. 244 |
| 5.18 | **Logística y Poisson con grupos** Ⓜ️ | ¿Y si además la respuesta es sí/no o un conteo? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=430), 16.4, p. 420 | [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), 9.3, p. 320 · [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA213), 8.5, p. 213 |
| 5.19 | **Medidas repetidas** Ⓜ️ | ¿Cómo analizo a las mismas personas en varias fechas? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA407), cap. 15, p. 407 | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA263), cap. 10, p. 263 |

### 6. Simulación

**✅ [En el curso](../06-computacionales):** **6a** Prioris no conjugadas · **6b** Monte Carlo · **6c** Muestreo de rechazo.

**Simular cualquier posterior.** Sale de 6b (Monte Carlo) y 6c (Muestreo de rechazo). Al terminar puedes obtener la posterior de casi cualquier modelo y saber si la simulación es de fiar.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 6.1 | 🟠 **Muestreo por importancia** | ¿Puedo simular de otra distribución y corregir con pesos? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=275), 10.4, p. 265 | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 10.1 · [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA193), 5.6, p. 193 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=581), cap. 27, p. 557 |
| 6.2 | 🟠 **MCMC: Gibbs y Metropolis** Ⓜ️ | ¿Cómo simulo si no conozco la forma de la posterior? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA143), cap. 7, p. 143 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=285), cap. 11, p. 275 · [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC), cap. 4, p. 77 · [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC&pg=PA107), cap. 5, p. 107 · [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA139), cap. 6, p. 139 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 2, p. 31 · [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 9 · [Correa](https://books.google.com/books?id=A8tMDwAAQBAJ), cap. 9, p. 103 · **[material completo](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html)** |
| 6.3 | 🟠 **Diagnosticar la convergencia** Ⓜ️ | ¿La cadena ya llegó a la posterior? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA175), cap. 7, p. 175 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=291), 11.4, p. 281 · [Lynch](https://books.google.com/books?id=JN0rPpEpw3IC&pg=PA131), cap. 6, p. 131 · [Correa](https://books.google.com/books?id=A8tMDwAAQBAJ), cap. 10, p. 129 · **[material completo](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html)** |
| 6.4 | 🟠 **JAGS y BUGS** Ⓜ️ | ¿Cómo escribo el modelo y dejo que el programa simule? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA193), cap. 8, p. 193 | [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 3, p. 83 · [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), cap. 4, p. 125 · [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA202), cap. 8, p. 202 · **[material completo](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-jags.html)** |
| 6.5 | **Stan y Monte Carlo hamiltoniano** Ⓜ️ | ¿Y si Gibbs avanza muy lento? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA399), cap. 14, p. 399 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=303), cap. 12, p. 293 · [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=599), apéndice C, p. 589 |
| 6.6 | **Saltar entre modelos (RJMCMC)** Ⓜ️ | ¿Puede la cadena cambiar de número de parámetros? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA168), 6.6, p. 168 | [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), 11.9, p. 420 · [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 10.5 |

*Proyecto para cerrar:* programar Metropolis en R para un problema de la práctica, repetirlo en JAGS y comparar con la respuesta exacta.

**Aproximar sin simular tanto.** Sale de 6a (Prioris no conjugadas). Al terminar puedes obtener una respuesta rápida cuando simular tarda demasiado.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 6.7 | 🟠 **Teoría con muestras grandes** | ¿Cuándo la posterior se parece a una normal? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=93), cap. 4, p. 83 | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA60), 3.6, p. 60 · [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA176), 5.3, p. 176 |
| 6.8 | 🟠 **EM y aumento de datos** | ¿Ayuda inventar una variable que no se ve? | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), 9.2 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=330), 13.4, p. 320 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=277), cap. 11, p. 253 · [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA195), 7.5, p. 195 · [Casella](https://books.google.com/books?id=LhgFEQAAQBAJ), 7.2.4, p. 326 |
| 6.9 | **Inferencia aproximada: variacional y ABC** | ¿Qué hago si simular tarda demasiado o no puedo escribir la verosimilitud? | [Lee](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), cap. 10 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=321), cap. 13, p. 311 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=609), cap. 28, p. 585 · [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA163), cap. 5, p. 163 |

### Machine learning

Continúa los capítulos 1, 2, 3 y 5.

**Supervisado: hay una respuesta conocida.** Sale de 1a (Teorema de Bayes) y 5b (Regresión bayesiana). Al terminar puedes clasificar y predecir sabiendo cuánta duda queda.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 7.1 | 🟠 **Naive Bayes** | ¿Cómo clasifico con el teorema del capítulo 1? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=265), cap. 10, p. 241 | [caso en R](machine-learning-bayesiano.md#1-clasificar-correo-no-deseado) |
| 7.2 | 🟠 **Clasificación bayesiana** | ¿Qué gana un clasificador si conoce su incertidumbre? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=405), cap. 18, p. 381 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=327), cap. 13, p. 303 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=341), cap. 14, p. 317 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=375), cap. 16, p. 351 · [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=383), cap. 17, p. 359 · [caso en R](machine-learning-bayesiano.md#2-le-creo-al-modelo) |
| 7.3 | **Vecinos más cercanos** ⚪ | ¿A qué se parece este caso nuevo? La versión con priori: 9.9 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=341), cap. 14, p. 317 | - |
| 7.4 | **Vectores de soporte y de relevancia** | ¿Qué gana la RVM, que pone una priori, frente a la SVM, que es clásica? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=412), 18.1, p. 388 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=397), 17.5, p. 373 |
| 7.5 | **Clasificar con procesos gaussianos** | ¿Y si no sé qué forma tiene la frontera? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=434), 19.5, p. 410 | - |
| 7.6 | **Mezcla de expertos** | ¿Qué modelo conviene en cada zona, y con qué probabilidad? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=454), 20.4, p. 430 | - |
| 7.7 | **Discriminante de Fisher** ⚪ | ¿Qué combinación separa mejor los grupos? La versión con priori: 7.2 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=375), 16.2, p. 351 | - |
| 7.8 | **Aprender con pocas etiquetas** | ¿Y si casi nadie etiquetó los datos? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=330), 13.1, p. 306 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=454), 20.3, p. 430 |

*Proyecto para cerrar:* entrenar un filtro de correo no deseado con Naive Bayes, compararlo con otros dos clasificadores y ver si sus probabilidades son creíbles.

**No supervisado: nadie dio la respuesta.** Sale de 2g (Mixturas de prioris) y 3d (Multinomial). Al terminar puedes encontrar grupos y resumir variables que nadie etiquetó.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 7.9 | **Factores y componentes** | ¿Puedo resumir muchas variables en pocas, si las pocas tienen priori? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=467), cap. 21, p. 443 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=347), cap. 15, p. 323 |
| 7.10 | 🟠 **Mezclas** Ⓜ️ | ¿Hay subgrupos que nadie registró? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=529), cap. 22, p. 519 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=441), cap. 20, p. 417 · [caso en R](machine-learning-bayesiano.md#3-grupos-que-nadie-registró) |
| 7.11 | **Temas en textos** Ⓜ️ | ¿De qué hablan miles de documentos? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=457), 20.6, p. 433 | - |
| 7.12 | **Detectar casos raros** | ¿Qué tan probable es este caso según la predictiva? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=329), 13.1, p. 305 | - |
| 7.13 | **Separar señales mezcladas** | ¿Qué priori sobre las señales permite separarlas? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=478), 21.6, p. 454 | - |
| 7.14 | **Descomponer tablas** ⚪ | ¿Qué patrones forman una tabla de conteos? La versión con priori: 7.11 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=360), 15.6, p. 336 | - |
| 7.15 | **Comunidades en una red** | ¿Qué grupos de personas se conectan más entre sí? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=458), 20.6, p. 434 | - |

*Proyecto para cerrar:* buscar cuántos grupos hay en una base de clientes simulada.

**Recomendar y aprender actuando.** Sale de 2a (Bernoulli) y 4a (Pérdida esperada). Al terminar puedes elegir la siguiente acción mientras todavía aprendes.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 7.16 | **Sistemas de recomendación** ⚪ | ¿Qué le gustaría a esta persona, si vio pocas cosas? Con priori, los factores: 7.9 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=359), 15.5, p. 335 | - |
| 7.17 | 🟠 **Aprendizaje por refuerzo** | ¿Cómo decido mientras la posterior todavía cambia? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=178), 7.9, p. 154 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=167), 7.5, p. 143 · [caso en R](machine-learning-bayesiano.md#4-aprender-mientras-vendes) |
| 7.18 | **Aprender en línea** | ¿Puede la posterior de hoy ser la priori de mañana? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=329), 13.1, p. 305 | - |
| 7.19 | **Aprendizaje activo** | ¿Qué dato reduce más la duda de mi posterior? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=329), 13.1, p. 305 | - |

### Diseños experimentales

Continúa el capítulo 4: diseñar es decidir.

**Diseñar el experimento.** Sale de 4a (Pérdida esperada) y 1c (Predictiva posterior). Al terminar puedes diseñar un experimento y decir cuántos datos pedir.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 8.1 | **Cómo se recogieron los datos** | ¿Cuándo debe entrar en el modelo la forma de recoger los datos? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=207), cap. 8, p. 197 | - |
| 8.2 | 🟠 **Tamaño de muestra** | ¿Cuántos datos necesito para que la posterior sea tan precisa como quiero? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA359), cap. 13, p. 359 | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA136), 5.4, p. 136 · [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA435), 7.2, p. 435 · [caso en R](diseno-de-experimentos.md#1-cuántos-datos-pido) |
| 8.3 | 🟠 **Bloques y cuadrado latino** | ¿Cómo separo la variación del terreno dentro de la posterior? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=226), 8.4, p. 216 | [caso en R](diseno-de-experimentos.md#2-las-parcelas-no-son-iguales) |
| 8.4 | 🟠 **Diseños factoriales** Ⓜ️ | ¿Qué probabilidad hay de que el efecto de un factor dependa del otro? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA583), cap. 20, p. 583 | [caso en R](diseno-de-experimentos.md#3-dos-factores-a-la-vez) |
| 8.5 | **Parcelas divididas** Ⓜ️ | ¿Cómo pongo en el modelo un error para cada tamaño de parcela? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA610), 20.5.2, p. 610 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=408), 15.7, p. 398 |
| 8.6 | **Diseño cruzado** Ⓜ️ | ¿Y si cada persona prueba los dos tratamientos y tiene su propio efecto? | [Ntzoufras](https://books.google.com/books?id=1yZnwnOxXsEC), 9.3.1, p. 321 | - |
| 8.7 | 🟠 **Elegir la siguiente medición** | ¿Dónde mido ahora para aprender más? | [Lindley (1956)](https://doi.org/10.1214/aoms/1177728069) | [Rainforth (2024)](https://doi.org/10.1214/23-sts915) · [caso en R](diseno-de-experimentos.md#4-medir-de-a-pocos-y-elegir-la-siguiente) |

*Proyecto para cerrar:* planear un ensayo con bloques, simularlo y ver cuántas veces elige bien.

**Pruebas A/B, y qué hacer si algo falla.** Sale de 2a (Bernoulli) y 4e (Pruebas de hipótesis). Al terminar puedes comparar dos versiones, decidir cuándo parar y reconocer una prueba rota.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 8.8 | 🟠 **Experimento al azar y prueba A/B** | ¿La versión B es mejor que la A, y por cuánto? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA468), 16.3, p. 468 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=224), 8.4, p. 214 · [caso en R](bayes-experimentos-no-parametrica.md#ejemplo-b-es-mejor-que-a) |
| 8.9 | 🟠 **Pruebas secuenciales** | ¿Puedo ir mirando los datos y parar antes? | [Kruschke](https://books.google.com/books?id=FzvLAwAAQBAJ&pg=PA383), 13.3, p. 383 | [Berger](https://books.google.com/books?id=oY_x7dE15_AC&pg=PA432), cap. 7, p. 432 · [caso en R](bayes-experimentos-no-parametrica.md#puedo-mirar-antes-de-terminar) |
| 8.10 | 🟠 **Pocos datos: usar pruebas pasadas** | ¿Le creo a una mejora enorme con poca gente? | [Mudd (2026)](https://arxiv.org/abs/2603.12867) | [caso en R](ab-cuando-algo-falla.md#2-pocos-datos-y-un-resultado-dudoso) |
| 8.11 | 🟠 **Reparto roto** | ¿Qué probabilidad hay de que el reparto esté roto? | [Fabijan (2019)](https://doi.org/10.1145/3292500.3330722) | [caso en R](ab-cuando-algo-falla.md#1-se-rompió-el-reparto) |
| 8.12 | **Grupos que se afectan** Ⓜ️ | ¿Y si un grupo influye en el otro, o no usan lo asignado? | [Ohnishi (2024)](https://doi.org/10.1214/22-ba1347) | - |
| 8.13 | 🟠 **Lanzar sin grupo de control** Ⓜ️ | ¿Qué habría pasado sin el cambio? | [Brodersen (2015)](https://doi.org/10.1214/14-aoas788) | [caso en R](ab-cuando-algo-falla.md#3-lanzaste-a-todos-sin-grupo-de-control) |

*Proyecto para cerrar:* simular una prueba A/B que se detiene por precisión y medir cuántas veces se equivoca.

### No paramétrica

Continúa los capítulos 2, 4 y 5, y el curso de No Paramétrica.

**Tus pruebas, en versión bayesiana.** Sale de 4e (Pruebas de hipótesis) y 3d (Multinomial). Al terminar puedes responder con una posterior lo que hoy respondes con un valor p.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 9.1 | **Tablas de conteos (χ²)** | ¿Dos variables categóricas están relacionadas? | [Gunel (1974)](https://doi.org/10.2307/2334738) | - |
| 9.2 | **Bondad de ajuste** | ¿Los datos siguen la distribución que supongo? | [Berger y Guglielmi (2001)](https://doi.org/10.1198/016214501750333045) | - |
| 9.3 | **Wilcoxon bayesiano** | ¿Cambió la mediana entre el antes y el después? | [Benavoli (2014)](https://proceedings.mlr.press/v32/benavoli14.html) | - |
| 9.4 | 🟠 **Mann-Whitney bayesiano** Ⓜ️ | ¿Un grupo tiende a tener valores mayores? | [Van Doorn (2020)](https://doi.org/10.1080/02664763.2019.1709053) | [caso en R](bayes-experimentos-no-parametrica.md#ejemplo-la-misma-pregunta-de-las-dos-formas) |
| 9.5 | **Comparar dos distribuciones** | ¿Los dos grupos son iguales en todo, no solo en el centro? | [Holmes (2015)](https://doi.org/10.1214/14-ba914) | - |
| 9.6 | **Comparar varias muestras** | ¿Y si son tres grupos o más, como en Kruskal-Wallis? | [Chen y Hanson (2014)](https://doi.org/10.1016/j.csda.2012.11.003) | - |
| 9.7 | 🟠 **Bootstrap bayesiano** | ¿Cómo obtengo una posterior sin suponer una distribución? | [Rubin (1981)](https://doi.org/10.1214/aos/1176345338) | [caso en R](bayes-experimentos-no-parametrica.md#ejemplo-la-misma-pregunta-de-las-dos-formas) |

*Proyecto para cerrar:* resolver un problema de cada clase de No Paramétrica de las dos formas y comparar.

**Sin suponer la forma.** Sale de 3d (Multinomial) y 5b (Regresión bayesiana). Al terminar puedes poner una priori sobre una distribución o una curva entera.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 9.8 | **Procesos de Dirichlet** Ⓜ️ | ¿Y si no sé cuántos grupos hay? | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA385), cap. 15, p. 385 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=555), cap. 23, p. 545 |
| 9.9 | **Procesos gaussianos** | ¿Puedo poner una priori sobre una función entera? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=423), cap. 19, p. 399 | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=511), cap. 21, p. 501 |
| 9.10 | **Splines** | ¿Qué priori hace que una curva sea suave? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=497), cap. 20, p. 487 | [Christensen](https://books.google.com/books?id=PBnSBQAAQBAJ&pg=PA402), 15.2, p. 402 |
| 9.11 | **Sumar árboles (BART)** Ⓜ️ | ¿Y si la relación tiene saltos y combinaciones raras? | [Chipman (2010)](https://arxiv.org/abs/0806.3286) | - |

### Series de tiempo

Continúa los capítulos 5 y 6.

**Modelar y pronosticar.** Sale de 2b (Normal: varianza conocida), 5b (Regresión bayesiana) y 1c (Predictiva posterior). Al terminar puedes seguir algo que cambia y pronosticarlo con su incertidumbre.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 10.1 | 🟠 **Modelos autorregresivos** ⚪ | ¿Cuánto depende el valor de hoy del de ayer? Con priori: regresión, capítulo 5 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=523), 24.2, p. 499 | [caso en R](series-de-tiempo-bayesianas.md#4-qué-modelo-pronostica-mejor) |
| 10.2 | **Modelos lineales dinámicos** | ¿Y si los coeficientes cambian con el tiempo? | [Migon](https://books.google.com/books?id=PRwbBAAAQBAJ&pg=PA302), 8.5, p. 302 | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=521), cap. 24, p. 497 |
| 10.3 | 🟠 **Filtro de Kalman** | ¿Cómo actualizo la posterior de una posición con cada medida? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=528), 24.4, p. 504 | [caso en R](series-de-tiempo-bayesianas.md#2-seguir-un-nivel-que-cambia) |
| 10.4 | 🟠 **Estacionalidad** | ¿Qué priori describe lo que se repite cada semana o cada año? | [Gelman](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf#page=515), 21.2, p. 505 | [caso en R](series-de-tiempo-bayesianas.md#1-pronosticar-con-tendencia-y-estacionalidad) |
| 10.5 | **Volatilidad (ARCH y GARCH)** Ⓜ️ | ¿Y si lo que cambia es la variación? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=526), 24.2, p. 502 | - |
| 10.6 | 🟠 **Backtesting** | ¿Mi predictiva habría acertado antes? | [Bürkner (2020)](https://doi.org/10.1080/00949655.2020.1783262) | [Li (2011)](https://doi.org/10.1145/1935826.1935878) · [caso en R](ab-cuando-algo-falla.md#4-backtesting-probar-con-el-pasado) |

*Proyecto para cerrar:* pronosticar una serie mensual pública y comprobar cuántas veces el intervalo acierta.

**Detectar cambios.** Sale de 1a (Teorema de Bayes) y 4e (Pruebas de hipótesis). Al terminar puedes reconocer cuándo una serie cambió de comportamiento.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 10.7 | **Estados ocultos** | ¿Qué probabilidad tiene cada estado, si no lo veo? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=493), cap. 23, p. 469 | - |
| 10.8 | 🟠 **Cambios de régimen** | ¿Qué probabilidad hay de que el comportamiento haya cambiado? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=545), cap. 25, p. 521 | [caso en R](series-de-tiempo-bayesianas.md#3-cuándo-cambió-la-serie) |

### Más lejos del curso

Piden varios de los temas de arriba.

**Especializados.** Sale de 3c (Normal conjugada) y 5b (Regresión bayesiana). Al terminar puedes leer modelos de mapas, imágenes, pacientes y secuencias.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 11.1 | 🟠 **Redes de neuronas** ⚪ | ¿Cómo aprende secuencias una red? | [Barber](https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf#page=563), cap. 26, p. 539 | [caso en R](machine-learning-bayesiano.md#6-una-red-neuronal-que-duda) |
| 11.2 | **Mapas de enfermedades** Ⓜ️ | ¿Cómo digo en la priori que los distritos vecinos se parecen? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA430), cap. 16, p. 430 | - |
| 11.3 | **Análisis de imágenes** Ⓜ️ | ¿Qué priori ayuda a limpiar una imagen con ruido? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA444), 16.3, p. 444 | - |
| 11.4 | **Supervivencia con medidas repetidas** Ⓜ️ | ¿La evolución del paciente anuncia el evento? | [Lesaffre](https://books.google.com/books?id=WV7KVjEQnJMC&pg=PA424), 15.4, p. 424 | - |


<!-- /temas -->

## Los 12 libros

**Haz clic en el nombre de un libro, aquí o en las tablas de temas, para leerlo:**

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

### Para qué usar cada capítulo de cada libro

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
