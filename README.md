<h1 align="center">Estadística Bayesiana</h1>

<p align="center"><img src="assets/banner.svg" width="100%" alt="La priori Beta(3, 7) se convierte en posterior a medida que llegan datos"></p>

<p align="center">Material del curso (UNALM) en seis capítulos: teoría, apuntes revisados y práctica resuelta paso a paso.</p>

<p align="center">
<a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/tag/material"><b>⬇️ Descargas</b></a> &nbsp;·&nbsp;
<a href="#material-extra"><b>📚 Material extra</b></a> &nbsp;·&nbsp;
<a href="material/00-curso/como-leer.md"><b>🔎 Cómo leer</b></a> &nbsp;·&nbsp;
<a href="#más-allá-del-sílabo"><b>🗺️ Mapa</b></a>
</p>

## En números

<!-- numeros -->
<a href="material/mas-alla/README.md#cuánto-hay-hecho">
<picture>
<source media="(max-width: 600px)" srcset="assets/numeros-celular.svg">
<img src="assets/numeros.svg" width="100%" alt="Práctica del profesor: 100 %, 107 de 107 preguntas, resueltas paso a paso; Soluciones sin dudas: 92 %, 125 de 135 soluciones, 10 esperan al profesor; Más allá del sílabo: 37 %, 40 de 108 temas empezados, 3 con tema extra completo. Además, 548 pasos en «Resolverla yo», 182 ejercicios de libros, 18 casos en R">
</picture>
</a>

<a href="material/mas-alla/README.md#cuánto-hay-hecho">
<picture>
<source media="(max-width: 600px)" srcset="assets/embudo-celular.svg">
<img src="assets/embudo.svg" width="100%" alt="Cascada de problemas resueltos: práctica del profesor +135, ejercicios de libros +182, en MCMC y JAGS +9, casos en R +18, esperan al profesor -10; quedan 334 sin dudas. Embudo del mapa: en el mapa 108, con algún material 40, con caso en R o más 25, con tema extra completo 3">
</picture>
</a>

<details>
<summary><b>Capítulo por capítulo</b>, y qué mide cada número</summary>

| Capítulo | Preguntas de la hoja | Soluciones con duda | Ejercicios de libros | Más allá del sílabo |
|---|---|---|---|---|
| [1. Introducción](material/01-introduccion/README.md) | 17 de 17 | - | 27 | 1 de 7 temas |
| [2. Un parámetro](material/02-uniparametricos/README.md) | 33 de 33 | - | 44 | 1 de 5 temas |
| [3. Varios parámetros](material/03-multiparametricos/README.md) | 16 de 16 | - | 30 | 3 de 6 temas |
| [4. Inferencia](material/04-inferencia/README.md) | 26 de 26 | 5 | 35 | 2 de 7 temas |
| [5. Regresión](material/05-regresion/README.md) | 4 de 4 | 2 | 21 | 6 de 19 temas |
| [6. Simulación](material/06-computacionales/README.md) | 11 de 11 | 3 | 25 | 6 de 9 temas |

- **Práctica del profesor:** preguntas de sus seis hojas que ya están resueltas.
- **Soluciones sin dudas:** las que no dependen de [preguntarle algo al profesor](planes/dudas-para-el-profesor.md). Hay 11 dudas abiertas, contando un examen y una diapositiva. Son más soluciones que preguntas porque en los capítulos 5 y 6 cada parte va por separado.
- **Más allá del sílabo:** temas del mapa con algo para leer aquí, aunque sea un solo ejercicio.
- **Cascada:** se lee de arriba abajo; cada barra empieza donde terminó la anterior, y la roja resta. Cuenta las 135 soluciones de la práctica, no las 107 preguntas.
- **Embudo:** cada nivel incluye a los de abajo. Donde más se angosta es donde más falta.

</details>
<!-- /numeros -->

## Capítulos

- **Descargar** guarda un HTML con la teoría, los apuntes, la práctica resuelta y «Resolverla yo». Funciona sin internet, en el celular o la PC.
- **Ejercicios de libros**: de Gelman y Lee, resueltos y citados con página.
- **Script**: el código en R del profesor.
- **Del curso**: [sílabo](material/00-curso/silabo.pdf) · [trabajo encargado](material/00-curso/trabajo-encargado.pdf) · [distribuciones](material/00-curso/distribuciones-gelman.pdf)

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-01-introduccion.html"><img src="assets/cap-1.svg" width="100%" alt="Barras: la priori por la verosimilitud da la posterior"></a>
<h3><a href="material/01-introduccion/README.md">1. Introducción</a></h3>
<p>Teorema de Bayes, posterior y predictiva · práctica 1</p>
<p><a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-01-introduccion.html"><b>⬇️ Descargar</b></a> · <a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-01-introduccion.html"><b>Ejercicios de libros</b></a></p>
<p><sub>Leer: <a href="material/01-introduccion/apuntes-revisados.md">Apuntes</a> · <a href="material/01-introduccion/teoria.pdf">Teoría</a> · <a href="material/01-introduccion/practica.pdf">Práctica</a> · sin script del profesor</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-02-uniparametricos.html"><img src="assets/cap-2.svg" width="100%" alt="La posterior normal se estrecha con cada dato"></a>
<h3><a href="material/02-uniparametricos/README.md">2. Modelos unipara&shy;métricos</a></h3>
<p>Conjugadas, Jeffreys, mixturas · práctica 2 y examen</p>
<p><a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-02-uniparametricos.html"><b>⬇️ Descargar</b></a> · <a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-02-uniparametricos.html"><b>Ejercicios de libros</b></a></p>
<p><sub>Leer: <a href="material/02-uniparametricos/apuntes-revisados.md">Apuntes</a> · <a href="material/02-uniparametricos/teoria.pdf">Teoría</a> · <a href="material/02-uniparametricos/practica.pdf">Práctica</a> · <a href="material/02-uniparametricos/codigo.R">Script</a></sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-03-multiparametricos.html"><img src="assets/cap-3.svg" width="100%" alt="Puntos simulados de la media y la varianza, con sus marginales"></a>
<h3><a href="material/03-multiparametricos/README.md">3. Modelos multipara&shy;métricos</a></h3>
<p>Normal, multinomial · práctica 3 y examen</p>
<p><a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-03-multiparametricos.html"><b>⬇️ Descargar</b></a> · <a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-03-multiparametricos.html"><b>Ejercicios de libros</b></a></p>
<p><sub>Leer: <a href="material/03-multiparametricos/apuntes-revisados.md">Apuntes</a> · <a href="material/03-multiparametricos/teoria.pdf">Teoría</a> · <a href="material/03-multiparametricos/practica.pdf">Práctica</a> · <a href="material/03-multiparametricos/codigo.R">Script</a></sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-04-inferencia.html"><img src="assets/cap-4.svg" width="100%" alt="Una línea baja hasta encerrar el 98 % de la posterior"></a>
<h3><a href="material/04-inferencia/README.md">4. Inferencia bayesiana</a></h3>
<p>Decisión, estimación, intervalos, hipótesis · práctica 4</p>
<p><a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-04-inferencia.html"><b>⬇️ Descargar</b></a> · <a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-04-inferencia.html"><b>Ejercicios de libros</b></a></p>
<p><sub>Leer: <a href="material/04-inferencia/apuntes-revisados.md">Apuntes</a> · <a href="material/04-inferencia/teoria.pdf">Teoría</a> · <a href="material/04-inferencia/practica.pdf">Práctica</a> · <a href="material/04-inferencia/codigo.R">Script</a></sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-05-regresion.html"><img src="assets/cap-5.svg" width="100%" alt="Rectas de la posterior y bandas del promedio y de una observación nueva"></a>
<h3><a href="material/05-regresion/README.md">5. Regresión bayesiana</a></h3>
<p>Regresión y datos atípicos · práctica 5</p>
<p><a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-05-regresion.html"><b>⬇️ Descargar</b></a> · <a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-05-regresion.html"><b>Ejercicios de libros</b></a></p>
<p><sub>Leer: <a href="material/05-regresion/apuntes-revisados.md">Apuntes</a> · <a href="material/05-regresion/teoria.pdf">Teoría</a> · <a href="material/05-regresion/practica.pdf">Práctica</a> · <a href="material/05-regresion/codigo.R">Script</a></sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-06-computacionales.html"><img src="assets/cap-6.svg" width="100%" alt="Puntos aceptados y rechazados bajo la curva propuesta"></a>
<h3><a href="material/06-computacionales/README.md">6. Métodos computa&shy;cionales</a></h3>
<p>Monte Carlo y rechazo · práctica 6</p>
<p><a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-capitulo-06-computacionales.html"><b>⬇️ Descargar</b></a> · <a href="https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-06-computacionales.html"><b>Ejercicios de libros</b></a></p>
<p><sub>Leer: <a href="material/06-computacionales/apuntes-revisados.md">Apuntes</a> · <a href="material/06-computacionales/teoria.pdf">Teoría</a> · <a href="material/06-computacionales/practica.pdf">Práctica</a> · <a href="material/06-computacionales/codigo.R">Script</a></sub></p>
</td>
</tr>
</table>

En las animaciones, cada etapa tiene su color: 🟠 a priori · 🔵 fundamental y datos · 🟢 posterior · 🟣 predictiva. Todos los símbolos y códigos: **[Cómo leer este repositorio](material/00-curso/como-leer.md)**.

## Material extra

Todo lo que va más allá del curso. No es material del profesor: úsalo como complemento.

### Ejercicios de libros

Son 182, de [Gelman y otros (2014)](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf) y de [Lee (2012)](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm), resueltos con las etapas del curso y comprobados en R:

[1. Introducción](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-01-introduccion.html) (27) · [2. Uniparamétricos](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-02-uniparametricos.html) (44) · [3. Multiparamétricos](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-03-multiparametricos.html) (30) · [4. Inferencia](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-04-inferencia.html) (35) · [5. Regresión](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-05-regresion.html) (21) · [6. Computacionales](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-libros-06-computacionales.html) (25)

### Temas extra

Un tema nuevo completo, con código en R y ejercicios resueltos:

- **[MCMC: Metropolis y Gibbs](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html).** Qué hacer cuando el muestreo de rechazo ya no alcanza y cómo saber si la simulación es confiable.
- **[JAGS](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-jags.html).** Un programa que se usa desde R: escribes la fundamental y la priori, y él simula la posterior.

### Casos en R

Situaciones resueltas con enfoque bayesiano:

- **[Diseño de experimentos](material/mas-alla/diseno-de-experimentos.md):** cuántos datos pedir, bloques, dos factores y elegir la siguiente medición.
- **[Cuando la prueba A/B no sale como esperabas](material/mas-alla/ab-cuando-algo-falla.md):** reparto roto, pocos datos, lanzar sin grupo de control y *backtesting*.
- **[Machine learning](material/mas-alla/machine-learning-bayesiano.md):** clasificar, saber si creerle al modelo, encontrar grupos, aprender mientras vendes, ajustar un modelo caro y una red neuronal que duda.
- **[Series de tiempo](material/mas-alla/series-de-tiempo-bayesianas.md):** pronosticar, seguir un nivel que cambia, encontrar cuándo cambió y comparar modelos. Con datos reales.

### Papers

<a href="material/mas-alla/bayes-e-ia.md">
<picture>
<source media="(max-width: 600px)" srcset="assets/papers-celular.svg">
<img src="assets/papers.svg" width="100%" alt="Línea de tiempo de papers de 1956 a 2026 en tres grupos: Bayes le sirve a la IA, la estadística bayesiana mejora, y Bayes para experimentar y comparar. En punteado, lo que los autores creen o proponen">
</picture>
</a>

**Cada paper, con su enlace, está en estas dos páginas:**

- **[Bayes e inteligencia artificial](material/mas-alla/bayes-e-ia.md):** los dos primeros grupos, con usos en medicina, robótica, agricultura y minería, y el ensayo de la vacuna de Pfizer.
- **[Experimentos, pruebas A/B y no paramétrica](material/mas-alla/bayes-experimentos-no-parametrica.md):** el tercer grupo, con la versión bayesiana de cada clase de [No Paramétrica](https://github.com/giankuway-ai/estadistica-no-parametrica).

<sub>En el gráfico, cada fila es un tema y avanza de izquierda a derecha; en el celular, de arriba abajo. Llega hasta 2026.</sub>

## Más allá del sílabo

<p align="center">
<a href="material/mas-alla/README.md">
<picture>
<source media="(max-width: 600px)" srcset="assets/mapa-celular.svg">
<img src="assets/mapa.svg" width="100%" alt="Mapa con 25 temas vistos en el curso y 108 para seguir: cada uno de los seis capítulos empieza con lo visto con el profesor, y otros bloques son para machine learning, diseños experimentales, no paramétrica, series de tiempo y temas más lejanos. Una M marca los que suelen necesitar MCMC">
</picture>
</a>
</p>

**Cómo leerlo:**

- **Placa cuadrada (2f):** visto con el profesor. **Círculo:** tema para seguir.
- **← 2f:** esa rama continúa el tema 2f del curso.
- **Círculo relleno:** ya tiene material aquí. **Vacío:** por ahora, solo el libro.
- **M:** suele necesitar MCMC. **Punteado:** clásico, sin priori, para comparar.

<details>
<summary><b>¿Qué libro uso para cada tema?</b> Los mismos bloques, con sus libros</summary>

**Cómo leerlo:** a la derecha de cada rama están sus libros, empezando por el que abre más temas; bajo el nombre, lo que puedes hacer al terminarla.

<a href="material/mas-alla/los-12-libros.md">
<picture>
<source media="(max-width: 600px)" srcset="assets/mapa-libros-celular.svg">
<img src="assets/mapa-libros.svg" width="100%" alt="Las ramas de cada capítulo, con sus libros y lo que puedes hacer al terminarlas">
</picture>
</a>

</details>

Son **108 temas**: 93 salen de recorrer todos los capítulos de 12 libros, y 15, de papers. Cada uno trae la pregunta que responde y por dónde empezar. **[Ver los temas, los recorridos según tu interés y los proyectos](material/mas-alla/README.md)**.

## Cómo se construyó

<a href="material/00-curso/como-se-construyo.md">
<picture>
<source media="(max-width: 600px)" srcset="assets/proceso-celular.svg">
<img src="assets/proceso.svg" width="100%" alt="Árbol de entradas, proceso y salidas, con siete etapas numeradas, del 11 al 24 de diciembre de 2026: leer las fotos, revisar los apuntes, resolver la práctica, armar los capítulos, ampliar con libros y animaciones, mapear lo que sigue y escribir los primeros temas del mapa. Cada una con lo que entra, el proceso y lo que sale. En el repositorio ya hay 7 animaciones, 6 apuntes revisados, 6 HTML de capítulo, 6 HTML de libros, 2 temas extra (MCMC y JAGS), 4 casos en R, una página de papers y un mapa. Al final, próximos pasos">
</picture>
</a>

[Las fuentes y cada etapa, en detalle](material/00-curso/como-se-construyo.md)

## Qué hay en cada carpeta

| Carpeta | Qué tiene |
|---|---|
| [`material/`](material) | todo lo que se lee: [el curso](material/00-curso/README.md), los seis capítulos y [más allá del sílabo](material/mas-alla/README.md) |
| [`planes/`](planes) | lo que falta: [por hacer](planes/por-hacer.md), [plan de estudio](planes/plan-de-estudio.md) y [dudas para el profesor](planes/dudas-para-el-profesor.md) |
| [`assets/`](assets) | los gráficos y las animaciones |
| [`scripts/`](scripts/README.md) | los programas que arman el material |
| [`transcripciones/`](transcripciones) | el texto de cada foto de clase, sin revisar |

Dentro de cada capítulo, `trabajo/` guarda los textos de los que salen las páginas: para estudiar no hace falta abrirla. Las fotos originales no se suben, porque tienen nombres y notas de alumnos.
