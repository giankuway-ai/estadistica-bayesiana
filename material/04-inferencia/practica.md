Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026 – 2
Grupo I
Dr. Carlos López de Castilla Vásquez: clopez@lamolina.edu.pe
Cuarta Práctica Dirigida de Estadística Bayesiana
1. Suponga que el ministro del Ambiente está interesado en realizar una campaña de sensibilización
en los distritos de Lima que poseen una concentración de Polvo Atmosférico Sedimentable (PAS)
que supere el estándar de calidad ambiental (ECA). Para ello se contó con una herramienta que
mide este parámetro y se evalúo una estación de cada distrito. Las probabilidades de que la
herramienta haya asignado un nivel de concentración a un distrito dado que supere o no el estándar
de calidad ambiental (ECA), se muestran a continuación:
Concentración
Evaluación
Baja Media Alta
Supera el ECA 0.13 0.20 0.67
No supera el ECA 0.52 0.18 0.30
Se sabe que la pérdida por invertir en una campaña de sensibilización cuando un distrito no supera
el ECA es 25 soles y que la pérdida por no invertir en una campaña cuando el distrito supera el
ECA es 60 soles. Por otro lado, el 30% de distritos superan el estándar de calidad ambiental.
a. Hallar las pérdidas esperadas posteriores y la regla de Bayes. Respuesta: No invertir si la
concentración es baja e invertir cuando la concentración sea media o alta.
b. Calcular el riesgo de Bayes. Respuesta: 10.74
2. La Autoridad Portuaria Nacional (APN), con el fin de estudiar el riesgo de impactos ambientales
(contaminación atmosférica) producidas por las operaciones de carga y descarga de graneles
sólidos en ciertos portuarios, realizó mediciones de la calidad del aire con la finalidad de invertir
en la elaboración de un manual de buenas prácticas ambientales para los procesos de
manipulación y almacenamiento de graneles sólidos que también contribuyen al beneficio
económico a mediano y largo plazo. Las probabilidades para las diferentes condiciones
atmosféricas, según la acción que tome la APN sobre la autorización de las operaciones, se
muestran a continuación:
Condiciones atmosféricas
Autorización de
Muy
operaciones Buenas Desfavorables
desfavorables
Normal 0.45 0.20 0.35
Restringida 0.38 0.29 0.33
Pospuesta 0.15 0.30 0.55
Se sabe que la pérdida que se obtiene por no invertir en la elaboración del manual de buenas
prácticas cuando las condiciones atmosféricas son muy desfavorables es 28 soles, y es 10 soles
cuando las condiciones atmosféricas son desfavorables. La pérdida que se obtiene por invertir en
la elaboración del manual de buenas prácticas cuando las condiciones atmosféricas son
desfavorables es 25 soles y es 15 soles cuando las condiciones atmosféricas son buenas. Además,
por estudios previos se sabe que el 50% de las operaciones en ciertos portuarios se autorizan de
forma normal, el 40% de forma restringida y el 10% ha sido pospuesta hasta que mejore la
situación meteorológica prevista.
1

a. Hallar la distribución a priori. Respuesta: (0.392; 0.246; 0.362)
b. Hallar las pérdidas esperadas posteriores y la regla de Bayes.
c. Calcular el riesgo de Bayes.
3. Se realizó un estudio sobre el riesgo de contraer una enfermedad en los árboles del centro de
Lima. Las probabilidades asociadas a la edad de un árbol según el riesgo de contraer la
enfermedad se presentan a continuación:
Edad (en meses)
Riesgo
Menos de 10 De 10 a 15 Más de 15
Alto riesgo 0.11 0.33 0.56
Bajo riesgo 0.22 0.25 0.53
No tiene riesgo 0.44 0.22 0.34
Suponga que un ingeniero forestal está interesado en aplicar una dosis de vitaminas a estos
árboles. La pérdida que se obtiene por no aplicar la dosis cuando el árbol tiene un alto riesgo es
12 soles, pero si tiene un bajo riesgo se reduce a 6 soles. La pérdida por aplicar la dosis cuando el
árbol no tiene riesgo es 20 soles, pero si tiene bajo riesgo se reduce a 5 soles. Se sabe que el 50%
de los árboles del centro de Lima tiene un alto riesgo, el 20% un bajo riesgo y el 30% no tiene
riesgo.
a. Hallar la distribución posterior y las pérdidas esperadas posteriores.
b. Calcular la regla y el riesgo de Bayes. Presentar la distribución marginal. Respuesta: Regla de
Bayes ={No aplica, Aplica, Aplica}, Riesgo = 5.064 soles
4. Un dispositivo ha sido creado para clasificar a un paciente con VIH – SIDA en una etapa
correspondiente de la enfermedad. Este dispositivo mide la variable aleatoria 𝑦, como la
concentración de linfocitos por microlitro, cuya función de densidad es exponencial con
parámetro 𝜃, además se tiene que 𝜃~Gamma(𝛼 = 1,𝛽 = 0.004). Si 𝜃 ≤ 200, el paciente es
catalogado en una etapa crítica, si 200 < 𝜃 ≤ 400 la etapa de la enfermedad es moderada,
mientras que si 𝜃 > 400, el paciente presenta la enfermedad en su etapa inicial. La pérdida (en
soles) de una clasificación equivocada en la etapa de la enfermedad de un paciente está dada en
la siguiente tabla:
Etapa clasificada como
Verdadera Etapa
Crítica Moderada Inicial
Crítica 0 1 2
Moderada 1 0 2
Inicial 3 2 0
Hallar la distribución posterior y las pérdidas esperadas posteriores cuando 𝑦 = 0.005. ¿Cómo
clasificaría la etapa de la enfermedad del paciente? Respuesta: 𝒢(2,0.009). Se clasifica como
crítica.
5. En una fábrica de papel se lleva un registro del tiempo que tardan los trabajadores en efectuar el
recambio manual de bobinas (operación que se repite varias veces al día), ya que durante ese
tiempo el proceso de producción se detiene. Se sabe que el tiempo de recambio tiene una
distribución uniforme en el intervalo (0,𝜃). Se toma la información de los tiempos de recambio
del último día que son (en minutos) 10, 13, 8, 14 y 10. Registros de años pasados indican que 𝜃
tiene una distribución Pareto(𝛼 = 5, 𝛽 =3). La pérdida por dejar que el recambio se siga
efectuando en forma manual es 5𝜃 (en miles de dólares), mientras que el precio de adquirir un
equipo para automatizar el recambio es de 80 000 dólares.
2

a.  ¿Cuál es la decisión de Bayes? Respuesta: La decisión de Bayes es dejar que el recambio se
siga efectuando de forma manual, ya que su pérdida esperada posterior es 77.8
b.  Calcular el riesgo de Bayes. Respuesta: 77.8 miles dólares

6.  Se desea clasificar a un paciente con insuficiencia renal en una de las tres etapas de la enfermedad
según la tasa de filtración glomerular (TFG), medida por un dispositivo que introduce error en la
medición. El valor observado del dispositivo tiene distribución normal(𝜃,𝜎2 = 25), siendo 𝜃 la
verdadera TFG cuya distribución es normal(𝜇 = 60,𝜏2 = 100). Cada etapa de la enfermedad se
|     |     |     |     | 0   | 0   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
clasifica de la siguiente manera: etapa crítica: si 𝜃 < 40, etapa moderada: si 40 ≤ 𝜃 < 50 y etapa
inicial: si 𝜃 ≥ 50. La pérdida (en soles) asociada a una clasificación incorrecta está dada en la
siguiente tabla:

Etapa clasificada como
Verdadera Etapa
|           |     |     | Crítica  |     | Moderada  |     | Inicial  |
| --------- | --- | --- | -------- | --- | --------- | --- | -------- |
| Crítica   |     |     | 0        |     | 2         |     | 3        |
| Moderada  |     |     | 1        |     | 0         |     | 1        |
| Inicial   |     |     | 3        |     | 2         |     | 0        |

Se  ha  obtenido  una  lectura  del  dispositivo  en  un  paciente  obteniéndose  𝑦 = 40.  ¿Cómo
clasificaría la etapa de la enfermedad del paciente? Respuesta: Se clasifica como moderada
(perdida esperada posterior = 0.5508059)

7.  Un empresario petrolero debe decidir cómo financiar la perforación de un pozo cuyo costo es
100000 dólares. El empresario tiene tres opciones disponibles: financiar la perforación con
recursos propios (reteniendo todas las ganancias), aceptar 70000 dólares de inversionistas y
pagarles el 50% de todas las utilidades y aceptar 120000 dólares de inversionistas y pagarles el
90% de las ganancias. Las ganancias serán 3𝜃 dólares, donde 𝜃 es el número de barriles de
petróleo. De experiencia pasadas se sabe que 𝜃 = 0 con probabilidad 0.9, y para 𝜃 > 0 se tiene
la función de densidad:

|     |     |      | 0.1    |       | 𝜃     |     |     |
| --- | --- | ---- | ------ | ----- | ----- | --- | --- |
|     |     | 𝑓(𝜃) | =      | exp{− |       | }   |     |
|     |     |      | 300000 |       | 30000 |     |     |

Una prueba geológica es ejecutada para evaluar la presencia de petróleo en el área dada. La prueba
indica el tipo de estructura geológica, 𝑦 , 𝑦  o 𝑦 , que está presente en el área. Se sabe que:
|     |     |     | 1 2 | 3   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |

𝜃
|     |     |     | 0.8exp{− |     | }   | 𝑦   | = 𝑦 |
| --- | --- | --- | -------- | --- | --- | --- | --- |
|     |     |     |          |     |     |     | 1   |
100000
|     | 𝑓(𝑦|𝜃) |     |     | 0.2 |     | 𝑦   | = 𝑦 |
| --- | ------ | --- | --- | --- | --- | --- | --- |
|     |        | =   |     |     |     |     | 2   |

|     |     |     | 0.8(1−exp{− |     | 𝜃   | }) 𝑦 | = 𝑦 |
| --- | --- | --- | ----------- | --- | --- | ---- | --- |
|     |     |     | {           |     |     |      | 3   |
100000

a.  Hallar las pérdidas esperadas posteriores y la regla de Bayes.
b.  Calcular el riesgo de Bayes.

8.  Hallar el estimador para 𝜃 considerando la función pérdida definida por:

|     |     |     | 𝑘   | (𝜃−𝑎) | si  𝜃 | ≥ 𝑎 |     |
| --- | --- | --- | --- | ----- | ----- | --- | --- |
0
|     |     | 𝐿(𝜃,𝑎) | = { |     |     |     |     |
| --- | --- | ------ | --- | --- | --- | --- | --- |
(𝑎−𝜃)
|     |     |     | 𝑘   |     | si  𝜃 | < 𝑎 |     |
| --- | --- | --- | --- | --- | ----- | --- | --- |
1
| donde 𝑘 > 0 y 𝑘 > | 0.  |     |     |     |     |     |     |
| ----------------- | --- | --- | --- | --- | --- | --- | --- |
0 1

3

9. Hallar el estimador para 𝜃 considerando la función pérdida:
𝐿(𝜃,𝑎) = 𝑤(𝜃)(𝑎−𝜃)2
Respuesta: 𝜃̂ = 𝐸[𝜃𝑤(𝜃)]
𝐸[𝑤(𝜃)]
10. Una financiera está realizando auditorías internas debido a las regulaciones para la prevención de
lavado de activos que exige un organismo del Gobierno. Si se define 𝜃 como la probabilidad de
que un cliente sea considerado sospechoso y se sabe que la distribución a priori es beta(9, 11).
a. Hallar la distribución posterior si en una muestra de 15 clientes se obtuvo que 7 de ellos han
sido considerados sospechosos. Respuesta: ℬℰ(𝛼 = 16,𝛽 = 19)
15 15
b. Estimar 𝜃 bajo la función pérdida cuadrática, valor absoluto y 0-1. Respuesta: 0.4571429,
0.4563173 y 0.4545455 respectivamente.
c. Obtener un intervalo de credibilidad central y de máxima densidad posterior del 98% para 𝜃.
Respuesta: (0.2709096, 0.650474) y (0.2693377, 0.6488234) respectivamente.
d. Se desea probar si la probabilidad que un cliente sea considerado sospechoso es mayor del
50%. Calcular el odds a priori, el odds posterior y el factor de Bayes. Respuesta: 0.4788589,
0.4363599 y 0.9112496 respectivamente.
11. Una organización sin fines de lucro evalúa el tiempo (en miles de horas) que los estudiantes
dedican a realizar trabajo voluntario cada mes. Se toma una muestra aleatoria de 5 estudiantes y
se pregunta cuánto tiempo dedicaron a trabajar voluntariamente el mes pasado encontrando una
media de ocho horas. Se sabe que la distribución fundamental es exponencial con parámetro 𝜃,
cuya distribución a priori es proporcional a 𝜃3exp{−2𝜃}.
a. Hallar la distribución posterior. Respuesta: 𝒢(𝛼 = 9,𝛽 = 2.04)
5 5
b. Estimar 𝜃 bajo la función pérdida cuadrática, valor absoluto y 0-1. Respuesta: 4.411765,
4.249486 y 3.921569 respectivamente.
c. Obtener un intervalo de credibilidad central y de máxima densidad posterior del 94% para 𝜃.
Respuesta: (2.086271, 7.559983) y (1.840867, 7.176402) respectivamente.
d. Suponga que se desea probar 𝐻 :𝜃 ≤ 2.5 versus 𝐻 :𝜃 > 2.5. Calcular el odds a priori, el
0 1
odds posterior y el factor de Bayes. Respuesta: 0.3605922, 12.36583 y 34.29312
respectivamente.
12. Suponga que un niño recibe una prueba de inteligencia. Además, la nota obtenida en la prueba
tiene distribución normal con media 𝜃 y varianza 100, donde 𝜃 es el verdadero IQ del niño.
También se sabe que 𝜃~normal(100,225).
a. Si el niño obtiene un puntaje de 115 en la prueba, calcular la distribución posterior para 𝜃.
Respuesta: 𝒩(𝜇 = 110.3846,𝜏2 = 69.23077)
1 1
b. Calcular el intervalo de máxima densidad posterior del 95% para 𝜃. Respuesta: (94.07671,
126.69249)
c. El niño que toma la prueba de inteligencia puede ser clasificado como debajo del promedio
IQ (menor que 100) o arriba del promedio (mayor que 100). Formalmente se desea probar
𝐻 :𝜃 ≤ 100 versus 𝐻 :𝜃 > 100. Considerando el puntaje de 115 obtenido en la prueba,
0 1
calcular la probabilidad posterior de cada hipótesis, el odds a priori, el odds posterior.
Respuesta: 1.0, 8.433779 y 8.433779 respectivamente.
13. El tiempo de espera (en minutos) para ser atendido en las cajas al pagar cierta mercancía tiene
distribución exponencial con parámetro 𝜆 y que su distribución a priori es gamma(1, 1). En una
muestra de 10 registros se encontró una media y desviación estándar de 5.25 y 44.95
respectivamente.
4

a. Hallar la distribución posterior. Respuesta: 𝒢(𝛼 = 11,𝛽 = 53.5)
10 10
b. Estimar 𝜆 bajo la función pérdida cuadrática, valor absoluto y 0-1. Respuesta: 0.2056075,
0.1994116 y 0.1869159 respectivamente.
c. Obtener un intervalo de credibilidad central y de máxima densidad posterior del 92% para 𝜆.
Respuesta: (0.1109374, 0.3258622) y (0.1010202, 0.3115055) respectivamente.
d. Si el gerente de la tienda afirma que el tiempo medio de espera es menor a 7 minutos. Presentar
las hipótesis, calcular el odds a priori, el odds posterior y el factor de Bayes. Respuesta:
6.511901, 5.652806 y 0.8680731 respectivamente.
14. Una máquina empacadora de arroz llena bolsas de un kilogramo. En teoría, la distribución de los
pesos de las bolsas de arroz debería ser normal, con una media de 1000 gr y una desviación
estándar de 10 gr. Para controlar estos valores, se seleccionan periódicamente muestras aleatorias
de bolsas para verificar su peso. En una muestra de diez bolsas se obtuvieron los siguientes pesos:
1017, 1019, 998, 1013, 1014, 982, 1030, 1001, 1003 y 991.
a. Hallar la distribución posterior considerando una distribución a priori para la media
normal(1000, 100).
b. Obtener un intervalo de máxima densidad posterior del 90%. Respuesta: (1001.22, 1011.14)
15. En un sistema informático distribuido se desea analizar el tiempo de respuesta (en segundos) de
un microservicio crítico que procesa solicitudes de usuarios. Debido a la arquitectura del sistema
y a la presencia de múltiples fuentes de latencia, el tiempo de respuesta presenta una variabilidad
que depende de un parámetro desconocido 𝜃 > 0, asociado a la estabilidad y eficiencia del
servicio. Estudios de rendimiento indican que el comportamiento probabilístico del tiempo de
respuesta puede modelarse mediante la siguiente función de densidad:
√2 𝑦2
𝑓(𝑦|𝜃) = exp{− } 𝑦 > 0,𝜃 > 0
√𝜃𝜋 2𝜃
Para evaluar el desempeño actual del microservicio, el ingeniero de sistemas registra 5 tiempos
de respuesta independientes correspondientes a una muestra de solicitudes procesadas en distintos
momentos bajo condiciones normales de operación, obteniendo: 1.31, 2.16, 1.83, 3.21 y 2.91. De
experiencias pasadas se sabe que la distribución de 𝜃 es sesgada hacia la derecha cuya media es
4 y su punto más alto se obtiene cuando 𝜃 = 2. Suponga que se decide utilizar una distribución
gamma inversa (𝛼,𝛽) para 𝜃. Sugerencia: Usar la función qinvgamma(p = , alpha =, beta = )
dentro de la librería extraDistr.
a. Hallar la distribución posterior. Respuesta: 𝒢ℐ(𝛼 = 5.5,𝛽 = 22.2514)
5 5
b. Obtener el estimador de 𝜃 para la función pérdida cuadrática, valor absoluto y 0 – 1.
Respuesta: 4.9447, 4.30353 y 3.4233 respectivamente.
c. Presentar el intervalo de credibilidad central y de máxima densidad posterior del 90% para 𝜃.
Respuesta: (2.26188, 9.727785) y (1.743203, 8.170592) respectivamente.
d. Se desea probar 𝐻 :𝜃 ≤ 2 versus 𝐻 :2 < 𝜃 ≤ 4. Calcular el odds posterior y el factor de
0 1
Bayes. ¿Cuál es su decisión?
16. En una planta de manufactura se desea evaluar la calidad superficial de piezas metálicas
producidas en un proceso de pulido automatizado. La variable de interés representa una medida
positiva del índice de rugosidad superficial (en micrómetros), la cual depende del parámetro
desconocido 𝜃 > 0 asociado a las condiciones del proceso (presión de pulido, velocidad y tipo de
abrasivo). Se sabe que la distribución de esta medida de calidad puede modelarse mediante la
siguiente función de densidad:
5

𝑦 𝑦2
𝑓(𝑦|𝜃) = exp{− } 𝑦 > 0,𝜃 > 0
𝜃 2𝜃
Para monitorear el desempeño del proceso, el ingeniero de calidad toma cinco observaciones
independientes del índice de rugosidad en piezas seleccionadas aleatoriamente de la línea de
producción, obteniendo: 1.31, 2.16, 1.82, 3.21 y 2.81. De experiencias pasadas se sabe que la
distribución de 𝜃 es sesgada hacia la derecha cuya media es cuatro y su punto más alto se obtiene
cuando 𝜃 = 2. Suponga que se decide utilizar una distribución gamma inversa (𝛼,𝛽) para 𝜃.
a. Hallar la distribución posterior.
b. Hallar el estimador de 𝜃 para la función pérdida cuadrática, valor absoluto y 0 – 1.
c. El proceso de producción se encuentra bajo control siempre que 𝜃 no supere el valor estándar
definido en 3. Calcular el odds posterior. ¿Se puede afirmar que el proceso de producción se
encuentra bajo control?
17. Una máquina produce tornillos cuya longitud tiene distribución normal con media 4 centímetros.
La variabilidad en la longitud de los tornillos puede tener un impacto significativo en la calidad,
el funcionamiento y los costos de producción. Por lo tanto, es fundamental implementar medidas
de control para garantizar que los tornillos se fabriquen dentro de las tolerancias especificadas.
Se toma una muestra aleatoria de 12 tornillos y se mide su longitud en centímetros, obteniéndose
los siguientes resultados:
4.990 5.018 4.991 4.995 5.022 4.997
4.995 5.009 4.972 4.991 5.004 5.022
a. Hallar la distribución posterior considerando que la distribución a priori para 𝜎2~𝜒2 inv
esc(𝜐 = 5,𝜎2 = 0.065).
0 0
b. Hallar el estimador de 𝜎2 para la función pérdida cuadrática, valor absoluto y 0 – 1.
c. Presentar el intervalo de máxima densidad posterior del 96% para 𝜎2.
d. Evaluar 𝜎 ≤ 0.8 versus 0.8 < 𝜎 < 1.1. Presentar las hipótesis, el odds posterior y la
conclusión.
18. Se sabe que el tiempo de espera por un autobús en un paradero a cierta hora del día tiene una
distribución uniforme en el intervalo(0,𝜃). Por información de otras rutas similares se tiene que
a priori 𝜃 tiene distribución de Pareto(𝛼 = 5,𝛽 = 3). Suponga que los tiempos de espera
observados en este paradero son 10, 3, 2, 5 y 14.
a. Hallar la distribución posterior para 𝜃.
b. Hallar el estimador de 𝜃 para la función pérdida cuadrática, valor absoluto y 0 – 1.
c. Se desea probar 𝐻 :𝜃 ≤ 15 versus 𝐻 :𝜃 > 15. Calcular el odds posterior y el factor de Bayes.
0 1
¿Cuál es su decisión?
19. Suponga que se toma una muestra aleatoria de tamaño 𝑛 desde la distribución:
En una planta de manufactura se monitorean las desviaciones de calibración (en milímetros) de
una máquina de corte automático respecto al valor nominal. Estas desviaciones pueden ser
positivas o negativas dependiendo de si el corte se adelanta o se retrasa, por lo que se modelan
mediante una distribución Laplace, adecuada para errores centrados en cero pero con colas más
pesadas que la normal, cuya función de densidad es:
𝜆
𝑓(𝑦|𝜆) = exp{−𝜆|𝑦|} 𝑦 ∈ ℝ,𝜆 > 0
2
6

y desde estudios históricos del proceso en plantas similares, el departamento de ingeniería
industrial considera que que la distribución a priori de 𝜆 es gamma(𝛼,𝛽).
a. Hallar la distribución posterior considerando una muestra de tamaño 𝑛 obtenida desde la
distribución fundamental.
b. Suponga que la distribución a priori para 𝜆 es gamma(8, 2) y se desea probar 𝐻 :𝜆 ≤ 2 versus
0
𝐻 :𝜆 > 2 usando la siguiente muestra:
1
0.252 - 0.414 0.128 - 0.951 0.212 - 1.542 - 1.159
- 0.094 - 0.756 0.371 - 0.503 1.327 - 0.232 0.652
Calcular el odds a priori, el odds posterior y el factor de Bayes.
20. Se recibe un cargamento de microprocesadores y se elige una muestra de tamaño diez
obteniéndose tres microprocesadores defectuosos. Por cargamentos del pasado se sabe que, a
priori 𝜃, la proporción de microprocesadores defectuosos sigue una distribución beta(1, 8).
Encontrar el estimador para 𝜃 bajo la función pérdida:
(𝜃 −𝑎)2
𝐿(𝜃,𝑎) =
𝜃(1−𝜃)
Respuesta: 0.1764706
21. Se decide analizar el tiempo de falla (en miles de horas) de un componente de un sistema de riego.
Se asume que la distribución fundamental es exponencial con parámetro 𝜃 cuya distribución a
priori es gamma(5, 2). En una muestra de 10 componentes se obtuvo un tiempo promedio de 2.9
miles de horas.
a. Calcule el estimador para 𝜃 usando la función pérdida:
1 𝑎(𝑎−2𝜃)
𝐿(𝜃,𝑎) = +
𝜃 𝜃3
Respuesta: 0.3870968
b. ¿Se puede afirmar que el tiempo medio de falla de dicho componente es inferior a 4 horas?
Presentar las hipótesis, calcular el odds a priori, el odds posterior y el factor de Bayes.
22. Se desea evaluar el efecto de un lubricante sobre el rendimiento de los automóviles. En una
muestra aleatoria de veinte vehículos que usaron el lubricante, doce tuvieron un rendimiento por
encima del promedio. Sea 𝜃 la proporción de vehículos que tienen un rendimiento por encima del
promedio luego de usar el lubricante. Se asume que 𝜃 tiene distribución a priori beta(6, 10).
a. Calcule el estimador para 𝜃 usando la función pérdida:
𝐿(𝜃,𝑎) = 𝜃−4 +𝑎(𝑎−2𝜃)𝜃−6
b. El fabricante afirma que la proporción de vehículos que usaron su lubricante y tienen un
rendimiento por encima del promedio es superior al 70%. Presentar las hipótesis, calcular el
odds a priori, el odds posterior y el factor de Bayes.
23. Un container con una gran cantidad de repuestos originales es recibido por cierto importador de
la capital. El importador decide elegir al azar cinco de los repuestos, desde el container, para
determinar si son defectuosos. Por experiencias previas, se considera que 𝜃, la proporción de
7

artículos defectuosos en el container, tiene distribución a priori beta(1, 9). Obtener el intervalo de
máxima densidad posterior del 95% para 𝜃, si en la muestra no se obtuvieron repuestos
defectuosos. Respuesta: (0, 0.192636)
24. Suponga que 𝑓(𝑦|𝜃) = exp{−(𝑦−𝜃)} para 𝑦 ≥ 𝜃 y que la distribución a priori es:
2
𝑓(𝜃) = 𝜃 ≥ 0
𝜋(1+𝜃2)
a. Obtener la distribución posterior, considerando que 𝑦 = 5.
b. Obtener un intervalo de máxima densidad posterior del 92% para 𝜃.
25. Se tiene una muestra aleatoria 𝑦
1
,𝑦
2
,⋯,𝑦
𝑛
desde la distribución 𝒰(𝜃 −1,𝜃 +1 ,). Considerando
2 2
una distribucion a priori no informativa 𝑓(𝜃) ∝ 1, probar que la probabilidad posterior, de que 𝜃
se encuentre en el intervalo 𝐶, esta dada por:
−1
(1+𝑦 −𝑦 ) ∫ 𝐼 (𝜃)𝑑𝜃
(1) (𝑛) 𝐴
𝐶
donde 𝑦 = min{𝑦 }, 𝑦 = max{𝑦 }, 𝐴 = (𝑦 −1,𝑦 +1) e 𝐼 es una función indicadora.
(1) 𝑖 (𝑛) 𝑖 (𝑛) (1)
2 2
26. Suponga que 𝐲 = (𝑦 ,⋯,𝑦 ) tiene distribución multinomial(𝑛,𝛉) y que 𝛉 tiene distribución a
1 𝑘
priori Dirichlet(𝛂) donde 𝛂 = (𝛼 ,⋯,𝛼 ).
1 𝑘
a. Hallar el estimador de 𝛉 bajo la función pérdida: 𝐿(𝛉,𝐚) = ∑𝑘 (𝜃 −𝑎 )2.
𝑖=1 𝑖 𝑖
b. Hallar el riesgo de Bayes asociado al estimador de 𝛉 bajo la función pérdida anterior.
La Molina, 24 de octubre del 2026
8
