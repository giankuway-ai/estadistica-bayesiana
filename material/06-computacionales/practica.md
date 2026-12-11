Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026 – 2
Grupo I
Dr. Carlos López de Castilla Vásquez: clopez@lamolina.edu.pe

Sexta Práctica Dirigida de Estadística Bayesiana

1.  Suponga que existen 𝑁 teleféricos en San Francisco numerados secuencialmente de 1 a  𝑁. Se
desea estimar 𝑁 habiendo observado al azar un teleférico numerado con 203. La distribución a
priori para 𝑁 es geométrica con media 100.
a.  Hallar la distribución posterior para 𝑁 considerando que 𝑦|𝑁~𝒰𝒟(𝑁). Respuesta:

𝑓(𝑁|𝑦 = 203) = 21.46829

(0.99)𝑁
𝑁

𝑁 = 203,204,205, ⋯

b.  Calcular la media y varianza posterior de 𝑁. Respuesta: 279.0885 y 6394.33 respectivamente
c.  Calcular la mediana y moda posterior de 𝑁. Respuesta: 254 y 203 respectivamente

2.  Suponga que, durante su ejecución, un programa de software tiene 𝑁 errores. La distribución a

priori para 𝑁 es binomial negativa con parámetros 𝛼 = 8 y 𝛽 = 2.
a.  Hallar  la  distribución  posterior  para  𝑁  considerando  que  𝑦|𝑁~𝒰𝒟(𝑁),  y  que  durante  su

ejecución se observaron 𝑦 = 5 errores. Respuesta:

𝑓(𝑁|𝑦 = 5) =

1
6558.958

(𝑁 + 7)!
(𝑁 + 1)! 3𝑁

𝑁 = 5,6,7, ⋯

b.  Estimar 𝑁 usando la función pérdida valor absoluto. Respuesta: 6
c.  Estimar 𝑁 usando la función pérdida 0-1.

3.  En  una  plataforma  de  comercio  electrónico,  el  número  total  𝑁  de  transacciones  fallidas  que
ocurren durante un día tiene, a priori, una distribución Poisson con parámetro 𝜆 = 3. El sistema
de monitoreo solo registra las transacciones fallidas que ocurren durante el día. Se asume que 𝑦|𝑁
tiene distribución binomial(𝑁, 0.4), siendo 𝑦 el número de transacciones fallidas observadas.
a.  Hallar la distribución posterior para 𝑁 considerando que el sistema de monitoreo registró 𝑦 =

2 transacciones fallidas. Respuesta:

𝑓(𝑁|𝑦 = 203) = 0.05101817

(1.8)𝑁
(𝑁 − 2)!

𝑁 = 2,3,4, ⋯

b.  Calcular la media y varianza posterior de 𝑁. Respuesta: 3.8 y 1.800001 respectivamente
c.  Estimar 𝑁 usando la función pérdida valor absoluto y 0-1. Respuesta: 4 y 2 respectivamente

4.  En un laboratorio de genética de poblaciones, se estudia una colonia de bacterias expuesta a un
mutágeno. El número total 𝑁 de mutaciones espontáneas que ocurren en un cultivo durante un
ciclo  de  reproducción  sigue,  a  priori,  una  distribución  de  Poisson  con  parámetro  𝜆 = 4.  Sin
embargo, el secuenciador genético del laboratorio no es perfecto y solo detecta una fracción de
las mutaciones reales. Sea 𝑌 el número de mutaciones detectadas por el secuenciador. Se asume
que, dado el número real de mutaciones 𝑁, la cantidad detectada sigue una distribución binomial
con probabilidad de detección 𝑝 = 0.75.

1

a.  Hallar  la  distribución  posterior  para  𝑁  considerando  que  tras  un  ciclo  de  reproducción  el
secuenciador ha detectado 2 mutaciones. ¿Pertenece a una familia de distribuciones conocida?

b.  Estimar 𝑁 usando la función pérdida cuadrática, valor absoluto y 0-1.

5.  En  un  sistema  distribuido  de  procesamiento  de  datos,  se  estudia  el  tiempo  de  respuesta  (en
segundos) de un microservicio crítico cuando recibe solicitudes bajo alta carga. Estudios previos
indican  que  el  tiempo  de  respuesta  tiene  distribución  gamma  con  parámetro  de  forma  𝜃  y
parámetro de escala conocido igual a 0.5, asociado a la capacidad de cómputo del servidor. Se
tiene información previa, proveniente de sistemas similares, que consideran que la distribución a
priori para 𝜃 es Weibull(𝛼 = 2, 𝛽 = 3). Los tiempos observados (en segundos) en una muestra
de cinco solicitudes fueron: 0.8, 1.4, 0.6, 1.0 y 0.9.
a.  Obtener la distribución posterior. Respuesta:

𝑓(𝜃|y) = 74.2627

𝜃(0.0189)𝜃
Γ5(𝜃)

exp {−

𝜃2
9

}

𝜃 > 0

b.  Estimar  𝜃  bajo  la  función  pérdida  cuadrática,  valor  absoluto  y  0-1.  Respuesta:  1.046119,

1.02066 y 0.9685003 respectivamente

c.  Obtener un intervalo de credibilidad central posterior del 95% para 𝜃. Respuesta: (0.942254,

1.742615)

d.  Hallar el tercer cuartil de la distribución posterior de 𝜃. Respuesta: 1.248132

6.  Suponga  que un ingeniero civil está evaluando la resistencia a la compresión (en MPa) de un
nuevo tipo de concreto utilizado en elementos estructurales prefabricados. Se toman diez probetas
cilíndricas del concreto y se ensayan en laboratorio, obteniéndose las siguientes resistencias: 7.1,
6.2,  4.3,  3.5,  8.4,  2.0,  7.4,  6.6,  2.7  y  6.9.  Se  asume  que  las  mediciones  provienen  de  una
distribución  normal  con  media  desconocida  𝜃  (resistencia  media  real  del  concreto  en  obra)  y
varianza conocida igual a 4, que representa la variabilidad inherente al proceso de fabricación y
ensayo. Además, el ingeniero incorpora información previa basada en experiencias con concretos
similares utilizados en proyectos anteriores. Sin embargo, dado que estas experiencias son muy
variables y pueden contener valores atípicos, decide modelar la media 𝜃 mediante una distribución
a priori Cauchy(0, 1), que es robusta frente a posibles valores extremos.
a.  Hallar la distribución posterior. Respuesta:

𝑓(𝜃|y) = 19.03967

exp{−1.25(𝜃 − 5.51)2}
1 + 𝜃2

−∞ < 𝜃 < ∞

𝑓(𝜃|y) = 6.282456 × 10−16

exp {−

1
4

(5𝜃2 − 55.1𝜃)}

1 + 𝜃2

−∞ < 𝜃 < ∞

b.  Estimar  𝜃  bajo  la  función  pérdida  cuadrática,  valor  absoluto  y  0-1.  Respuesta:  5.364097,

5.36471 y 5.365933 respectivamente.

c.  Obtener un intervalo de credibilidad central posterior del 92% para 𝜃. Respuesta: (4.240949,

6.484704)

d.  Obtener un intervalo de máxima densidad posterior del 95% para 𝜃. Respuesta: (4.107062,

6.620192)

2

7.  Una empresa de envases metálicos estudia los tiempos (horas) requeridos para calibrar una prensa
hidráulica al inicio de cada turno. Estudios anteriores muestran que los tiempos de calibración
pueden modelarse mediante una distribución gamma con parámetro de escala inversa 𝛽 = 2. El
parámetro de forma está relacionado con la estabilidad del proceso de calibración y se asume que
su distribución a priori es Rayleigh con parámetro de escala 𝜎 = 3. Se registran los tiempos de
calibración,  en  horas,  de  ocho  turnos  seleccionados  aleatoriamente:  0.9667,  0.1213,  0.1075,
0.1354, 0.1257, 0.1153, 0.0958 y 0.1233.
a.  Obtener  la  distribución  posterior.  Presentar  el  procedimiento  que  justifica  los  resultados

obtenidos. Para hallar la constante integrar desde 0 hasta 4.

b.  Estimar el parámetro usando la función pérdida valor absoluto. Presentar los códigos en R

usados para obtener su respuesta.

8.  Una  organización  sin  fines  de  lucro  evalúa  el  tiempo  (en  miles  de  horas)  que  los  estudiantes
dedican a realizar trabajo voluntario cada mes. Se toma una muestra aleatoria de 5 estudiantes y
se pregunta cuánto tiempo dedicaron a trabajar voluntariamente el mes pasado encontrando una
media de ocho horas. Se sabe que la distribución fundamental es exponencial con parámetro 𝜃,
cuya distribución a priori es proporcional a 𝜃3 exp{−2𝜃}.
a.  Hallar la distribución posterior. Respuesta: 𝒢(𝛼5 = 9, 𝛽5 = 2.04)
b.  Usar el método de Montecarlo para estimar  ℎ(𝜃) = exp{−𝜃} usando una muestra de 4000
valores simulados desde la distribución posterior con set.seed(5863). Respuesta: 0.0291472

9.  Para obtener una medida de calidad particular se toman 5 observaciones independientes desde la

distribución:

𝑓(𝑦|𝜃) =

√2

√𝜃𝜋

exp {−

𝑦
2𝜃

}

De experiencias pasadas se sabe que la distribución de 𝜃 es sesgada hacia la derecha cuya media
es 4 y su punto más alto se obtiene cuando 𝜃 = 2. Suponga que se decide utilizar una distribución
gamma inversa (𝛼, 𝛽)  para  𝜃.  Sugerencia: Usar la función rinvgamma(q =  , alpha =,  beta =  )
dentro de la librería extraDistr.

a.  Hallar la distribución posterior si las observaciones obtenidas en la muestra fueron: 1.31, 2.16,

1.83, 3.21 y 2.91. Respuesta: 𝒢ℐ(𝛼5 = 5.5, 𝛽5 = 13.71)

b.  Usar  el  método  de  Monte  Carlo  para  estimar  ℎ(𝜃) = log √𝜃  usando  una  muestra  de  4000
valores simulados desde la distribución posterior y set.seed(4217). Respuesta: 0.5105757
c.  Implementar el muestreo de rechazo usando 8000 valores simulados desde una distribución
envolvente gamma inversa con parámetros 𝛼 = 2, 𝛽 = 1 y set.seed(6903). ¿Cuántos valores
son aceptados como pertenecientes a la distribución posterior? Aplicar el método de Monte
Carlo para estimar ℎ(𝜃) = 1 − exp{−𝜃}. Respuesta: 3988 y 0.4326076

10. Suponga que 𝑓(𝑦|𝜃) = exp{−(𝑦 − 𝜃)} para 𝑦 ≥ 𝜃 y que la distribución a priori es:

𝑓(𝜃) =

2
𝜋(1 + 𝜃2)

𝜃 ≥ 0

a.  Obtener la distribución posterior, considerando que 𝑦 = 4. Respuesta:

𝑓(𝜃|𝑦 = 4) = 7.912262

exp{𝜃 − 4}
1 + 𝜃2

0 ≤ 𝜃 ≤ 4

3

b.  Obtener un intervalo de máxima densidad posterior del 94% para 𝜃. Respuesta: (0.3596917,

4)

11. El número de accidentes automovilísticos diarios ocurridos en una intersección del centro de la
ciudad tiene distribución de Poisson con parámetro 𝜃, cuya distribución a priori es Rayleigh con
parámetro 𝜎 = 2.
a.  Hallar la distribución posterior si en una muestra de  cinco  días  se observaron en total dos

accidentes. Respuesta:

𝑓(𝜃|y) = 114.5456 𝜃3 exp {− (5𝜃 + 𝜃2

8

)}

𝜃 > 0

b.  Implementar el muestreo de rechazo usando 6000 valores simulados desde una distribución
envolvente de Laplace con parámetros 𝜇 = 0.5, 𝜎 = 0.5 y set.seed(4572). ¿Cuántos valores
son aceptados como pertenecientes a la distribución posterior?  Respuesta: 2990 aceptados.
Sugerencia: Usar las funciones dlaplace( , mu =  , sigma =  )  y rlaplace( , mu =,  sigma =  )
dentro de la librería extraDistr.

La Molina, 28 de noviembre del 2026

4


