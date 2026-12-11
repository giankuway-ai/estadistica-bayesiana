Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026 – 2
Grupo I
Dr. Carlos López de Castilla Vásquez: clopez@lamolina.edu.pe
Segunda Práctica Dirigida de Estadística Bayesiana
1. En una empresa dedicada a la producción de componentes electrónicos, se implementa un proceso
de control de calidad con el objetivo de monitorear la proporción de artículos defectuosos que
salen de su línea de producción. Para evaluar el desempeño reciente del proceso, el departamento
de calidad selecciona una muestra aleatoria de 20 artículos, obteniendo los siguientes resultados:
1 1 1 0 1 1 1 0 1 1
0 1 1 0 1 1 0 1 0 0
Se considera que a priori 𝜃, la probabilidad que un artículo sea defectuoso, tiene distribución
beta(𝛼 = 1,𝛽 = 3).
a. Hallar la distribución posterior para 𝜃. Respuesta: ℬℰ(𝛼 = 14,𝛽 = 10)
20 20
b. ¿Cuál es la probabilidad posterior que el porcentaje de artículos defectuosos sea mayor a 60%
pero menor a 90%? Respuesta: 0.4437373
c. Calcular la probabilidad que en una nueva muestra de tamaño 10, más de la mitad de los
artículos sean defectuosos. Respuesta: 0.5808491
2. Una financiera se encuentra realizando auditorías internas debido a las regulaciones para la
prevención del lavado de activos que exige la SBS. Se desea estimar la proporción de sus cuentas,
cuyas operaciones la califican como sospechosas. Se selecciona una muestra aleatoria de 16
cuentas. Los resultados obtenidos se presentan a continuación:
0 1 0 0 1 0 0 0
1 0 0 0 0 1 0 0
donde 𝑦 = 1 indica que la cuenta es sospechosa y 𝑦 = 0 en caso contrario. Suponga que se decide
usar una distribución a priori conjugada con parámetro 𝛼 = 2 y media 0.04.
a. Calcular la probabilidad posterior de que la proporción de cuentas que califican como
sospechosas sea mayor del 5%. Respuesta: 0.8941257
b. Calcular la probabilidad que, en una nueva muestra de seis cuentas, más de una califique como
sospechosa. Respuesta: 0.1038483
3. Se conoce como placenta previa a la condición inusual del embarazo en la cual la placenta está
implantada muy debajo del útero, obstruyendo la salida natural del feto por la vagina. Un estudio
relativo al sexo de los nacimientos con placenta previa encontró que, de una muestra de 980
nacimientos, 437 fueron niñas. Suponga que la distribución a priori conjugada tiene parámetros
𝛼 = 2 y media 0.08.
a. Calcular la probabilidad posterior de que la proporción de nacimientos con placenta previa
que resultan niñas sea mayor del 45%. Respuesta: 0.1995043
b. Calcular la probabilidad que, en una nueva muestra de ocho nacimientos con placenta previa,
más de la mitad sean niñas. Respuesta: 0.2366276
1

4. Una máquina empaca bolsas de arroz de un kilogramo. En teoría, la distribución de los pesos de
las bolsas de arroz debiera ser normal, con una desviación estándar de 10 gramos. Para controlar
estos valores periódicamente se seleccionan muestras aleatorias de bolsas para verificar su peso.
En una muestra de 10 bolsas se obtuvieron los siguientes pesos:
1017 1019 998 1013 1014 982 1030 1001 1003 991
Asumir que la distribución a priori para la media es normal con media 1000 gramos y desviación
estándar 10 gramos.
a. Hallar la distribución posterior para la media. Respuesta: 𝒩(𝜇 = 1006.182,𝜏2 = 9.0909)
10 10
b. Calcular la probabilidad posterior que el peso promedio de las bolsas de arroz sea menor de
1008 gramos. Respuesta: 0.7267532
c. Obtener la probabilidad que el peso promedio, obtenido en una nueva muestra de 5 bolsas,
sea mayor de 1005 gramos. Respuesta: 0.5867197
5. En ciertos experimentos, el error cometido en la determinación de la solubilidad de una sustancia
es una variable aleatoria con distribución normal cuya desviación estándar es 0.025 mol/L. Los
errores observados en una muestra de doce determinaciones de solubilidad se presentan a
continuación:
0.024 -0.032 -0.038 -0.022 -0.047 0.025 0.038 -0.031 0.026 0.015 -0.018 -0.014
La información inicial sobre el parámetro desconocido es que su distribución es simétrica con
respecto de cero, unimodal y su primer cuartil es – 0.02023. Las especificaciones técnicas con
respecto al error requieren que su valor se encuentre en el intervalo 0 ± 0.01.
a. Obtener los parámetros de la distribución posterior. Respuesta: 𝒩(𝜇 =
12
−0.05829174,𝜏2 = 4.923289×10−5)
12
b. Calcular la probabilidad posterior que el error medio cometido en la determinación de la
solubilidad se encuentre fuera de las especificaciones técnicas. Respuesta: 0.2881518
c. ¿Cuál es la probabilidad que, en una nueva muestra, el error cometido en la determinación de
la solubilidad se encuentre dentro de las especificaciones técnicas? Respuesta: 0.2927467
6. En un estudio de contaminación del aire realizado en una estación experimental, de 12 muestras
diferentes de aire se obtuvieron los siguientes montos de materia orgánica suspendida soluble en
benceno (en microorganismos por metro cúbico):
2.212 1.839 3.152 2.608 2.456 2.747
2.913 1.265 2.346 2.333 1.909 2.333
Suponga que el monto de materia orgánica suspendida soluble en benceno tiene distribución
normal con media 2 microorganismos por metro cúbico y varianza desconocida, cuya distribución
a priori es 𝜒2 inv esc(𝜐 = 2,𝜎2 = 4).
0 0
a. Hallar la distribución posterior para la varianza. Respuesta: 𝜒2 inv esc(𝜐 = 14,𝜎2 =
12 12
0.8755105)
b. Calcular la probabilidad posterior que la desviación estándar sea menor de 1.2
microorganismos por metro cúbico. Respuesta: 0.8609911
c. Obtener la probabilidad que en una nueva muestra de aire el monto de materia orgánica
suspendida soluble en benceno sea mayor de 2.5 microorganismos por metro cúbico.
Respuesta: 0.3007357. Usar la función pst(q = , mu = theta, sigma = 𝜎 , nu = 𝜐 ) dentro de la
𝑛 𝑛
librería LaplacesDemon.
2

7. Una máquina produce tornillos cuya longitud tiene distribución normal con media 5 centímetros.
La variabilidad en la longitud de los tornillos puede tener un impacto significativo en la calidad,
el funcionamiento y los costos de producción. Por lo tanto, es fundamental implementar medidas
de control para garantizar que los tornillos se fabriquen dentro de las tolerancias especificadas.
Se toma una muestra aleatoria de 12 tornillos y se mide su longitud, obteniéndose los siguientes
resultados:
4.990 5.018 4.991 4.995 5.022 4.997
4.995 5.009 4.972 4.991 5.004 5.022
Suponga que la distribución a priori para 𝜎2~𝜒2 inv esc(𝜐 = 2,𝜎2 = 0.065).
0 0
a. Calcular la probabilidad posterior de que desviación estándar de la longitud de los tornillos
sea menor de 0.1 centímetros. Respuesta: 0.5069865
b. Si se elige al azar un nuevo tornillo, ¿cuál es la probabilidad que tenga una longitud mayor de
5.05 centímetros? Respuesta: 0.3076454
8. En un laboratorio clínico, un tecnólogo médico está analizando muestras de sangre para estudiar
la concentración de glóbulos rojos en pacientes con sospecha de anemia. Para ello, utiliza un
microscopio y divide cada muestra en pequeños cuadrantes de observación de igual tamaño. Se
sabe por estudios previos que el número de glóbulos rojos observados en cada cuadrante sigue
una distribución de Poisson con parámetro desconocido 𝜃, el cual representa la tasa promedio de
glóbulos rojos por cuadrante. Los resultados obtenidos en una muestra de 8 cuadrantes se
presentan a continuación:
3 0 1 2 1 3 2 1
Suponiendo que la distribución a priori para 𝜃~𝒢(𝛼 = 12,𝛽 = 5).
a. Obtener la distribución posterior para 𝜃. Respuesta: 𝒢(𝛼 = 25,𝛽 = 13)
8 8
b. Calcular la probabilidad posterior de que la tasa promedio de glóbulos rojos por cuadrante sea
mayor a 2. Respuesta: 0.3959266
c. ¿Cuál es la probabilidad de que el número de globos rojos, en un nuevo cuadrante de sangre,
sea menor que 2? Respuesta: 0.4368371
d. ¿Cuál es la probabilidad que el número promedio de glóbulos rojos, en una nueva muestra de
10 cuadrantes de sangre, sea mayor de 1.2? Respuesta: 0.8837152
9. Un grupo de agrónomos está estudiando la presencia de malezas invasoras en cultivos de trigo en
una determinada región agrícola. Las malezas compiten con el trigo por recursos esenciales como
luz, agua y nutrientes, afectando el rendimiento del cultivo. Se sabe que el número de malezas
invasoras por metro cuadrado sigue un modelo de Poisson con parámetro 𝜆. Se seleccionan al
azar 8 cuadrantes de un metro cuadrado en las parcelas de trigo, obteniendo un total de 167
malezas invasoras. A partir de estudios previos en la misma región, los agrónomos creen que el
número promedio de malezas invasoras por metro cuadrado sigue una distribución a priori
conjugada con parámetro 𝛼 = 12 con una media igual a 3.
a. Calcular la probabilidad posterior de que el número promedio de malezas por metro cuadrado
sea mayor a 14. Respuesta: 0.7923503
b. Suponga que la semana siguiente se examinará un nuevo cuadrante de un metro cuadrado,
elegido al azar. Calcular la probabilidad de encontrar menos de 16 malezas invasoras.
Respuesta: 0.5763454
3

10. Una agencia de monitoreo ambiental evalúa la calidad del aire en una zona urbana con alto tráfico
vehicular. Como indicador, se mide el número de partículas contaminantes finas (PM2.5) por
unidad de volumen de aire en distintos puntos de la ciudad. Para el análisis se toma una muestra
de 10 puntos de monitoreo, seleccionados aleatoriamente durante un mismo periodo de tiempo,
obteniéndose los siguientes valores:
2 1 0 3 2 1 2 1 0 3
Se asume que el número de partículas por unidad de volumen sigue una distribución de Poisson
con parámetro 𝜃, que representa la tasa promedio de contaminación. Con base en estudios previos
en zonas similares, se asume que la tasa sigue una distribución a priori conjugada con parámetro
𝛼 = 10 y variancia 0.625.
a. Obtener la distribución posterior para 𝜃. Respuesta: 𝒢(𝛼 = 25,𝛽 = 14)
10 10
b. ¿Cuál es la probabilidad de que el número de partículas contaminantes, en un nuevo punto de
monitoreo, sea menor que 3? Respuesta: 0.7326198
c. ¿Cuál es la probabilidad de que el número total de partículas contaminantes, en una nueva
muestra de 10 puntos de monitoreo, sea mayor que 15? Respuesta: 0.6426958
11. La duración de un modelo de batería tiene una distribución exponencial con parámetro 𝜆 cuya
distribución a priori es 𝜆 ~𝒢(𝛼 = 8,𝛽 = 4). En una muestra de 10 baterías se registraron las
siguientes duraciones (en miles de horas):
5.3 4.8 5.5 4.7 5.2 5.0 4.6 5.1 4.9 5.4
a. Hallar la distribución posterior para 𝜆. Respuesta: 𝒢(𝛼 = 18,𝛽 = 54.5)
10 10
b. Obtener la probabilidad posterior de que el parámetro se encuentre entre 0.2 y 0.4. Respuesta:
0.7904942
c. Calcular la probabilidad que la duración de una nueva batería sea mayor de 6000 horas.
Respuesta: 0.152595. Considerar que si 𝑦̃ = 𝑦̃ y se define 𝑤̃ = 𝑦̃ +𝛽 , entonces
𝑖 𝑛
𝑤̃|𝐲~𝒫𝒶(𝛼 ,𝛽 ). Usar la función ppareto(q, a = 𝛼 , b = 𝛽 ) dentro de la librería extraDistr.
𝑛 𝑛 𝑛 𝑛
d. ¿Cuál es la probabilidad que la duración total, obtenida en una nueva muestra de 5 baterías,
se encuentre entre 15000 y 35000 horas? Respuesta: 0.4367967. Considerar que si 𝑦̃ =
∑𝑚 𝑦̃ y se define 𝑤̃ = 𝛼𝑛 𝑦̃, entonces 𝑤̃|𝐲~ℱ(2𝑚,2𝛼 ). Usar la función pf(q, df1 = 2𝑚,
𝑖=1 𝑖 𝑚𝛽𝑛 𝑛
df2 = 2𝛼 ). También se puede considerar que si 𝑧̃ = 𝑦̃ , entonces 𝑧̃|𝐲~ℬ𝒫(𝑚,𝛼 ) (beta
𝑛 𝑛
𝛽𝑛
prime). Usar la función pbetapr(q, shape1 = 𝑚, shape2 = 𝛼 ) dentro de la librería extraDistr.
𝑛
12. En el área de mantenimiento y gestión de equipos audiovisuales de una universidad, se desea
estudiar la vida útil de las lámparas de los proyectores de cañón, ya que su reemplazo implica
costos económicos y posibles interrupciones en las actividades académicas. Estudios previos
sugieren que el tiempo de duración (en años) de este tipo de lámparas puede modelarse
adecuadamente mediante una distribución exponencial. Los resultados obtenidos en una muestra
de cinco proyectores se muestran a continuación: 4.5, 4.2, 3.8, 4.3 y 3.9. Suponga que la
distribución a priori es conjugada con media dos y varianza uno.
a. Hallar la distribución posterior y sus parámetros. Calcule la probabilidad posterior de que la
tasa de fallas por año de las lámparas sea mayor de 0.5. Respuesta: 0.2023829
b. Calcular la probabilidad que la duración de una nueva lampara de proyector sea mayor de 4
años. Respuesta: 0.2320766
c. ¿Cuál es la probabilidad que la duración total, obtenida en una nueva muestra de 8 lámparas de
proyector de cañón, se encuentre entre 30 y 45 años? Respuesta: 0.1559056
4

13. El tiempo de vida de un foco fabricado por un cierto proceso tiene una distribución exponencial
con parámetro 𝜃. Suponga que la distribución a priori para 𝜃 es gamma con coeficiente de
variación 0.5. Se selecciona una muestra aleatoria de focos y se mide el tiempo de vida de cada
uno de sus elementos. Si se desea que el coeficiente de variación posterior de 𝜃 sea reducido a
0.1, ¿cuántos focos deben conformar la muestra seleccionada? Respuesta: 96 focos

14. Suponga que y = (𝑦 ,⋯,𝑦 ) es una muestra aleatoria de la distribución normal(𝜃,𝜎2), donde 𝜎2
|                                   | 1   | 𝑛   |     |        |     |     |     |     |     |     |
| --------------------------------- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- |
| es un valor conocido, y que 𝜃~𝒩(𝜇 |     |     |     | ,𝜏2).  |     |     |     |     |     |     |
0 0
a.  Hallar la distribución predictiva posterior para la suma en una muestra de 𝑚 observaciones.
|     |     | ,𝑚2𝜏2 | +𝑚𝜎2).  |     |     |     |     |     |     |     |
| --- | --- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- |
Respuesta: 𝒩(𝑚𝜇
|     |     | 𝑛   | 𝑛   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
b.  Hallar la distribución predictiva posterior para la media en una muestra de 𝑚 observaciones.
,𝜏2 +𝜎2
| Respuesta: 𝒩(𝜇 |     |     | ).  |     |     |     |     |     |     |     |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|                | 𝑛   | 𝑛   | 𝑚   |     |     |     |     |     |     |     |

) es una muestra aleatoria de la distribución normal(𝜃,𝜎2), donde 𝜃
| 15. Suponga que y                                    | = (𝑦 | ,⋯,𝑦 |     |     |     |        |     |     |     |     |
| ---------------------------------------------------- | ---- | ---- | --- | --- | --- | ------ | --- | --- | --- | --- |
|                                                      | 1    | 𝑛    |     |     |     |        |     |     |     |     |
| es un valor conocido, y que 𝜎2~𝜒2 inversa escalada(𝜐 |      |      |     |     |     | ,𝜎2).  |     |     |     |     |
|                                                      |      |      |     |     |     | 0      | 0   |     |     |     |
a.  Hallar la distribución predictiva posterior para una nueva observación. Respuesta: 𝒯 (𝜃,𝜎2).
𝜐 𝑛
𝑛
b.  Hallar  la  distribución  predictiva  posterior  para  la  suma  en  una  muestra  de  𝑚  nuevas
| observaciones. Respuesta: 𝒯 |     |     | (𝑚𝜃,𝑚𝜎2).  |     |     |     |     |     |     |     |
| --------------------------- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
|                             |     |     | 𝜐          | 𝑛   |     |     |     |     |     |     |
𝑛

16. Hallar la distribución a priori no informativa de Jeffreys para el parámetro de las siguientes
distribuciones:
|                               |     |     | 𝜃−  | 1 2(1−𝜃)− | 1   |     |     |     |     |     |
| ----------------------------- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- |
| a.  𝑦|𝜃~ℬ(𝜃). Respuesta: 𝑓(𝜃) |     |     | ∝   |           | 2   |     |     |     |     |     |
𝜃−1/2
| b.  𝑦|𝜃~𝒫(𝜃). Respuesta: 𝑓(𝜃) |     |     | ∝   |     |     |     |     |     |     |     |
| ----------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
𝑦|𝜇~𝒩(𝜇,𝜎2), con 𝜎2 valor conocido. Respuesta: 𝑓(𝜇)
| c.  |     |     |     |     |     |     | ∝   | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
d.  𝑦|𝜎2~𝒩(𝜇,𝜎2), con 𝜇 valor conocido. Respuesta: 𝑓(𝜎2) 𝜎−2
∝
| e.  𝑦|𝜆~ℰ(𝜆). Respuesta: 𝑓(𝜆) |     |     | ∝ 𝜆−1  |     |     |     |     |     |     |     |
| ----------------------------- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
f.  𝑦|𝛼 tiene distribución Maxwell cuya función de densidad es:

𝛼𝑦2
|     |     | 𝑓(𝑦|𝛼) | = √ | 2  𝛼3/2𝑦2exp{− |     |     | }   | 𝑦 > 0  |     |     |
| --- | --- | ------ | --- | -------------- | --- | --- | --- | ------ | --- | --- |
|     |     |        |     | 𝜋              |     | 2   |     |        |     |     |

| Respuesta: 𝑓(𝛼) | ∝   | 𝛼−1  |     |     |     |     |     |     |     |     |
| --------------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |

17. Hallar  la  distribución  a  priori  no  informativa  de  Jeffreys  para  𝜃  cuando  la  distribución
fundamental es Rayleigh:

|     |     |     |          | 1      |     | 𝑦2  |     |      |     |     |
| --- | --- | --- | -------- | ------ | --- | --- | --- | ---- | --- | --- |
|     |     |     | 𝑓(𝑦|𝜃) = | 𝑦exp{− |     | }   | 𝑦   | > 0  |     |     |
|     |     |     |          | 𝜃2     |     | 2𝜃2 |     |      |     |     |

𝑦2, entonces 𝑤|𝜃 tiene distribución exponencial. Respuesta: 𝑓(𝜃) 𝜃−1
| Sugerencia: Si 𝑤 | =   |     |     |     |     |     |     |     |     | ∝   |
| ---------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

18. Suponga que el número de defectos por metro cuadrado de tela tiene distribución de Poisson con
parámetro 𝜃. Nada es conocido a priori sobre 𝜃 por lo que se considera apropiado usar una
distribución no informativa de Jeffreys. Los resultados obtenidos en una muestra se presentan a
continuación:

| 2   | 1   |     | 0   |     | 0   |     | 3   |     | 2   | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

5

a. Hallar la distribución posterior para 𝜃. Respuesta: 𝒢(𝛼 = 9.5,𝛽 = 7)
7 7
b. ¿Cuál es la probabilidad posterior de que el número promedio de defectos por metro cuadrado
de tela sea mayor de uno? Respuesta: 0.7836913
19. Suponga que se toma una muestra aleatoria de tamaño 𝑛 desde la distribución 𝒫(𝜃) y que la
distribución a priori de 𝜃 es gamma(𝛼,𝛽). Demostrar que la media posterior siempre se encuentra
entre la media a priori y el estimador de máxima verosimilitud para 𝜃. Sugerencia: Considerar
que: E[𝜃|y] = 𝑤E[θ]+(1−𝑤)𝜃̂, siendo 𝜃̂ el estimador de máxima verosimilitud. Hallar 𝑤 y
verificar que 0 < 𝑤 < 1.
20. Suponga que se toma una muestra aleatoria de tamaño 𝑛 desde la distribución ℰ(𝜃) y que la
distribución a priori de 𝜃 es gamma(𝛼,𝛽).
a. Demostrar que la media posterior siempre se encuentra entre la media a priori y el estimador
de máxima verosimilitud para 𝜃.
b. Demostrar que la media posterior, cuando se utiliza una distribución a priori no informativa
de Jeffreys, es igual al estimador de máxima verosimilitud para 𝜃.
21. Suponga que se tienen 𝑛 ensayos independientes de Bernoulli con parámetro 𝜃, cuya distribución
es beta(𝛼,𝛽). Demostrar que la media posterior de 𝜃 se encuentra entre la media de la distribución
a priori y la proporción de éxitos en la muestra.
22. Suponga que se toma una muestra aleatoria de tamaño 𝑛 desde la distribución 𝒩(𝜃,𝜎2), con
varianza conocida. Demostrar que la media posterior se encuentra entre la media a priori y el
estimador de máxima verosimilitud para 𝜇.
23. Data censurada y no censurada en el modelo exponencial:
a. Suponga que 𝑦|𝜃 tiene distribución exponencial con tasa 𝜃 y la distribución a priori para 𝜃 es
gamma(𝛼,𝛽). Suponga que se observa que 𝑦 ≥ 100 pero no se conoce el valor exacto.
Obtener la distribución posterior de 𝜃|𝑦 ≥ 100 en función de 𝛼 y 𝛽. ¿Cuál es la media y la
varianza posterior para 𝜃?
b. En la pregunta anterior, suponga que en lugar de 𝑦 ≥ 100 se observa 𝑦 = 100. ¿Cuál es ahora
la media y la varianza posterior para 𝜃?
24. Demostrar que si 𝑦|𝜃~ℬ(𝜃), la media posterior de 𝜃 es igual al estimador de máxima
verosimilitud cuando se utiliza la distribución a priori de Haldane:
1
𝑓(𝜃) ∝
𝜃(1−𝜃)
25. Suponga que la distribución a priori para 𝜃 es tal que:
1 𝜃 ≥ 0
𝑓(𝜃) = {
0 𝜃 < 0
Se toma una muestra de tamaño 𝑛 = 25 de la distribución normal con media 𝜃 y varianza uno
obteniéndose una media muestral igual a 0.33. Hallar la distribución posterior para 𝜃. Respuesta:
𝑓(𝜃|y) = {
2.098529exp{− 2
2
5 (𝜃−0.33)2} 𝜃 ≥ 0
0 𝜃 < 0
6

26. El número de accidentes de tránsito semanales ocurridos en el distrito de la Molina tiene
distribución de Poisson con parámetro 𝜃. Se decide utilizar a priori una mixtura de las
distribuciones gamma(8, 2) y gamma(9, 3) considerando que la segunda distribución tiene la
mitad del peso asignado a la primera distribución.
a. Hallar la distribución posterior considerando que en una muestra de 20 semanas se observaron
en total 8 accidentes. Sugerencia: usar y <- 8 y t <- 20.
b. Calcular la probabilidad posterior que el número promedio de accidentes de tránsito en el
distrito sea menor de 0.6. Respuesta: 0.2373705
c. Obtener la probabilidad que en, una nueva semana, el número de accidentes de tránsito sea
menor de 2. Respuesta: 0.8301389
27. El número de vehículos atendidos diariamente en un centro de inspección técnica tiene
distribución de Poisson con parámetro 𝜃. Se considera que la distribución a priori es una mixtura
de las distribuciones gamma(27,3) y gamma(16,2) con pesos proporcionales a 2 y 8
respectivamente.. Se elige una muestra de 8 días y debido a una complicación con el personal
encargado de recoger la información, no se puedo registrar el número de vehículos atendidos los
días 4 y 5, pero se sabe que en total fueron 15. Los resultados obtenidos se presentan a
continuación:
Día 1 2 3 4 y 5 6 7 8
Vehículos atendidos 4 1 5 15 5 5 5
a. Hallar la distribución posterior para 𝜃.
b. Calcular la probabilidad posterior que el número promedio de vehículos atendidos
diariamente se encuentre entre 3 y 6. Respuesta: 0.6987234
c. Obtener la probabilidad de atender más de 23 vehículos en una nueva muestra de cinco
semanas. Respuesta: 0.754865
28. Suponga que se realiza un estudio sobre la reproducción de una especie de mariposas en un área
específica. Se sabe que la cantidad de huevos depositados por semana por esta especie sigue una
distribución de Poisson con parámetro 𝜃, que representa la tasa media de puesta de huevos por
semana. Para modelar la distribución a priori, se emplea la siguiente mezcla de distribuciones
gamma:
𝑓(𝜃) = 𝑤 𝒢 (𝛼 = 4,𝛽 )+𝑤 𝒢 (𝛼 ,𝛽 = 2)+𝑤 𝒢 (𝛼 = 5,𝛽 )
1 1 1 1 2 2 2 2 3 3 3 3
considerando que los pesos son proporcionales a 2, 5 y 3 respectivamente y que la media de cada
distribución a priori es 2, 3 y 5 respectivamente.
a. Hallar la distribución posterior si se observa que el número total de huevos depositados en
una muestra de 8 semanas es de 3.
b. Calcular la probabilidad posterior de que la cantidad media de puesta de huevos por semana
sea menor que uno. Respuesta: 0.8212023
29. Una empresa de telecomunicaciones se encuentra interesada en estudiar el número de errores
cometidos al transmitir un bloque de bits a través de un canal de comunicaciones. La empresa
asume que estos errores siguen un proceso de Poisson. Los resultados obtenidos en una muestra
de 25 bloques de bits se muestran a continuación:
Número de errores 1 2 6 8 10
Número de bloques 4 8 6 4 3
7

Suponga que se desea utilizar una distribución a priori usando una mixtura de distribuciones
conjugadas de acuerdo con los siguientes requerimientos:
Distribución Parámetros Peso ∝ Media
1 Forma = 4, Escala inversa = 2
2 Forma = 12, Escala inversa = 2
3 Forma = 9, Escala inversa = 1
a. Obtener la distribución posterior.
b. Calcular la probabilidad posterior de que el número promedio de errores cometidos al
transmitir un bloque de bits sea mayor de 5. Respuesta: 0.3341768
30. Suponga que los gastos de las personas en navidad de un distrito tienen distribución normal con
una desviación estándar de 300 soles. Se considera a priori que el gasto promedio está definido
por una mixtura de distribuciones a priori: normal con media 1500 soles y desviación estándar
200 soles y normal con media 1000 soles y desviación estándar 100 soles. Se sabe que el 60% de
los gastos de las personas están relacionadas con la primera distribución. En una muestra de diez
personas en ese distrito se obtuvieron los siguientes resultados (en miles de soles):
1.25 1.01 0.98 1.30 1.15 0.85 1.43 1.05 1.30 0.80
a. Hallar la distribución posterior para la media. Sugerencia: La función normal.normal.mix de
la librería LearnBayes considera el vector: data <-
c(𝑦̅,𝜎2
)
𝑛
b. Calcular la probabilidad posterior que el gasto promedio de las personas en este distrito sea
mayor de 1100 soles. Respuesta: 0.3975602
31. Sea el modelo de Bernoulli y la mixtura de distribuciones conjugadas a priori dada por:
𝑓(𝜃) = 𝑤 ℬℰ (𝛼 ,𝛽 )+𝑤 ℬℰ (𝛼 ,𝛽 )
1 1 1 1 2 2 2 2
Suponga que se elige una muestra aleatoria de 𝑛 ensayos, en los que se obtuvieron 𝑘 éxitos.
a. Demostrar que la distribución posterior para 𝜃 es:
𝑓(𝜃|𝐲) = 𝑤∗ℬℰ (𝛼 +𝑘,𝑛−𝑘+𝛽 )+𝑤∗ℬℰ (𝛼 +𝑘,𝑛−𝑘+𝛽 )
1 1 1 1 2 2 2 2
donde 𝑤∗ = 𝐿1 y 𝑤∗ = 𝐿2 , siendo:
1 2
𝐿1+𝐿2 𝐿1+𝐿2
Γ(𝛼 +𝛽 )Γ(𝛼 +𝑘)Γ(𝑛−𝑘+𝛽 ) Γ(𝛼 +𝛽 )Γ(𝛼 +𝑘)Γ(𝑛−𝑘+𝛽 )
1 1 1 1 2 2 2 2
𝐿 = 𝑤 𝐿 =𝑤
1 1Γ(𝛼 )Γ(𝛽 ) Γ(𝑛+𝛼 +𝛽 ) 2 2Γ(𝛼 )Γ(𝛽 ) Γ(𝑛+𝛼 +𝛽 )
1 1 1 1 2 2 2 2
b. Demostrar que la distribución predictiva posterior para 𝑦̃ = ∑𝑚 𝑦̃ , el número de éxitos en
𝑖=1 𝑖
una nueva muestra de tamaño 𝑚, es:
𝑓(𝑦̃|𝐲) = 𝑤∗ℬℬ (𝑚,𝛼 +𝑘,𝑛−𝑘+𝛽 )+𝑤∗ℬℬ (𝑚,𝛼 +𝑘,𝑛−𝑘+𝛽 )
1 1 1 1 2 2 2 2
32. Sea el modelo de Poisson con parámetro 𝜃 y la mixtura de distribuciones conjugadas a priori dada
por:
𝑓(𝜃) = 𝑤 𝒢 (𝛼 ,𝛽 )+𝑤 𝒢 (𝛼 ,𝛽 )
1 1 1 1 2 2 2 2
8

Suponga que se elige una muestra aleatoria de tamaño 𝑛, donde ∑𝑛 𝑦 = 𝑘.
|     |     |     |     |     |     |     |     |     | 𝑖=1 | 𝑖   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a.  Demostrar que la distribución posterior para 𝜃 es:

|     |     | 𝑓(𝜃|𝐲) | = 𝑤∗𝒢 | (𝛼  | +𝑘,𝑛+𝛽 |     | )+𝑤∗𝒢 | (𝛼  | +𝑘,𝑛+𝛽 |     | )   |     |
| --- | --- | ------ | ----- | --- | ------ | --- | ----- | --- | ------ | --- | --- | --- |
|     |     |        |       | 1 1 | 1      |     | 1     | 2 2 | 2      |     | 2   |     |

| donde 𝑤∗ |     | 𝐿1  y 𝑤∗ |         | 𝐿2         |     |     |     |     |     |     |     |     |
| -------- | --- | -------- | ------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
|          | =   |          | =       | , siendo:  |     |     |     |     |     |     |     |     |
|          | 1   | 𝐿1+𝐿2    | 2 𝐿1+𝐿2 |            |     |     |     |     |     |     |     |     |

|     |     |     |       | 𝛼1    |       |     |     |        | 𝛼2    |     |       |     |
| --- | --- | --- | ----- | ----- | ----- | --- | --- | ------ | ----- | --- | ----- | --- |
|     |     |     | 𝛽     | Γ(𝛼   | +𝑘)   |     |     |        | 𝛽     | Γ(𝛼 | +𝑘)   |     |
|     |     | 𝐿   | = 𝑤 1 |       | 1     |     | 𝐿   | =𝑤     | 2     | 2   |       |     |
|     |     | 1   | 1Γ(𝛼  |       |       |     |     | 2 2Γ(𝛼 |       |     |       |     |
|     |     |     |       | )(𝑛+𝛽 | )𝛼1+𝑘 |     |     |        | )(𝑛+𝛽 |     | )𝛼2+𝑘 |     |
|     |     |     |       | 1     | 1     |     |     |        | 2     |     | 2     |     |

b.  Demostrar que la distribución predictiva posterior para 𝑦̃ = 𝑦̃  es:
𝑖

|     |     |         | 𝑤∗ℬ𝒩(𝛼 |     |        |     | )+𝑤∗ℬ𝒩(𝛼 |     |        |     |     |     |
| --- | --- | ------- | ------ | --- | ------ | --- | -------- | --- | ------ | --- | --- | --- |
|     |     | 𝑓(𝑦̃|𝐲) | =      |     | +𝑘,𝑛+𝛽 |     |          |     | +𝑘,𝑛+𝛽 |     | )   |     |
|     |     |         | 1      | 1   | 1      |     | 1        | 2   | 2 2    |     | 2   |     |

c.  Demostrar que la distribución predictiva posterior para 𝑦̃ = ∑𝑚 𝑦̃ , el número de eventos en
𝑖
𝑖=1
una nueva muestra de tamaño 𝑚, es:
|     |     |         |      |     |     | 𝑛+𝛽 |          |     |        | 𝑛+𝛽 |     |     |
| --- | --- | ------- | ---- | --- | --- | --- | -------- | --- | ------ | --- | --- | --- |
|     |     |         | 𝑤∗ℬ𝒩 |     |     |     | 1 )+𝑤∗ℬ𝒩 |     |        |     | 2   |     |
|     |     | 𝑓(𝑦̃|𝐲) | =    | (𝛼  | +𝑘, |     |          |     | (𝛼 +𝑘, |     | )   |     |
|     |     |         | 1    | 1   | 1   | 𝑚   |          | 2   | 2 2    |     | 𝑚   |     |

33. Sea el modelo exponencial con parámetro 𝜃 y la mixtura de distribuciones conjugadas a priori
dada por:

|     |     |     | 𝑓(𝜃) | =   | 𝑤 𝒢 | (𝛼 ,𝛽 | )+𝑤 | 𝒢 (𝛼 | ,𝛽 )  |     |     |     |
| --- | --- | --- | ---- | --- | --- | ----- | --- | ---- | ----- | --- | --- | --- |
|     |     |     |      |     | 1 1 | 1     | 1   | 2 2  | 2 2   |     |     |     |

Suponga que se elige una muestra aleatoria de tamaño 𝑛, donde ∑𝑛 𝑦 = 𝑘.
|     |     |     |     |     |     |     |     |     | 𝑖=1 | 𝑖   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a.  Demostrar que la distribución posterior para 𝜃 es:

|     |     |        | 𝑤∗𝒢 |     |        |     | )+𝑤∗𝒢 |     |        |     |     |     |
| --- | --- | ------ | --- | --- | ------ | --- | ----- | --- | ------ | --- | --- | --- |
|     |     | 𝑓(𝜃|𝐲) | =   | (𝛼  | +𝑛,𝑘+𝛽 |     |       | (𝛼  | +𝑛,𝑘+𝛽 |     | )   |     |
|     |     |        |     | 1 1 | 1      |     | 1     | 2 2 | 2      |     | 2   |     |

| donde 𝑤∗ | =   | 𝐿1  y 𝑤∗ | =     | 𝐿2 , siendo:  |     |     |     |     |     |     |     |     |
| -------- | --- | -------- | ----- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
|          | 1   |          | 2     |               |     |     |     |     |     |     |     |     |
|          |     | 𝐿1+𝐿2    | 𝐿1+𝐿2 |               |     |     |     |     |     |     |     |     |

|     |     |     |      | 𝛼1    |       |     |     |        | 𝛼2    |       |       |     |
| --- | --- | --- | ---- | ----- | ----- | --- | --- | ------ | ----- | ----- | ----- | --- |
|     |     |     | 𝛽 1  | Γ(𝛼   | 1 +𝑛) |     |     |        | 𝛽 2   | Γ(𝛼 2 | +𝑛)   |     |
|     |     | 𝐿   | =𝑤   |       |       |     | 𝐿   | =𝑤     |       |       |       |     |
|     |     | 1   | 1Γ(𝛼 |       |       |     |     | 2 2Γ(𝛼 |       |       |       |     |
|     |     |     |      | )(𝑘+𝛽 | )𝛼1+𝑛 |     |     |        | )(𝑘+𝛽 |       | )𝛼2+𝑛 |     |
|     |     |     |      | 1     | 1     |     |     |        | 2     |       | 2     |     |

b.  Demostrar que la distribución predictiva posterior para 𝑦̃ = ∑𝑚 𝑦̃  es:
|     |     |     |     |     |     |     |     |     | 𝑖=1 | 𝑖   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

|         |     |         |           |      | )𝛼1+𝑛 𝑦̃𝑚−1 |         |     |         |           |         |      | )𝛼2+𝑛 𝑦̃𝑚−1 |
| ------- | --- | ------- | --------- | ---- | ----------- | ------- | --- | ------- | --------- | ------- | ---- | ----------- |
|         |     | Γ(𝛼     | +𝑛+𝑚)(𝑘+𝛽 |      |             |         |     | Γ(𝛼     | +𝑛+𝑚)(𝑘+𝛽 |         |      |             |
|         | 𝑤∗  | 1       |           |      | 1           |         | +𝑤∗ |         | 2         |         | 2    |             |
| 𝑓(𝑦̃|𝐲) | =   |         |           |      |             |         |     |         |           |         |      |             |
|         |     | 1       | +𝑛)( 𝑦̃   |      |             | )𝑚+𝛼1+𝑛 |     | 2       |           | +𝑛)( 𝑦̃ |      | )𝑚+𝛼2+𝑛     |
|         |     | Γ(𝑚)Γ(𝛼 | 1         | +𝑘+𝛽 |             |         |     | Γ(𝑚)Γ(𝛼 | 2         |         | +𝑘+𝛽 |             |
|         |     |         |           |      |             | 1       |     |         |           |         |      | 2           |

La Molina, 19 de setiembre del 2026
9
