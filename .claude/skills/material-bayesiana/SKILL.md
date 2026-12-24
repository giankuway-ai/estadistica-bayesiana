---
name: material-bayesiana
description: Cómo resolver los problemas del profesor de Estadística Bayesiana y construir el material completo de un capítulo (teoría, demostraciones, práctica resuelta, código R, diagramas, HTML para compartir). Úsala siempre que se trabaje en un capítulo de este curso, se resuelva o revise una pregunta de práctica o examen, se agreguen fotos de pizarra o se toque el material HTML, aunque no se mencione la skill.
---

# Material de Estadística Bayesiana

Antes de empezar, lee `lecciones.md` (en esta carpeta): errores ya cometidos y preferencias que fueron apareciendo.

## Cómo resuelve el profesor

- Etapas, siempre rotuladas y en este orden: **Variable** (con dominio, y la muestra `\underline{y}`) → **Dist. fundamental** → **F.V.** → **A priori** → **Posterior** → **Predictiva**.
- Colores fijos: fundamental azul (`\fu`), verosimilitud turquesa (`\ve`), priori naranja (`\ap`), posterior verde (`\po`), predictiva morado (`\pr`).
- Cada paso: qué queremos → de dónde partimos → reemplazar → tachar (diciendo por qué) → «Queda». Sin saltos de álgebra.
- Primero el enunciado completo, después la solución.
- Sin esperanza, varianza ni moda salvo que las pidan.

## Qué se recuerda y qué se deduce

El profesor da solo tres cosas: **diapositivas teóricas**, **su código R** y **las distribuciones de Gelman**.

- **Se recuerda** solo eso, con las funciones completas y en la notación del profesor. **Ninguna pregunta se queda sin recordatorio:**
  - distribuciones (claves de `scripts/distribuciones.py`);
  - fórmulas y definiciones de las diapositivas que se usan, con líneas `= título @ fórmula` (partir las largas con `gathered`, por el celular);
  - densidades propias del problema, rotuladas «la del enunciado»;
  - **su código**, tal cual está en `codigo.R`, aunque sea de otro capítulo (rotulado). Si no dio código para el tema, una línea `~ aviso`.
- Nunca el resultado al que hay que llegar, ni funciones que no estén en su material.
- **Se deduce** dentro de la solución todo lo demás, marcado «No está en las diapositivas: se deduce». En el cap. 2: t de Student, Pareto, beta prima y F. La t, si no está en las diapositivas del capítulo, va como 💡 pista.
- Toda solución desarrolla la posterior (priori × verosimilitud) y, si la piden, la predictiva con la integral resuelta. Nunca «por ser conjugada» ni «la integral es…». También en los ejemplos de clase.
- Las demostraciones de la teoría van completas, como en sus pizarras. Las transcripciones pueden traer signos o símbolos mal: rehacer el álgebra, no copiarla.
- Jeffreys se pide desarrollada: fundamental → log → todas las derivadas primeras y segundas (también cruzadas) → esperanza que se usa → J → determinante → raíz → ¿propia o impropia? Distinguir matriz de independencia.
- Las tablas resumen solo en la teoría, con la nota «para estudiar; en el examen no se puede dar por sabida».

## Código R

El profesor comparte su código y espera que se **adapte**, no que se escriba uno nuevo.

- En el recordatorio: su código tal cual (solo se quita `windows()`).
- En la solución: el mismo código con los datos del problema y `# cambia:` en cada línea que difiere.
- Ejecutar cada bloque y pegar la salida como `#> valor`.
- El cap. 1 no tiene `codigo.R`. El cap. 4 necesita `TeachingDemos` y `fastGraph` (ya instalados).

## Fuentes y verificación

- Las prácticas y pizarras pueden estar mal resueltas: recalcular en R y marcar las diferencias.
- El texto extraído de un PDF puede perder signos menos y fórmulas: confirmar con el PDF o el código.
- Fotos y capturas se transcriben con la skill `delegar` (ver sus reglas de datos sensibles).

## Archivos de un capítulo (`material/<cap>/`)

| Archivo | Contenido |
|---|---|
| `teoria-complemento.md` | mapa del capítulo, secuencia, temas explicados, tablas resumen |
| `apuntes-revisados.md` | teoría y ejemplos de clase, con fotos (`<!-- en-practica -->` excluye del material completo) |
| `practica-resuelta.md` | todas las preguntas, con recordatorio y `💡 Pistas` |
| `trabajo/retos.json` | modo «resolverla yo»: `[color, nombre, consigna, correcta, [[mala, porqué]]]`; dentro de `$…$` usar `\lt` |
| `diagramas/` | SVG generados por `scripts/graficos/diagramas.py` |

Bloques propios: `:::paso <f|v|a|p|r|n> Título` (`? qué queremos`, `+ renglón`), `:::dist` (`Rol @ clave @ variable @ parámetros`, `= título @ fórmula`, `~ aviso`, y al final un bloque de código) y chips `[[f texto]]`.

## Teoría que se entiende

Abrir con un **mapa del capítulo** que muestre cómo se conectan los subtemas (angosto, legible en celular) y, si se puede, un mismo ejemplo respondiendo todas las preguntas. Luego el puente entre temas (cap. 4: estimar y probar son decidir). Cada tema de las diapositivas tiene su apartado propio (no una sola línea). Al inicio de cada uno, el camino en chips. Después de cada resultado, qué significa (casos límite, números de un ejemplo). Diagrama cuando la forma explica algo: calculado con datos reales, colores de etapa; si es ilustrativo, decirlo.

## Construir y comprobar

```bash
uv run scripts/graficos/diagramas.py            # si cambiaron los diagramas
uv run python scripts/armar_super.py
uv run python scripts/ver_apuntes.py
uv run python scripts/hacer_inicio.py
uv run scripts/compartir.py            # archivo único en compartir/
uv run --with playwright scripts/comprobar.py 04-inferencia   # nombre completo de la carpeta
```

Se espera: 0 errores (incluye comandos inexistentes como `\ley`), sin texto crudo, todos los pasos de «resolver» completos y el mismo número de apartados que antes (o la diferencia explicada). Mirar capturas en computadora y a 390 px de ancho, y el botón de recordatorio dentro de «Resolverla yo».

## Cerrar un capítulo

Terminar uno (celular incluido) antes de pasar al siguiente. Commit con mensaje claro; antes de subir, mostrar los archivos y esperar el visto bueno.

## Aprender de cada capítulo

Cuando el usuario corrija algo o aparezca un patrón nuevo del profesor, anótalo **en el momento** en `lecciones.md` (fecha, qué y por qué). Si una lección se vuelve regla general, pásala a este archivo y bórrala de allí. Dile al usuario en una línea qué se anotó.

## Publicar los archivos para descargar

Están en el Release `material` del repositorio público. Tras regenerarlos, y con el visto bueno del usuario:

```bash
gh release upload material compartir/*.html compartir/libros/*.html --clobber
```
