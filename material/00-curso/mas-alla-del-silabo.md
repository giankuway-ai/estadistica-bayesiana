# Más allá del sílabo

El curso llega hasta posteriores con fórmula conocida, regresión lineal y una primera simulación. A partir de ahí se abren **71 temas en 11 rutas**. Salen de recorrer todos los capítulos de los 12 libros disponibles: cada uno quedó ubicado en el curso o en una ruta.

Hay tres mapas, y cada uno responde una pregunta:

| Mapa | Pregunta |
|---|---|
| [1. Por niveles](#1-por-niveles-en-qué-orden-avanzo) | ¿En qué orden avanzo? |
| [2. Por temas](#2-por-temas-qué-hay-y-desde-dónde-necesito-mcmc) | ¿Qué hay y desde dónde necesito MCMC? |
| [3. Por libros](#3-por-libros-cuál-uso-y-a-qué-llego) | ¿Cuál uso y a qué llego? |

## 1. Por niveles: ¿en qué orden avanzo?

**Cómo leerlo:** de arriba hacia abajo. Primero lo que se abre desde el curso, después los modelos que más se usan y al final las ramas, de las que eliges según tu interés. Es un resumen de 16 temas, cada uno con el libro para empezar.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/mapa-niveles-celular.svg">
<img src="../../assets/mapa-niveles.svg" width="100%" alt="Mapa por niveles: del curso salen decisión avanzada, revisar modelos, MCMC y JAGS; luego regresión avanzada, logística, datos faltantes y jerárquicos; al final, ocho ramas">
</picture>

## 2. Por temas: ¿qué hay y desde dónde necesito MCMC?

**Cómo leerlo:** cada línea es una ruta y se recorre de izquierda a derecha.

- **Recuadro naranja:** el capítulo del curso del que sale la ruta.
- **Barrita blanca:** desde ese tema en adelante necesitas MCMC, es decir, simular la posterior cuando no tiene fórmula conocida. Lo anterior a la barrita, y las rutas que no la tienen, se pueden hacer sin MCMC.
- **Círculo naranja relleno:** ya tiene ejercicios en este repositorio.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/mapa-celular.svg">
<img src="../../assets/mapa.svg" width="100%" alt="Mapa de 11 rutas: prioris, decidir, simular, elegir modelos, regresión, jerárquicos, datos imperfectos, salud, curvas y grupos ocultos, redes y series de tiempo">
</picture>

## 3. Por libros: ¿cuál uso y a qué llego?

**Cómo leerlo:** son las mismas 11 rutas, agrupadas en los tres niveles. A la derecha están los libros de cada una, empezando por el que abre más temas. Bajo el nombre, lo que puedes hacer al terminarla. Al final, en cuántos temas ayuda cada libro.

<picture>
<source media="(max-width: 600px)" srcset="../../assets/mapa-libros-celular.svg">
<img src="../../assets/mapa-libros.svg" width="100%" alt="Las 11 rutas en tres niveles, con los libros de cada una y lo que logras al terminarla">
</picture>

🟠 ya tiene ejercicios en el [material extra](../../README.md#material-extra). El orden es una propuesta de este repositorio, no del profesor ni de los libros.

## Por dónde ir

Nadie necesita los 71. La **ruta 3 (simular)** es la puerta: 6 de las otras 10 necesitan MCMC en algún momento.

| Si quieres… | Recorrido | Libro principal |
|---|---|---|
| lo esencial | MCMC (3.2) → JAGS (3.4) → modelo jerárquico (6.2) | Kruschke, caps. 7 a 9 |
| analizar datos en el trabajo | lo esencial → revisión predictiva (4.1) → logística (5.3) → tamaño de muestra (2.3) | Kruschke y Gelman |
| pruebas A/B y experimentos | 2.1 → 2.2 → 2.3 → 2.4 → 6.1 | Kruschke, caps. 11 a 13 |
| salud | 8.1 → MCMC (3.2) → 8.2 → 8.3 → 8.4 → 6.6 | Christensen y Lesaffre |
| aprendizaje automático | 10.1 → 10.2 → 10.5 → 9.2 → 9.3 → 3.7 | Barber |
| pronosticar | 11.1 → 11.2 → 11.4 → 11.5 | Barber y Migon |
| teoría o posgrado | ruta 1 completa → 2.7 → 4.3 → 6.1 → 9.4 | Berger y Gelman |

«3.2» es el tema 2 de la ruta 3.

## Las 11 rutas

<!-- rutas -->

### Ruta 1. Prioris y fundamentos

Sale de: caps. 1 y 2. Al terminar puedes defender una priori ante alguien que no está de acuerdo.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | **Elicitar prioris** | ¿Cómo convierto lo que sabe un experto en una distribución? | Lesaffre, 5.5, p. 121 | Berger, cap. 3, p. 74 · Migon, 3.1, p. 65 |
| 2 | **Prioris de referencia y poco informativas** | ¿Qué uso cuando sé poco, además de Jeffreys? | Gelman, 2.9, p. 55 | Migon, 3.4, p. 80 · Lee, 3.11 |
| 3 | **Sensibilidad y robustez** | ¿Cambia mi conclusión si cambio la priori? | Correa, cap. 5, p. 51 | Berger, 4.7, p. 195 |
| 4 | **Intercambiabilidad** | ¿Por qué puedo tratar los datos como iid dado θ? | Lesaffre, 3.5, p. 58 | Migon, 2.4, p. 37 · Gelman, 5.2, p. 104 |
| 5 | 🟠 **Principio de verosimilitud y reglas de parada** | ¿Importa por qué dejé de tomar datos? | Lee, 7.1 | Berger, 1.6, p. 27 · Kruschke, cap. 11, p. 297 |
| 6 | 🟠 **Teoría con muestras grandes** | ¿Cuándo la posterior se parece a una normal? | Gelman, cap. 4, p. 83 | Lesaffre, 3.6, p. 60 · Migon, 5.3, p. 176 |
| 7 | **Bayes empírico** | ¿Puedo sacar la priori de los mismos datos? | Migon, 4.4, p. 119 | Berger, 4.5, p. 167 · Lesaffre, 9.3, p. 238 · Lee, 7.8 |

**Proyecto para cerrar:** preguntar a tres personas lo que creen de una proporción, convertirlo en tres betas y ver cuántos datos hacen falta para que coincidan.

### Ruta 2. Decidir y planear

Sale de: cap. 4. Al terminar puedes decir cuántos datos pedir y cuándo parar.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | 🟠 **Utilidad y valor de la información** | ¿Vale la pena medir más antes de decidir? | Gelman, cap. 9, p. 237 | Berger, cap. 2, p. 46 · Barber, cap. 7, p. 131 |
| 2 | **Hipótesis sin valor p** | ¿La diferencia es tan chica que da igual? | Kruschke, cap. 12, p. 335 | Kruschke, cap. 11, p. 297 |
| 3 | **Tamaño de muestra** | ¿Cuántos datos necesito para la precisión que quiero? | Kruschke, cap. 13, p. 359 | Christensen, 5.4, p. 136 · Berger, 7.2, p. 435 |
| 4 | **Pruebas secuenciales** | ¿Puedo ir mirando los datos y parar antes? | Kruschke, 13.3, p. 383 | Berger, cap. 7, p. 432 |
| 5 | **Decisiones en cadena** | ¿Qué hago hoy si mañana vuelvo a decidir? | Gelman, 9.3, p. 245 | Barber, 7.5, p. 143 |
| 6 | **Decidir en grupo** | ¿Cómo junto opiniones de varios expertos? | Berger, 4.11, p. 271 | - |
| 7 | **Minimax y admisibilidad** | ¿Qué reglas de decisión nunca conviene usar? | Berger, cap. 5, p. 308 | Berger, 4.8, p. 253 · Berger, cap. 6, p. 388 · Berger, cap. 8, p. 521 |

**Proyecto para cerrar:** simular una prueba A/B que se detiene por precisión y medir cuántas veces se equivoca.

### Ruta 3. Simular y calcular

Sale de: cap. 6. Al terminar puedes obtener la posterior de casi cualquier modelo y saber si la simulación es de fiar.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | 🟠 **Muestreo por importancia** | ¿Puedo simular de otra distribución y corregir con pesos? | Gelman, 10.4, p. 265 | Lee, 10.1 · Migon, 5.6, p. 193 · Barber, cap. 27, p. 557 |
| 2 | 🟠 **MCMC: Gibbs y Metropolis** | ¿Cómo simulo si no conozco la forma de la posterior? | Kruschke, cap. 7, p. 143 | Gelman, cap. 11, p. 275 · Lynch, cap. 4, p. 77 · Lynch, cap. 5, p. 107 · Lesaffre, cap. 6, p. 139 · Ntzoufras, cap. 2, p. 31 · Lee, cap. 9 · Correa, cap. 9, p. 103 |
| 3 | **Diagnosticar la convergencia** | ¿La cadena ya llegó a la posterior? | Lesaffre, cap. 7, p. 175 | Gelman, 11.4, p. 281 · Lynch, cap. 6, p. 131 · Correa, cap. 10, p. 129 |
| 4 | **JAGS y BUGS** | ¿Cómo escribo el modelo y dejo que el programa simule? | Kruschke, cap. 8, p. 193 | Ntzoufras, cap. 3, p. 83 · Ntzoufras, cap. 4, p. 125 · Lesaffre, cap. 8, p. 202 |
| 5 | **Stan y Monte Carlo hamiltoniano** | ¿Y si Gibbs avanza muy lento? | Kruschke, cap. 14, p. 399 | Gelman, cap. 12, p. 293 · Gelman, apéndice C, p. 589 |
| 6 | 🟠 **EM y aumento de datos** | ¿Ayuda inventar una variable que no se ve? | Lee, 9.2 | Gelman, 13.4, p. 320 · Barber, cap. 11, p. 253 · Lesaffre, 7.5, p. 195 · Casella, 7.2.4, p. 326 |
| 7 | **Inferencia aproximada: variacional y ABC** | ¿Qué hago si simular tarda demasiado o no puedo escribir la verosimilitud? | Lee, cap. 10 | Gelman, cap. 13, p. 311 · Barber, cap. 28, p. 585 · Migon, cap. 5, p. 163 |

**Proyecto para cerrar:** programar Metropolis en R para un problema de la práctica, repetirlo en JAGS y comparar con la respuesta exacta.

### Ruta 4. Revisar y elegir modelos

Sale de: caps. 4 y 5. Desde el tema 5 hace falta MCMC (ruta 3). Al terminar puedes decir si un modelo sirve y por qué lo prefieres a otro.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | **Revisión predictiva** | ¿El modelo produce datos como los reales? | Gelman, cap. 6, p. 141 | Ntzoufras, cap. 10, p. 341 · Lesaffre, 10.3, p. 288 · Correa, cap. 11, p. 151 |
| 2 | **DIC, WAIC y validación cruzada** | ¿Cuál modelo predice mejor? | Gelman, cap. 7, p. 165 | Lesaffre, cap. 10, p. 267 · Ntzoufras, 11.11, p. 424 |
| 3 | 🟠 **Factor de Bayes a fondo** | ¿Por qué depende tanto de la priori, y cómo se calcula? | Kruschke, cap. 10, p. 265 | Ntzoufras, cap. 11, p. 389 · Christensen, 4.8, p. 74 · Barber, cap. 12, p. 279 |
| 4 | 🟠 **Regularizar** | ¿Cómo evito que muchos coeficientes se disparen? | Gelman, 14.6, p. 367 | Lesaffre, 11.8, p. 345 · Kruschke, 18.3, p. 530 |
| 5 | **Selección de variables** | ¿Qué variables dejo en el modelo? | Kruschke, 18.4, p. 536 | Lesaffre, cap. 11, p. 319 · Ntzoufras, 11.5, p. 405 |
| 6 | **Promediar modelos** | ¿Y si no elijo uno, sino que los combino? | Kruschke, 10.4, p. 289 | Lesaffre, 11.11, p. 357 |
| 7 | **Saltar entre modelos (RJMCMC)** | ¿Puede la cadena cambiar de número de parámetros? | Lesaffre, 6.6, p. 168 | Ntzoufras, 11.9, p. 420 · Lee, 10.5 |

**Proyecto para cerrar:** ajustar tres regresiones a los mismos datos, revisar qué falla en cada una y elegir con dos criterios distintos.

### Ruta 5. Regresión para todo tipo de respuesta

Sale de: cap. 5. Desde el tema 2 hace falta MCMC (ruta 3). Al terminar puedes modelar una respuesta sí/no, un conteo, un orden o una categoría.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | 🟠 **Comparar grupos (ANOVA)** | ¿Qué grupos difieren y cuánto? | Lee, 6.5 | Kruschke, cap. 19, p. 553 · Kruschke, cap. 20, p. 583 · Ntzoufras, 5.4, p. 167 · Ntzoufras, cap. 6, p. 189 · Christensen, 9.5, p. 243 |
| 2 | **Regresión robusta** | ¿Cómo evito que un dato raro mueva la recta? | Kruschke, cap. 17, p. 477 | Kruschke, cap. 16, p. 449 · Gelman, cap. 17, p. 435 |
| 3 | 🟠 **Logística y probit** | ¿Y si la respuesta es sí o no? | Kruschke, cap. 21, p. 621 | Christensen, cap. 8, p. 181 · Gelman, cap. 16, p. 405 · Lynch, cap. 8, p. 193 · Correa, cap. 13, p. 183 |
| 4 | 🟠 **Poisson y conteos con demasiada variación** | ¿Y si cuento eventos y varían más de lo esperado? | Christensen, cap. 11, p. 287 | Kruschke, cap. 24, p. 703 · Ntzoufras, cap. 7, p. 229 · Ntzoufras, cap. 8, p. 275 |
| 5 | **Categorías y órdenes** | ¿Y si la respuesta es una categoría o una escala de satisfacción? | Kruschke, cap. 23, p. 671 | Kruschke, cap. 22, p. 649 · Lynch, 8.2, p. 217 · Gelman, 16.6, p. 423 |
| 6 | **Varias respuestas a la vez** | ¿Y si predigo dos cosas que están relacionadas? | Lynch, cap. 10, p. 271 | Christensen, 10.3, p. 278 · Gelman, 3.6, p. 72 |
| 7 | **Modelos no lineales** | ¿Y si la ciencia me da la fórmula de la curva? | Christensen, 9.8, p. 259 | Gelman, cap. 19, p. 471 |

**Proyecto para cerrar:** predecir una respuesta sí/no con datos públicos y explicar cada coeficiente en probabilidades.

### Ruta 6. Modelos jerárquicos

Sale de: cap. 3. Desde el tema 2 hace falta MCMC (ruta 3). Al terminar puedes comparar muchos grupos aunque algunos tengan pocos datos.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | 🟠 **Encoger hacia el promedio (Stein)** | ¿Por qué estimar cada grupo por separado es peor? | Lee, 8.3 | Kruschke, 9.3, p. 245 |
| 2 | 🟠 **El modelo jerárquico** | ¿Cómo aprenden unos grupos de otros? | Kruschke, cap. 9, p. 221 | Gelman, cap. 5, p. 101 · Lee, cap. 8 · Lesaffre, cap. 9, p. 227 · Ntzoufras, cap. 9, p. 305 · Berger, 4.6, p. 180 |
| 3 | **Metaanálisis** | ¿Cómo junto varios estudios del mismo tema? | Gelman, 5.6, p. 124 | - |
| 4 | **Regresión jerárquica** | ¿Y si cada grupo tiene su propia recta? | Kruschke, 17.3, p. 490 | Gelman, cap. 15, p. 381 · Lynch, cap. 9, p. 231 · Migon, cap. 8, p. 281 · Lesaffre, 9.5, p. 244 |
| 5 | **Logística y Poisson con grupos** | ¿Y si además la respuesta es sí/no o un conteo? | Gelman, 16.4, p. 420 | Ntzoufras, 9.3, p. 320 · Christensen, 8.5, p. 213 |
| 6 | **Medidas repetidas** | ¿Cómo analizo a las mismas personas en varias fechas? | Lesaffre, cap. 15, p. 407 | Christensen, cap. 10, p. 263 |
| 7 | **Mapas de enfermedades** | ¿Los distritos vecinos se parecen? | Lesaffre, cap. 16, p. 430 | - |

**Proyecto para cerrar:** estimar la tasa de cada distrito o tienda con un modelo jerárquico y ver cuáles se mueven más hacia el promedio.

### Ruta 7. Datos imperfectos y causalidad

Sale de: cap. 3. Desde el tema 2 hace falta MCMC (ruta 3). Al terminar puedes usar datos incompletos sin inventar información y decir qué no se puede concluir.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | **Cómo se recogieron los datos** | ¿Qué cambia si es una encuesta o un experimento? | Gelman, cap. 8, p. 197 | - |
| 2 | **Datos faltantes** | ¿Cómo uso filas incompletas? | Gelman, cap. 18, p. 449 | Lynch, 7.4, p. 182 · Lesaffre, 15.3, p. 420 · Christensen, 10.5, p. 285 |
| 3 | 🟠 **Censura y truncamiento** | ¿Y si solo sé que el valor es mayor que un límite? | Gelman, 8.7, p. 224 | Kruschke, 25.4, p. 732 |
| 4 | 🟠 **Error de medición** | ¿Y si la variable X también se midió mal? | Lesaffre, cap. 13, p. 375 | - |
| 5 | **Estudios observacionales y causas** | ¿Cuándo puedo decir que algo causa otra cosa? | Gelman, 8.6, p. 220 | Gelman, 14.3, p. 358 · Barber, 3.4, p. 53 |

**Proyecto para cerrar:** borrar a propósito el 20 % de una base, completarla de dos formas y comparar con la verdadera.

### Ruta 8. Salud y supervivencia

Sale de: caps. 1 y 2. Desde el tema 3 hace falta MCMC (ruta 3). Al terminar puedes analizar una prueba médica, una dosis o un tiempo hasta un evento.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | **Pruebas diagnósticas** | ¿Qué tan buena es una prueba? | Christensen, cap. 14, p. 365 | Lesaffre, 13.2, p. 382 |
| 2 | 🟠 **Dosis y respuesta** | ¿Qué dosis afecta a la mitad? | Gelman, 3.7, p. 74 | Lesaffre, cap. 12, p. 365 · Ntzoufras, 6.3, p. 203 |
| 3 | **Supervivencia** | ¿Cuánto tarda en ocurrir algo, si algunos casos no terminaron? | Christensen, cap. 12, p. 301 | Lesaffre, cap. 14, p. 390 |
| 4 | **Regresión de supervivencia** | ¿Qué acelera o retrasa el evento? | Christensen, cap. 13, p. 325 | - |
| 5 | **Supervivencia con medidas repetidas** | ¿La evolución del paciente anuncia el evento? | Lesaffre, 15.4, p. 424 | - |
| 6 | **Análisis de imágenes** | ¿Cómo limpio una imagen con ruido? | Lesaffre, 16.3, p. 444 | - |

**Proyecto para cerrar:** estimar la sensibilidad de una prueba sin una referencia perfecta y ver cuánto cambia con la prevalencia.

### Ruta 9. Curvas y grupos ocultos

Sale de: caps. 2 y 5. Desde el tema 3 hace falta MCMC (ruta 3). Al terminar puedes ajustar formas que no conoces y encontrar grupos que nadie anotó.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | **Splines** | ¿Y si la relación no es una recta? | Gelman, cap. 20, p. 487 | Christensen, 15.2, p. 402 |
| 2 | **Procesos gaussianos** | ¿Puedo poner una priori sobre una función entera? | Barber, cap. 19, p. 399 | Gelman, cap. 21, p. 501 |
| 3 | **Mezclas** | ¿Hay subgrupos que nadie registró? | Gelman, cap. 22, p. 519 | Barber, cap. 20, p. 417 |
| 4 | **Procesos de Dirichlet** | ¿Y si no sé cuántos grupos hay? | Christensen, cap. 15, p. 385 | Gelman, cap. 23, p. 545 |
| 5 | **Factores y componentes** | ¿Puedo resumir muchas variables en pocas? | Barber, cap. 21, p. 443 | Barber, cap. 15, p. 323 |
| 6 | **Temas en textos** | ¿De qué hablan miles de documentos? | Barber, 20.6, p. 433 | - |

**Proyecto para cerrar:** ajustar una curva a una serie de temperatura y buscar cuántos grupos hay en una base de clientes simulada.

### Ruta 10. Redes y aprendizaje automático

Sale de: cap. 1. Al terminar puedes razonar con muchas variables conectadas y clasificar con probabilidades.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | **Redes bayesianas** | ¿Cómo aplico Bayes con diez variables conectadas? | Barber, cap. 3, p. 37 | Barber, cap. 2, p. 29 |
| 2 | **Naive Bayes** | ¿Cómo clasifico con el teorema del capítulo 1? | Barber, cap. 10, p. 241 | - |
| 3 | **Calcular en una red** | ¿Cómo se hace la cuenta sin sumar todo? | Barber, cap. 5, p. 83 | Barber, cap. 4, p. 65 · Barber, cap. 6, p. 107 |
| 4 | **Aprender la red de los datos** | ¿Quién está conectado con quién? | Barber, cap. 9, p. 203 | - |
| 5 | **Clasificación bayesiana** | ¿Qué gana un clasificador si conoce su incertidumbre? | Barber, cap. 18, p. 381 | Barber, cap. 13, p. 303 · Barber, cap. 14, p. 317 · Barber, cap. 16, p. 351 · Barber, cap. 17, p. 359 |
| 6 | **Rankings y habilidad** | ¿Quién juega mejor? ¿Qué pregunta es más difícil? | Barber, cap. 22, p. 459 | - |

**Proyecto para cerrar:** construir una red bayesiana de cinco variables y un filtro de correo no deseado con Naive Bayes.

### Ruta 11. Series de tiempo

Sale de: cap. 3. Al terminar puedes seguir algo que cambia y pronosticarlo con su incertidumbre.

| | Tema | Qué responde | Empieza por | Además |
|---|---|---|---|---|
| 1 | **Modelos autorregresivos** | ¿El valor de hoy depende del de ayer? | Barber, 24.2, p. 499 | - |
| 2 | **Modelos lineales dinámicos** | ¿Y si los coeficientes cambian con el tiempo? | Migon, 8.5, p. 302 | Barber, cap. 24, p. 497 |
| 3 | **Estados ocultos** | ¿En qué estado está el sistema, si no lo veo? | Barber, cap. 23, p. 469 | - |
| 4 | **Filtro de Kalman** | ¿Cómo actualizo una posición con cada medida nueva? | Barber, 24.4, p. 504 | - |
| 5 | **Cambios de régimen** | ¿Cuándo cambió el comportamiento? | Barber, cap. 25, p. 521 | - |
| 6 | **Redes de neuronas** | ¿Cómo aprende secuencias una red? | Barber, cap. 26, p. 539 | - |

**Proyecto para cerrar:** pronosticar una serie mensual pública y comprobar cuántas veces el intervalo acierta.


<!-- /rutas -->

## Los 12 libros

| Libro | Para qué sirve mejor | Programa | Ten en cuenta |
|---|---|---|---|
| **Kruschke**, 2015, *Doing Bayesian Data Analysis*, 2.ª ed. | empezar: paso a paso y con pocos requisitos | R, JAGS y Stan | poca demostración |
| **Gelman y otros**, 2014, *Bayesian Data Analysis*, 3.ª ed. | teoría y referencia para casi todo el mapa | R y Stan | exigente; mejor como segundo libro |
| **Lee**, 2012, *Bayesian Statistics: An Introduction*, 4.ª ed. | el más parecido al curso; respuestas a los ejercicios | R y BUGS | edición electrónica sin páginas |
| **Christensen y otros**, 2011, *Bayesian Ideas and Data Analysis* | supervivencia, diagnóstico y regresión logística | R y WinBUGS | |
| **Lesaffre y Lawson**, 2012, *Bayesian Biostatistics* | salud: selección de variables, medidas repetidas, mapas | WinBUGS y SAS | |
| **Ntzoufras**, 2009, *Bayesian Modeling Using WinBUGS* | comparar modelos y elegir variables, con código | WinBUGS | |
| **Lynch**, 2007, *Introduction to Applied Bayesian Statistics and Estimation for Social Scientists* | programar Gibbs y Metropolis a mano | R | |
| **Barber**, *Bayesian Reasoning and Machine Learning* (borrador del 20 de junio de 2020) | redes, series de tiempo y aprendizaje automático | MATLAB (BRMLtoolbox) | otra notación |
| **Berger**, 1985, *Statistical Decision Theory and Bayesian Analysis*, 2.ª ed. | teoría de la decisión y prioris robustas | ninguno | muy teórico; anterior al uso general de MCMC |
| **Correa**, 2013, *Introducción a la Estadística Bayesiana con R* | repasar en español | R | breve |
| **Migon, Gamerman y Louzada**, 2015, *Statistical Inference: An Integrated Approach*, 2.ª ed. | ver lo clásico y lo bayesiano lado a lado | | cubre poco del mapa |
| **Casella y Berger**, 2002, *Statistical Inference*, 2.ª ed. | base de inferencia; lo bayesiano ocupa pocas secciones (p. 324, 379 y 435) | | no es un libro bayesiano |

**WinBUGS ya no se desarrolla.** El código de esos libros se puede pasar a JAGS casi sin cambios: es el mismo lenguaje, con pequeñas diferencias.

### Qué capítulo de cada libro va en cada ruta

Sirve al revés: si abres un libro, aquí ves para qué usar cada capítulo. En Casella solo se usan las secciones bayesianas.

<!-- libros -->

| Libro | Lo que ya cubre el curso, o es introducción | Lo que abre: capítulo → ruta |
|---|---|---|
| Kruschke | 1, 2, 3, 4, 5, 6, 15 | 7 → 3 · 8 → 3 · 9 → 6 · 10 → 4 · 11 → 1, 2 · 12 → 2 · 13 → 2 · 14 → 3 · 16 → 5 · 17 → 5, 6 · 18 → 4 · 19 → 5 · 20 → 5 · 21 → 5 · 22 → 5 · 23 → 5 · 24 → 5 · 25 → 7 |
| Gelman | 1, 2, 3, 10, 14 | 2 → 1 · 3 → 5, 8 · 4 → 1 · 5 → 1, 6 · 6 → 4 · 7 → 4 · 8 → 7 · 9 → 2 · 10 → 3 · 11 → 3 · 12 → 3 · 13 → 3 · 14 → 4, 7 · 15 → 6 · 16 → 5, 6 · 17 → 5 · 18 → 7 · 19 → 5 · 20 → 9 · 21 → 9 · 22 → 9 · 23 → 9 |
| Lee | 1, 2, 3, 4, 5, 6 | 3 → 1 · 6 → 5 · 7 → 1 · 8 → 6 · 9 → 3 · 10 → 3, 4 |
| Christensen | 1, 2, 3, 4, 5, 6, 7, 9 | 4 → 4 · 5 → 2 · 8 → 5, 6 · 9 → 5 · 10 → 5, 6, 7 · 11 → 5 · 12 → 8 · 13 → 8 · 14 → 8 · 15 → 9 |
| Lesaffre | 1, 2, 3, 4, 5, 17 | 3 → 1 · 5 → 1 · 6 → 3, 4 · 7 → 3 · 8 → 3 · 9 → 1, 6 · 10 → 4 · 11 → 4 · 12 → 8 · 13 → 7, 8 · 14 → 8 · 15 → 6, 7, 8 · 16 → 6, 8 |
| Ntzoufras | 1, 5 | 2 → 3 · 3 → 3 · 4 → 3 · 5 → 5 · 6 → 5, 8 · 7 → 5 · 8 → 5 · 9 → 6 · 10 → 4 · 11 → 4 |
| Lynch | 1, 2, 3, 7, 11 | 4 → 3 · 5 → 3 · 6 → 3 · 7 → 7 · 8 → 5 · 9 → 6 · 10 → 5 |
| Barber | 1, 8 | 2 → 10 · 3 → 7, 10 · 4 → 10 · 5 → 10 · 6 → 10 · 7 → 2 · 9 → 10 · 10 → 10 · 11 → 3 · 12 → 4 · 13 → 10 · 14 → 10 · 15 → 9 · 16 → 10 · 17 → 10 · 18 → 10 · 19 → 9 · 20 → 9 · 21 → 9 · 22 → 10 · 23 → 11 · 24 → 11 · 25 → 11 · 26 → 11 · 27 → 3 · 28 → 3 |
| Berger | 1, 4 | 1 → 1 · 2 → 2 · 3 → 1 · 4 → 1, 2, 6 · 5 → 2 · 6 → 2 · 7 → 2 · 8 → 2 |
| Correa | 1, 2, 3, 4, 6, 7, 8, 12 | 5 → 1 · 9 → 3 · 10 → 3 · 11 → 4 · 13 → 5 |
| Migon | 1, 2, 4, 6, 7 | 2 → 1 · 3 → 1 · 4 → 1 · 5 → 1, 3 · 8 → 6, 11 |
| Casella | - | 7 → 3 |

<!-- /libros -->

## Lo que estos libros no cubren

El más reciente es de 2020 y la mayoría tiene más de diez años. Para estos temas hay que buscar en otro lado:

- **PSIS-LOO**, la forma actual de comparar modelos por su predicción. Gelman llega hasta WAIC y validación cruzada (cap. 7).
- **Calibración basada en simulación**, para comprobar que el programa simula bien.
- **`brms` y `rstanarm`**, que ajustan estos modelos en R con una fórmula parecida a la de `lm`.
- **Experimentos que se adaptan mientras corren** (*bandits*). Kruschke solo trata cuándo parar (cap. 13).

Se comprobó buscando esos términos en el texto de diez libros; Berger y Casella están escaneados y se revisaron por su índice y su fecha.

## De dónde salen las páginas

Son las impresas en cada libro. En los nueve libros en PDF con texto se comprobó que el capítulo o apartado empieza donde dice su índice; en Berger y Casella, que están escaneados, se miraron las páginas. La edición electrónica de Lee no las trae, así que se cita el capítulo o apartado. Los libros no están en este repositorio.
