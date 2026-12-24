# Cómo se construyó este repositorio

<picture>
<source media="(max-width: 600px)" srcset="../../assets/proceso-celular.svg">
<img src="../../assets/proceso.svg" width="100%" alt="Árbol de entradas, proceso y salidas, con siete etapas numeradas, del 11 al 24 de diciembre de 2026: leer las fotos, revisar los apuntes, resolver la práctica, armar los capítulos, ampliar con libros y animaciones, mapear lo que sigue y escribir los primeros temas del mapa. Cada una con lo que entra, el proceso y lo que sale. En el repositorio ya hay 7 animaciones, 6 apuntes revisados, 6 HTML de capítulo, 6 HTML de libros, 2 temas extra (MCMC y JAGS), 4 casos en R, una página de papers y un mapa. Al final, próximos pasos">
</picture>

**Lo que ya puedes abrir:** [los 6 capítulos y sus apuntes](../../README.md#capítulos) · [los 6 HTML de ejercicios de libros](../../README.md#material-extra) · los temas de [MCMC](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html) y [JAGS](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-jags.html) · [el mapa de 108 temas](../mas-alla/README.md) · [papers](../../README.md#papers) · [casos en R](../../README.md#más-allá-del-sílabo) · [todas las descargas](https://github.com/giankuway-ai/estadistica-bayesiana/releases/tag/material)

## Las entradas: nueve fuentes y qué aportó cada una

| Fuente | Qué aportó |
|---|---|
| 348 fotos de clase: pizarras, cuadernos y exámenes | los apuntes, la forma de resolver del profesor y las preguntas de examen |
| Diapositivas del profesor (6 capítulos, 84 páginas) | la teoría y los ejemplos |
| Prácticas dirigidas (6 hojas) | las preguntas resueltas paso a paso |
| Código en R del profesor (5 scripts) y 4 bases de datos | los cálculos, adaptados a cada problema |
| [Tabla de distribuciones](distribuciones-gelman.pdf) de Gelman | los recordatorios de cada distribución |
| [Gelman y otros (2014)](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf), [Lee (2012)](https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm) y sus dos solucionarios | los 182 ejercicios del [material extra](../../README.md#material-extra), citados con página |
| Otros [diez libros](../mas-alla/los-12-libros.md) | los temas y las páginas del mapa [Más allá del sílabo](../../README.md#más-allá-del-sílabo); Kruschke, Lynch y Ntzoufras, además, los temas de [MCMC](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html) y [JAGS](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-jags.html) |
| [Papers](../mas-alla/bayes-e-ia.md) | los 15 temas del mapa que no están en los libros |
| [Sílabo](silabo.pdf) del curso | qué entra en el curso y qué queda fuera |

Las fotos originales y los libros no están en el repositorio.

## Etapa por etapa: qué entró, cómo se procesó y qué salió

| Etapa | Entra | Cómo se procesó | Con qué | Sale |
|---|---|---|---|---|
| 1. Leer<br>11 al 13 dic | 348 fotos de clase | **Leer:** subir el contraste, quitar repetidas, pasar a texto y LaTeX, ordenar por capítulo | Gemini; [`transcribir.py`](../../scripts/transcribir.py), [`armar_apuntes.py`](../../scripts/armar_apuntes.py) | 215 fotos transcritas |
| 2. Revisar<br>11 al 14 dic | fotos transcritas, diapositivas, código en R, distribuciones | **Revisar:** rehacer el álgebra y recalcular las cifras | Claude y R; [`convertir_teoria.py`](../../scripts/convertir_teoria.py) | [apuntes revisados](../../README.md#capítulos), con teoría, ejemplos y exámenes |
| 3. Resolver<br>13 y 14 dic | prácticas, código en R, distribuciones | **Resolver:** seguir las etapas del profesor, con recordatorios y pistas | Claude y R; [`distribuciones.py`](../../scripts/distribuciones.py) | 135 preguntas resueltas |
| 4. Armar<br>13 y 14 dic; los libros, el 23 | apuntes, práctica y ejercicios | **Armar y comprobar:** unir todo, dibujar diagramas, generar el HTML y probarlo en computadora, celular y sin internet | Python; [`diagramas.py`](../../scripts/graficos/diagramas.py), [`armar_super.py`](../../scripts/armar_super.py), [`ver_apuntes.py`](../../scripts/ver_apuntes.py), [`comprobar.py`](../../scripts/comprobar.py), [`compartir.py`](../../scripts/compartir.py) | [12 archivos HTML](https://github.com/giankuway-ai/estadistica-bayesiana/releases/tag/material): 6 capítulos completos y 6 de libros |
| 5. Ampliar<br>23 dic | Gelman y Lee | **Adaptar:** reescribir en español, recalcular en R y citar la página | Claude y R; [`armar_libros.py`](../../scripts/armar_libros.py) | 182 [ejercicios de libros](../../README.md#material-extra) |
| 5. Ampliar<br>23 dic | diapositivas | **Animar:** dibujar ejemplos con las cifras del curso | Python; [`banner.py`](../../scripts/graficos/banner.py), [`animaciones.py`](../../scripts/graficos/animaciones.py) | 7 animaciones |
| 6. Mapear<br>23 y 24 dic | 12 libros, papers y sílabo | **Mapear:** ubicar cada capítulo de los libros en el curso o en un tema, sumar lo que solo está en papers y resolver casos | Claude, R y Python; [`temas.py`](../../scripts/graficos/temas.py), [`mapa.py`](../../scripts/graficos/mapa.py) | [mapa de 108 temas](../mas-alla/README.md), [4 casos en R](../../README.md#más-allá-del-sílabo) y [una página de papers](../mas-alla/bayes-e-ia.md) |
| 7. Profundizar<br>24 dic | mapa, código en R del profesor, Kruschke, Gelman, Lynch, Lee y Ntzoufras | **Escribir un tema:** partir de un ejemplo del curso con respuesta exacta, simularlo con el método nuevo y comparar | Claude, R y JAGS; [`armar_libros.py`](../../scripts/armar_libros.py), [`diagramas_mcmc.py`](../../scripts/graficos/diagramas_mcmc.py), [`diagramas_jags.py`](../../scripts/graficos/diagramas_jags.py) | [MCMC](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html), con 5 ejercicios de libros, y [JAGS](https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-jags.html), con 4 |

Las etapas 2 a 4 se repitieron capítulo por capítulo. Las fechas salen del historial de cambios.

**Próximos pasos, todavía sin hacer:** videos para YouTube, clips cortos para TikTok, llevar todo el material a un sistema de estudio y convertir los demás temas del mapa en material, empezando por el modelo jerárquico.

Este diagrama sale de [`proceso.py`](../../scripts/graficos/proceso.py).
