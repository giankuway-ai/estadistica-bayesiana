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
- Si el profesor acepta las tablas propias de Jeffreys y de pesos de mixtura (no están en sus diapositivas).
- El modo «resolverla yo» del cap. 2 elige t o Pareto directamente, sin pasar por la deducción.

## Capítulo 3 (2026-12-13)
- En `:::dist`, la escala de una t se escribe `\sqrt{s^2/n}` (la notación la muestra al cuadrado; `s/\sqrt{n}` salía como `s/n`). Para grados de libertad `n-1` usar ν y decir cuánto vale.
- La práctica de haplotipos se resuelve con los 3591 portadores, no con los 29474 genotipados; la priori de la pizarra es inconsistente.
- La hoja escribe GI para la precisión en la pregunta 14: es Gamma.
- La marginal Dirichlet y la predictiva con priori conjugada no están en las diapositivas: se deducen.
- Jeffreys multiparamétrica se pide desarrollada: fundamental, log, cada primera y segunda derivada (también la cruzada), la esperanza que se usa, J, determinante abierto, raíz y si es propia. Nunca saltar de la primera derivada a J.
- En la multinomial la pizarra usa J de 3×3; con la restricción es 2×2 y da la misma priori: mostrar las dos.
