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

- **El profesor da solo tres cosas:** sus diapositivas teóricas, su código de referencia y las distribuciones de Gelman. Nada más: ni tablas resumen (conjugadas, Jeffreys, pesos de mixtura), ni apuntes, ni funciones de R que no estén en su código (se calcula con R básico a partir de la fórmula deducida).
- **Se recuerda** lo que aparece en las diapositivas del capítulo **y lo que está en la tabla de Gelman** (`material/00-curso/distribuciones-gelman.pdf`; el profesor la deja usar; la t es un caso aparte, ver abajo), con la función completa y en la notación del profesor.
- **Se deduce** dentro de la solución todo lo demás. Pareto, F y beta prima no están en ninguna de las dos. La t de Student está en Gelman, pero no se sabe con certeza cuándo el profesor deja usarla: **si no está en las diapositivas del capítulo, va como 💡 pista** (la forma que hay que reconocer), no en el recordatorio, y que el resultado es una t se demuestra.
- Aunque un resultado esté en las diapositivas (posterior conjugada, beta-binomial, binomial negativa), **cada solución lo desarrolla**: priori × verosimilitud para la posterior y la integral resuelta para la predictiva. Nunca «por ser conjugada» ni «la integral es…». También se demuestra en la teoría.
- Los ejemplos de clase de `apuntes-revisados.md` se desarrollan igual que la práctica (fue un olvido en el cap. 2).
- El recordatorio no lleva lo que solo sale en los apuntes ni resultados fuera de diapositivas y Gelman; el paso que los obtiene dice «No está en las diapositivas: se deduce».
- Las demostraciones de la teoría van completas, como en sus pizarras. Las transcripciones pueden traer signos o símbolos mal: rehacer el álgebra, no copiarla.
- **Jeffreys se pide desarrollada**, sobre todo con varios parámetros: fundamental → log → cada primera y segunda derivada (también la cruzada) → la esperanza que se usa → J → determinante abierto → raíz → ¿propia o impropia? Nunca saltar de la primera derivada a J. Distinguir la de la matriz de la que asume independencia.

## Código R

El profesor comparte su código (`codigo.R`) y espera que se **adapte**, no que se escriba uno nuevo.

- En el recordatorio: su código tal cual.
- En la solución: el mismo código con los datos del problema y `# cambia:` en cada línea que difiere.
- Ejecutar cada bloque y pegar la salida como `#> valor`.

## Fuentes y verificación

- Las prácticas y pizarras pueden estar mal resueltas: recalcular en R y marcar las diferencias.
- El texto extraído de un PDF puede perder signos menos y fórmulas: confirmar con el PDF o el código.
- Fotos y capturas se transcriben con la skill `delegar` (ver sus reglas de datos sensibles).

## Archivos de un capítulo (`material/<cap>/`)

| Archivo | Contenido |
|---|---|
| `teoria-complemento.md` | secuencia, tablas resumen |
| `apuntes-revisados.md` | teoría y ejemplos de clase, con fotos |
| `practica-resuelta.md` | todas las preguntas, con `💡 Pistas` |
| `retos.json` | modo «resolverla yo»: `[color, nombre, consigna, correcta, [[mala, porqué]]]` |
| `diagramas/` | SVG generados por `scripts/diagramas.py` |

Bloques propios: `:::paso <f|v|a|p|r|n> Título` (`? qué queremos`, `+ renglón`), `:::dist` (`Rol @ clave @ variable @ parámetros`, claves en `scripts/distribuciones.py`; admite un bloque de código al final) y chips `[[f texto]]`.

## Teoría que se entiende

Al inicio de cada tema, el camino en chips. Después de cada resultado, qué significa (tabla de casos límite, números de un ejemplo). Diagrama cuando la forma explica algo (priori frente a posterior, ancho de la predictiva, mixturas): calculado con datos reales, colores de etapa; si es ilustrativo, decirlo.

## Construir y comprobar

```bash
uv run scripts/diagramas.py            # si cambiaron los diagramas
uv run python scripts/armar_super.py
uv run python scripts/ver_apuntes.py
uv run scripts/compartir.py            # archivo único en compartir/
uv run python scripts/hacer_inicio.py  # página de inicio local
uv run --with playwright scripts/comprobar.py
```

Se espera: 0 errores, sin texto crudo, todos los pasos de «resolver» completos y el mismo número de apartados que antes (o la diferencia explicada). Mirar capturas en computadora y a 390 px de ancho.

## Cerrar un capítulo

Terminar uno (celular incluido) antes de pasar al siguiente. Commit con mensaje claro; antes de subir, mostrar los archivos y esperar el visto bueno.

## Aprender de cada capítulo

Cuando el usuario corrija algo o aparezca un patrón nuevo del profesor, anótalo **en el momento** en `lecciones.md` (fecha, qué y por qué). Si una lección se vuelve regla general, pásala a este archivo y bórrala de allí. Dile al usuario en una línea qué se anotó.

## Publicar los archivos para descargar

Están en el Release `material` del repositorio privado. Tras regenerarlos, y con el visto bueno del usuario:

```bash
gh release upload material compartir/*.html --clobber
```
