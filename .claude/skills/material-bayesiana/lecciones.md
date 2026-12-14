# Lecciones

## Preferencias del usuario (2026-12-13)
- Un solo botón por pregunta: recordatorio → esquema → pistas → cómo empieza cada paso → solución.
- En «resolverla yo» un error no reinicia: solo se sigue.
- Para compartir sirve el archivo único de `compartir/`; la versión en Markdown para GitHub no gustó.
- En el cap. 2 pidió reforzar Jeffreys, mixturas y casos de la normal, con diagramas.

## Trampas técnicas
- En R, `ppareto` queda tapado por `LaplacesDemon`: usar `extraDistr::ppareto`.
- En bloques de código dentro de un `.md`, una línea que empieza con `##` se toma como título y corta la sección: salida con `#>` y comentarios con un espacio delante.
- Al reemplazar un tramo de apuntes, comparar los títulos antes y después (una vez se perdió el Ejemplo 7).
- Los chips solo aceptan las letras f, v, a, p, r, n.
- Una tabla de 4 o más columnas hace que la foto pase debajo del texto.
- Las fotos originales tienen nombres y notas de alumnos: nunca se suben; en la copia para compartir revisar que no salgan compañeros (`RECORTAR` en `compartir.py`).

## Pendiente de confirmar
- El modo «resolverla yo» del cap. 2 elige t o Pareto directamente, sin pasar por la deducción.

## Capítulo 3 (2026-12-13)
- En `:::dist`, la escala de una t se escribe `\sqrt{s^2/n}` (la notación la muestra al cuadrado; `s/\sqrt{n}` salía como `s/n`). Para grados de libertad `n-1` usar ν y decir cuánto vale.
- La práctica de haplotipos se resuelve con los 3591 portadores, no con los 29474 genotipados; la priori de la pizarra es inconsistente.
- La hoja escribe GI para la precisión en la pregunta 14: es Gamma.
- La marginal Dirichlet y la predictiva con priori conjugada no están en las diapositivas: se deducen.
- En la multinomial la pizarra usa J de 3×3; con la restricción es 2×2 y da la misma priori: mostrar las dos.

## Capítulo 4 (2026-12-13)
- El código del profesor usa `TeachingDemos` (`hpd`) y `fastGraph`: instalados en la librería de usuario de R. `windows()` se quita.
- Recalcular en R encontró cosas del enunciado que se avisan dentro de la solución: P5 (el «riesgo de Bayes» 77.8 es el de la muestra observada; el estricto es ~18.7), P7 (0.1/300000 debe ser 0.1/30000), P17 (dice media 4 con datos cercanos a 5; se usa 4), P21 (son 4 mil horas).
- En P2 la tabla viene como f(θ | y), al revés que las demás.
- La Pareto como priori no está en las diapositivas del cap. 4 ni en Gelman: se indica en las pistas que su función la da la pregunta 17 de la práctica 1.
- Odds posterior y factor de Bayes pueden apuntar distinto (P18, P19, P21): decidir con la probabilidad posterior y explicar qué dice B.
- En `retos.json` un `<` pegado a una letra rompe la fórmula: dentro de `$…$` usar `\lt`.
- `comprobar.py` recibe el nombre completo de la carpeta (`04-inferencia`).
- El usuario quiere ver **cómo se conectan los subtemas**: abrir la teoría con un mapa del capítulo (angosto, legible en celular) y un mismo ejemplo respondiendo todas las preguntas; luego un puente entre temas (cap. 4: estimar y probar son decidir).
- **Ninguna pregunta se queda sin recordatorio.** Además de las distribuciones lleva las fórmulas y definiciones de las diapositivas que se usan (líneas `= título @ fórmula` dentro de `:::dist`); si la densidad es propia del enunciado, se pone como «la del enunciado». Nunca el resultado que hay que demostrar. Partir las fórmulas largas con `gathered` (celular).
- Un comando inexistente (`\ley`, por pegar `\le` con la variable) sale en rojo y no cuenta como error de MathJax: `comprobar.py` ahora lo detecta. En las plantillas de `distribuciones.py`, dejar espacio antes de `«v»`.
- **Todo recordatorio trae el código del profesor** que sirve de base, tal cual está en `codigo.R` (aunque sea de otro capítulo, rotulado). Si no dio código para el tema, se dice con una línea `~ aviso` dentro de `:::dist`. El cap. 1 no tiene `codigo.R`.
