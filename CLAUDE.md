# Estadística Bayesiana: mapa del proyecto

Material del curso (UNALM) en seis capítulos. Responder en español. Antes de tocar un capítulo, usar la skill `material-bayesiana`.

## Dónde está cada cosa

| Busco | Está en |
|---|---|
| Cómo resuelve el profesor y cómo se arma el material | `.claude/skills/material-bayesiana/SKILL.md` y `lecciones.md` |
| Pendientes, en orden | `planes/por-hacer.md` |
| Plan de estudio (pendiente de rediseñar) | `planes/plan-de-estudio.md` |
| Mapa de temas fuera del sílabo y libros (las tablas y el SVG salen de `scripts/graficos/temas.py` con `scripts/graficos/mapa.py`) | `material/mas-alla/README.md` y `los-12-libros.md` |
| Qué significa cada símbolo, código, color y nombre (usar siempre estos) | `material/00-curso/como-leer.md` |
| Dudas para el profesor | `planes/dudas-para-el-profesor.md` |
| Sílabo, trabajo encargado, distribuciones de Gelman | `material/00-curso/` |
| Qué hace cada script | `scripts/README.md` (los de gráficos, en `scripts/graficos/`; dibujan en `assets/`) |
| Casos en R, papers y temas extra (MCMC, JAGS) | `material/mas-alla/` |
| Índice público y descargas | `README.md` (los HTML van en el Release `material`) |

Capítulos, en `material/<carpeta>/`: `01-introduccion`, `02-uniparametricos`, `03-multiparametricos`, `04-inferencia`, `05-regresion`, `06-computacionales`.

## Dentro de cada capítulo

A la vista, lo que se lee; en `trabajo/`, los textos de los que sale.

| Archivo | Qué es | ¿Se edita? |
|---|---|---|
| `teoria.pdf`, `trabajo/teoria.md` | diapositivas del profesor | no |
| `practica.pdf`, `trabajo/practica.md` | práctica dirigida | no |
| `codigo.R` | código del profesor (el cap. 1 no tiene) | no |
| `teoria-complemento.md` | secuencia, tablas y demostraciones | sí |
| `apuntes-revisados.md` | teoría y ejemplos de clase revisados | sí |
| `practica-resuelta.md` | práctica resuelta | sí |
| `trabajo/retos.json` | modo «Resolverla yo» | sí |
| `diagramas/` | SVG | se generan con `scripts/graficos/diagramas.py` |
| `trabajo/apuntes-clase.md` | transcripción sin revisar | se genera con `scripts/armar_apuntes.py` |
| `trabajo/libros-fuente.md` | ejercicios de Gelman y Lee, con R y citas `{G2.1}` `{L2.3}` | sí |
| `complemento-libros.md` | lo anterior con salidas de R y páginas | se genera con `scripts/armar_libros.py` |
| `material/mas-alla/trabajo/tema-X-fuente.md` | tema extra más allá del sílabo (`mcmc` y `jags`; este necesita JAGS y `rjags`) | sí |
| `material/mas-alla/tema-X.md` | lo anterior con salidas de R y páginas | se genera con `scripts/armar_libros.py X` |
| `super.md`, `*.html` | material armado | se generan |

`fotos/` tiene las originales, con nombres y notas: no se suben ni se comparten. Las que usa el material están en `fotos-revisados/`.

## Construir

```bash
uv run python scripts/armar_super.py   # une teoría, apuntes y práctica
uv run python scripts/armar_libros.py  # ejercicios de libros (o solo uno: 02)
uv run scripts/correr_python.py        # Python de las soluciones: salidas y comparación con R
uv run python scripts/ver_apuntes.py   # páginas HTML
uv run scripts/compartir.py            # un archivo por capítulo en compartir/
uv run --with playwright scripts/comprobar.py
```

Subir al repositorio o reemplazar las descargas: solo con el visto bueno del usuario.
