# Scripts

Se ejecutan desde la raíz del repositorio, en este orden. Para estudiar no hacen falta.

| Paso | Script | Qué hace |
|---|---|---|
| 1. Leer | `transcribir.py` | pasa cada foto a texto en `transcripciones/` |
| | `armar_apuntes.py` | las ordena por capítulo en `trabajo/apuntes-clase.md` |
| | `convertir_teoria.py` | saca el texto de las diapositivas |
| 2. Armar | `armar_super.py` | une teoría, apuntes y práctica |
| | `armar_libros.py` | ejecuta en R los ejercicios de libros y los temas extra |
| | `correr_python.py` | ejecuta el Python de las soluciones, escribe sus salidas y avisa si un número no coincide con el de R |
| 3. Generar | `ver_apuntes.py` | crea las páginas HTML |
| | `compartir.py` | un archivo por capítulo, sin internet, en `compartir/` |
| | `hacer_inicio.py` | crea `inicio.html`, el índice en la PC |
| 4. Comprobar | `comprobar.py` | busca errores en las páginas |

De apoyo: `distribuciones.py` (recordatorios), `correr.R` (JAGS), `paginas-libros.json` y `fuentes-libros.md` (citas).

## `graficos/`

| Script | Qué dibuja |
|---|---|
| `banner.py`, `animaciones.py` | la portada y una animación por capítulo |
| `temas.py` → `mapa.py` | el mapa y las tablas de [Más allá del sílabo](../material/mas-alla/README.md) |
| `inventario.py` | cuánto hay para estudiar en cada capítulo; cuenta los archivos, así que hay que correrlo al sumar material |
| `ab.py` | diseño, pruebas A/B, machine learning y series |
| `frontera.py` | los papers |
| `proceso.py` | cómo se construyó |
| `diagramas.py`, `diagramas_mcmc.py`, `diagramas_jags.py` | los diagramas de los capítulos y los temas extra |
