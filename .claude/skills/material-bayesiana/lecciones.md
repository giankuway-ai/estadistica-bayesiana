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
- Recalcular en R encontró cosas del enunciado que se avisan dentro de la solución: P5 (el «riesgo de Bayes» 77.8 es el de la muestra observada; el estricto es ~18.7), P7 (principal: 300000 en constante y exponente, riesgo −82 550; alternativa 30000), P17 (dice media 4 con datos cercanos a 5: resolver con ambas, la decisión cambia), P21 (son 4 mil horas).
- En P2 la tabla viene como f(θ | y), al revés que las demás.
- La Pareto como priori no está en las diapositivas del cap. 4 ni en Gelman: se indica en las pistas que su función la da la pregunta 17 de la práctica 1.
- Odds posterior y factor de Bayes pueden apuntar distinto (P18, P19, P21): decidir con la probabilidad posterior y explicar qué dice B.

## Capítulo 5 (2026-12-14)
- La diapositiva 7 pone √(1−hᵢᵢ) en z₁ y z₂; la deducción y `bayesresiduals` dan √hᵢᵢ. Se avisa en la solución; falta que el usuario lo consulte con el profesor.
- El enunciado dice PesoBebe y el archivo es `PasoBebe.txt`. En la foto del cable (3a) hay una respuesta calificada con 0: no usarla.
- En las salidas de R, `format(..., scientific = FALSE)` para coeficientes muy chicos.
- Partir desde el principio con `gathered` las fórmulas largas (verosimilitud, predictiva, resultados en caja): se revisa a 390 px con todo abierto.

## Capítulo 6 (2026-12-14)
- Errores de la hoja que se avisan en la solución: 3c moda es 3 (dice 2); 5 usa 0.5 como tasa aunque dice «escala»; 5c límite inferior 0.494 (dice 0.942); 9 la densidad no integra 1 (sería y²); 9c: 3988 y 0.43 salen con la posterior del Ejemplo 23 y m = 2; lo correcto usa m ≥ 11.34.
- En el muestreo de rechazo comprobar siempre max(f/g) antes de usar m.
- En las opciones de `retos.json`, `<` y `>` dentro de `$…$` siempre como `\lt` `\gt`.
- Geométrica, Rayleigh y Cauchy no salen con ese nombre en Gelman: se presentan como caso de binomial negativa, Weibull y t.
- Las densidades de los recordatorios llevan el dominio en una segunda línea (celular).

## Celular (2026-12-14)
- `ver_apuntes.py` parte o encoge las fórmulas anchas **solo cuando entran en pantalla**. Para medir en celular hay que desplazarse por toda la página a 390 px antes de comparar `scrollWidth` con `clientWidth`; medir sin desplazarse da cientos de falsas alarmas. La columna «anchas» de `comprobar.py` tampoco sirve para esto.
- Se espera: 0 fórmulas por deslizar. Vigilar las que quedan por debajo del 75 % del tamaño y partirlas en la fuente con `gathered` si cuesta leerlas.

## Revisión completa (2026-12-21)
- `rdirichlet` de `extraDistr` y de `LaplacesDemon` dan valores distintos con la misma semilla; las respuestas del profesor salen con `extraDistr`.
- El recordatorio no debe traer el resultado pedido ni código de otro modelo.
- Los avisos `> [!warning]` se pierden en el HTML: escribirlos como párrafo con ⚠️.

## Ejercicios de libros (2026-12-23)
- Lo extra de cada capítulo va en un HTML aparte: `complemento-libros.md` → `complemento-libros.html` y `compartir/libros/`. No se une al material del profesor.
- Enunciados reescritos en español y citados (libro y número). Comparar con el solucionario; si no coincide, avisar con ⚠️ y explicar por qué.
- Se escribe en `libros-fuente.md`: los números salen de R con `⟦expr|decimales⟧` y las citas `{G2.1}` / `{L2.3}` se completan con la página de `scripts/paginas-libros.json`. La edición electrónica de Lee no trae páginas: se cita capítulo, ejercicio y página del solucionario.
- Los solucionarios tienen errores: recalcular siempre en R. No se repiten los ejercicios que ya están en la práctica del profesor.

## Temas extra: MCMC (2026-12-24)
- Cada tema más allá del sílabo es un `material/mas-alla/trabajo/tema-X-fuente.md`; da un HTML aparte en `compartir/libros/`. Los diagramas de MCMC salen de `scripts/graficos/diagramas_mcmc.py`, con cadenas de R.
- Partir de un ejemplo del profesor con respuesta exacta: así el método nuevo se comprueba. Decir cuándo no hace falta (Gibbs en el Ejemplo 15).
- El error estándar de las diapositivas supone valores independientes: con una cadena hay que usar el tamaño efectivo.
- Antes de escribir ejercicios nuevos, revisar los que ya están en `libros-fuente.md` y enlazarlos.

## Temas extra: JAGS (2026-12-24)
- `scripts/correr.R` es la función que se muestra en «Una función para no repetir»: si cambia una, cambiar la otra. Los ejercicios la cargan en un bloque `rh`.
- JAGS usa la precisión. Escribir la varianza da R-hat 1 y un resultado equivocado: comparar siempre la predictiva con los datos.
- Los mensajes de error se prueban antes de escribirlos: un 3 en una Bernoulli no da error en JAGS.
- Para confirmar que un tema se puede copiar y pegar, correr de corrido los bloques visibles y comparar con las salidas `#>`.
- Los datos de Ntzoufras salen con espacios y signos dudosos en el texto del PDF: contrastar con la imagen de la página.

- **Orden de la repo (2026-12-24, pedido del usuario):** en cada carpeta de `material/` queda a la vista solo lo que se lee; lo que usan los scripts va en `trabajo/`. Lo que pasa del sílabo va en `material/mas-alla/`, los planes en `planes/`, y nada suelto en la raíz. Símbolos y nombres: `material/00-curso/como-leer.md`.
- **Python en cada solución (2026-12-24, pedido del usuario):** debajo de cada bloque ```` ```r ```` de una solución va su ```` ```python ````; en la página sale cerrado, como «Ver en Python». En las fuentes de libros y temas va sin salidas. Orden: `armar_libros.py` → `correr_python.py` → `armar_super.py` → `ver_apuntes.py`. También lo lleva el código del profesor del recordatorio (pedido del usuario): su R queda tal cual y el Python va debajo. Si su fragmento usa algo de otro ejemplo, el Python lo define arriba, entre paréntesis, para que corra solo. Si el R dibuja, el Python también (`matplotlib`).
- **Python en las demostraciones (2026-12-24, pedido del usuario):** las preguntas sin R llevan al final un bloque que empieza con `# Comprobación`; la página lo rotula «Comprobar en Python». Calcula la integral, la derivada o el mínimo directamente del enunciado y lo pone al lado de la fórmula: no usa el resultado para comprobarse a sí mismo. No reemplaza ningún paso.
- Con la misma semilla, R y Python no dan los mismos números: en lo simulado se compara la conclusión, no la cifra. Donde R simula **datos** con pocos casos, usar los mismos datos en Python.
- Parámetros que cambian: gamma con `scale = 1/tasa`; chi-cuadrado inversa escalada `invgamma(v/2, scale=v*s2/2)`; `var` y `std` con `ddof=1`; en PyMC, la normal acepta `tau` (precisión) o `sigma` (desviación).
