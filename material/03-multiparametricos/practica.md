Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026 – 2
Grupo I
Dr. Carlos López de Castilla Vásquez: clopez@lamolina.edu.pe
Tercera Práctica Dirigida de Estadística Bayesiana
1. Se define la función gamma por:
∞
Γ(𝛼) = ∫ 𝑡𝛼−1exp{−𝑡}𝑑𝑡
0
para 𝛼 > 0. Las funciones digamma y trigamma se definen como la primera y segunda derivada,
respectivamente, del logaritmo de la función gamma:
𝑑logΓ(𝛼) Γ′(𝛼)
digamma(𝛼) = =
𝑑𝛼 Γ(𝛼)
𝑑2logΓ(𝛼) Γ′′(𝛼)Γ(𝛼)−(Γ′(𝛼))2
trigamma(𝛼) = =
𝑑𝛼2 Γ2(𝛼)
Usar las funciones gamma, digamma y trigamma en R para calcular:
a. Γ(3.2). Respuesta: 2.423965
b. Γ′(3.2). Respuesta: 2.42115
c. Γ′′(3.2). Respuesta: 3.30629
2. Determine la distribución a priori no informativa de Jeffreys para el vector de parámetros de las
siguientes distribuciones, considerando independencia.
a. Normal(𝜇,𝜎2). Respuesta: 𝑓(𝜇,𝜎2) ∝ 𝜎−2
1
b. Gamma(𝛼,𝛽). Respuesta: 𝑓(𝛼,𝛽) ∝ (trigamma(𝛼))2𝛽−1
c. Gamma inversa(𝛼,𝛽).
3. Determine la distribución a priori no informativa de Jeffreys para el vector de parámetros de las
siguientes distribuciones:
a. Normal(𝜇,𝜎2). Respuesta: 𝑓(𝜇,𝜎2) ∝ 𝜎−3
1
b. Gamma(𝛼,𝛽). Respuesta: 𝑓(𝛼,𝛽) ∝ (𝛼 trigamma(𝛼)−1) 2 𝛽−1
c. Gamma inversa(𝛼,𝛽).
d. Lognormal(𝜇,𝜎2). Sugerencia: Si 𝑤 = log𝑦−𝜇, siendo 𝑦|𝜇,𝜎2~lognormal(𝜇,𝜎2),
entonces 𝑤|𝜎2~Normal(0,𝜎2). Respuesta: 𝑓(𝜇,𝜎2) ∝ 𝜎−3
4. Algunos geólogos y meteorólogos estudian la edad de los sedimentos glaciales. Uno de los
métodos usados para encontrar la edad de estos sedimentos involucra la medición del cloro
acumulado en ellos. En un estudio, los investigadores reportaron la cantidad de cloro en varios
sedimentos en el Bloody Canyon en California. En una muestra de tamaño nueve, tomada de un
sedimento llamado Older Tahoe, se obtuvieron los siguientes resultados: 𝑦̅ = 77.6 𝑠 = 13.7.
Suponga que la cantidad de cloro en estos sedimentos tiene distribución normal.
a. Obtener un intervalo de credibilidad posterior del 98% para 𝜇 y 𝜎2considerando una
distribución a priori no informativa. Respuesta: media: 64.37284; 90.82716 y varianza:
74.7388; 911.948.
1

b. Obtener un intervalo de credibilidad posterior del 94% para 𝜇 y 𝜎2 considerando una
distribución a priori normal chicuadrado inversa escalada (𝜇 = 75,𝜎2 = 𝜎2 ,𝜐 = 2,𝜎2 = 8).
0 0 0
𝑘0 4
Respuesta: media: 69.92961; 83.67039 y varianza: 71.98341; 384.3328.
5. Nueve distribuidores de equipos de cómputo e impresoras fueron elegidos al azar y se les preguntó
por el monto semanal de las ventas (en soles) en recarga de tintas para dos marcas de impresora.
Los resultados obtenidos se presentan a continuación:
Distribuidor 1 2 3 4 5 6 7 8 9
Impresora A 550 599 385 396 475 395 389 419 605
Impresora B 370 425 369 375 389 385 395 425 400
Suponga que el monto semanal de las ventas en recarga de tintas en ambas marcas tiene
distribución normal, la distribucion a priori para 𝜇,𝜎2 es no informativa para la impresora A y
normal chicuadrado inversa escalada con parámetros (𝜇 = 390,𝜎2 = 𝜎2 ,𝜐 = 3,𝜎2 = 7) para la
0 0 0
𝑘0 6
impresora B.
a. Obtener un intervalo de credibilidad posterior del 92% para el monto semanal promedio de
las ventas en recarga de tintas de las impresoras A y B. Respuesta: media A: 406.1826;
530.0396 y media B: 382.9188; 400.1479.
b. Obtener un intervalo de credibilidad posterior del 96% para la varianza del monto semanal de
las ventas en recarga de tintas de las impresoras A y B. Respuesta: varianza A: 3783.907;
33824.19 y varianza B: 151.8558; 874.2179.
c. ¿Cuál de las impresoras tiene el monto semanal promedio de las ventas en recarga de tinta
más homogéneo? Respuesta: coeficiente de variación A: 7.622206%, coeficiente de variación
B: 1.26036%.
6. El resultado para una persona con poco conocimiento sobre hongos venenosos es la intoxicación
debida posiblemente a un acercamiento superficial. Los hongos más peligrosos son: Amanita
Phaloides, Amanita Verna y Amanita Virosa y son los causantes de la mayor parte de los
envenenamientos fatales. Una de las claves para la identificación de hongos es el depósito de
esporas que en el caso de Amanita Phaloides es incoloro, casi esférico y suave. Las mediciones
realizadas sobre 14 esporas (en micras) se muestran a continuación:
7.96 6.73 8.52 8.68 7.25 9.59 9.58
8.36 8.72 8.57 8.21 9.12 7.81 10.58
Asumir que las mediciones tienen una distribución aproximadamente normal, con media y
varianza desconocidas, y que la distribución a priori conjunta es normal chi-cuadrado inversa de
escala con parámetros: 𝜇 = 8.2, 𝑘 = 10, 𝜐 = 5 y 𝜎2 = 1.6.
0 0 0 0
a. Presentar el intervalo de credibilidad posterior del 96% para la media. Respuesta: media:
7.92579; 8.880877.
b. Presentar el intervalo de credibilidad posterior del 94% para la varianza. Respuesta: varianza:
0.6652814; 2.325316.
7. En un estudio sobre la calidad del agua en un río, se ha establecido que el nivel medio de
contaminación por un cierto químico es de 8 partes por millón (ppm). Sin embargo, se han
registrado niveles por encima de este valor. Para determinar si ha habido un aumento significativo
en la concentración de este químico, se recolecta una muestra aleatoria de 30 mediciones de
concentración, obteniéndose una media de 8.5 ppm y una desviación estándar de 0.75 ppm. Se
2

asume que la concentración de este químico sigue una distribución normal y se utiliza una
|     |     |     |     |     |     |     | 8,𝜎2 | 𝜎2  |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
distribución a priori normal chicuadrado inversa escalada (𝜇 = = ,𝜐 = 2,𝜎2 = 5).
|     |     |     |     |     |     |     | 0   | 0    | 0   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
|     |     |     |     |     |     |     |     | 𝑘0 2 |     |     |
a.  Obtener un intervalo de credibilidad posterior del 90% para el nivel medio de contaminación.
Respuesta: 8.194813; 8.742687.
b.  Obtener  un  intervalo  de  credibilidad  posterior  del  97%  para  la  varianza  del  nivel  de
contaminación. Respuesta: 0.5174809; 1.560106.

8.  Según una teoría genética, un cruce de una especie de conejos resultará en una descendencia
blanca (1), negra (2) y gris (3). En una muestra de 8 conejos descendientes se obtuvieron 5
blancos, 2 negros y uno gris. Se desea calcular Pr(𝜃 > 𝜃 +𝜃 |𝐲) usando un proceso de
|     |     |     |     |     |     | 1   | 2   | 3   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
simulación con 5000 números pseudoaleatorios.
a.  Calcular aproximadamente la probabilidad mencionada considerando una distribución a priori
no  informativa  Dirichlet  con  parámetros  (𝛼 = 1,𝛼 = 1,𝛼 = 1)  y  set.seed(4813).
|     |     |     |     |     |     | 1   | 2   | 3   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Respuesta: 0.6326
b.  Calcular aproximadamente la probabilidad mencionada considerando una distribución a priori
Dirichlet con parámetros (𝛼 = 8,𝛼 = 4,𝛼 = 4) y set.seed(7902). Respuesta: 0.6464
|     |     |     | 1   | 2   | 3   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

9.  Distribución beta: Se tiene el siguiente resultado proveniente del cálculo:

|     |     |     | 1              |     |     | Γ(𝛼)Γ(𝛽) |     |     |     |     |
| --- | --- | --- | -------------- | --- | --- | -------- | --- | --- | --- | --- |
|     |     | ∫   | 𝑢𝛼−1(1−𝑢)𝛽−1𝑑𝑢 |     |     | =        |     |     |     |     |
|     |     |     |                |     |     | Γ(𝛼      | +𝛽) |     |     |     |
0

| para 𝛼,𝛽 > 0. Si 𝑍 tiene distribución beta(𝛼,𝛽):  |     |     |     |     |     |     |     |     |     |     |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a.  Hallar E[𝑍𝑚(1−𝑍)𝑛] para 𝑚 y 𝑛 enteros no negativos.
b.  A partir del resultado anterior, obtener la media y varianza de 𝑍.

10. Suponga que 𝜽 = (𝜃 ,𝜃 ,⋯,𝜃 ) tiene distribución 𝒟(𝛼 ,𝛼 ,⋯,𝛼 ).
|     | 1   | 2 𝑘 |     |     |     | 1   | 2   | 𝑘   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
∑𝑘
a.  Demostrar que la distribución marginal de 𝜃  es ℬℰ(𝛼 ,𝛼 −𝛼 ), siendo 𝛼 = 𝛼 .
|     |     |     |     |     | 𝑗   |     | 𝑗 0 | 𝑗   | 0 𝑖=1 | 𝑖   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
Sugerencia: Usar

𝑏
Γ(𝑝)Γ(𝑞)
|     |     | ∫ 𝜃𝑝−1(𝑏−𝜃)𝑞−1𝑑𝜃 |     |     | =   | 𝑏𝑝+𝑞−1 |     |     |     |     |
| --- | --- | ---------------- | --- | --- | --- | ------ | --- | --- | --- | --- |
Γ(𝑝+𝑞)
0

b.  Demostrar que la distribución marginal de un subvector de 𝜽 es Dirichlet, por ejemplo
| (𝜃 ,𝜃 ,1−𝜃 | −𝜃 )~𝒟(𝛼 | ,𝛼  | ,𝛼  | −𝛼 −𝛼 | ).  |     |     |     |     |     |
| ---------- | -------- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
| 𝑖 𝑗        | 𝑖 𝑗      | 𝑖   | 𝑗 0 | 𝑖     | 𝑗   |     |     |     |     |     |

11. Un haplotipo es una combinación de alelos (variantes de un gen) en diferentes loci (ubicaciones
en el ADN) que son heredados juntos. En estudios genéticos, es importante conocer la frecuencia
de distintos haplotipos para entender patrones de herencia, estudiar enfermedades genéticas y
planificar estrategias de conservación. Suponga que se han descrito 5 haplotipos con efecto sobre
la fertilidad en la población de vacas Holstein. En la Tabla 1 se muestra el número de vacas
Holstein que se han encontrado con cada uno de los haplotipos sobre el total de 29474 animales
genotipados.

Tabla 1: Número de animales portadores de cada haplotipo
| Haplotipo   | HH1   |     | HH2  |     | HH3  |     | HH4  |      | HH5  |     |
| ----------- | ----- | --- | ---- | --- | ---- | --- | ---- | ---- | ---- | --- |
| Portadores  | 1135  |     | 255  |     | 841  |     |      | 827  | 533  |     |

a.  Hallar  la  distribución  posterior  considerando  una  distribución  priori  conjugada  cuyos
parámetros son todos iguales a 4.
3

b.  Calcular la probabilidad posterior de que la proporción de haplotipo HH3 supere el 23%.
Respuesta: 0.7136314
|     |     |     |     |     |     | 𝜃   | 𝜃   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
c.  Calcular aproximadamente Pr( 1 − 3 ≤ 3.5|𝐲) usando un proceso de simulación con 3000
|     |     |     |     |     |     | 𝜃 2 | 𝜃 4 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
números pseudoaleatorios y set.seed(5834). Respuesta: 0.6446667

12. Suponga que 𝐲 = (𝑦 ,𝑦 ,⋯,𝑦 ) tiene distribución multinomial con parámetros (𝜃 ,𝜃 ,⋯,𝜃 ) y
|     |     |     |     | 1 2 | 𝑘   |     |     |     |     | 1   | 2 𝑘 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
que la distribución a priori para 𝜽 = (𝜃 ,𝜃 ,⋯,𝜃 ) es 𝒟(𝛼 ,𝛼 ,⋯,𝛼 ). Sobre la distribución
|     |     |     |     |     |     |     | 1 2 | 𝑘   | 1 2 | 𝑘   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
marginal posterior de (𝜃 ,𝜃 ,1−𝜃 −𝜃 ) se definen las transformaciones (𝛼,𝛽)=( 𝜃1 )
|     |     |     |     | 1   | 2   | 1   | 2   |     |     |     | ,𝜃 1 +𝜃 2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- |
𝜃1+𝜃2
a.  Demostrar que 𝛼 y 𝛽 son variables aleatorias independientes.
b.  Demostrar que: 𝛼|𝐲~ℬℰ(𝑦 +𝛼 ,𝑦 +𝛼 ) y 𝛽|𝐲~ℬℰ(𝑦 +𝑦 +𝛼 +𝛼 ,𝑦∗ +𝛼∗), donde
|     |     |        |      |     | 1     | 1 2    | 2    |     | 1 2 | 1 2 |     |
| --- | --- | ------ | ---- | --- | ----- | ------ | ---- | --- | --- | --- | --- |
|     | 𝑦∗  | = 𝑦 +𝑦 | +⋯+𝑦 |     |  y 𝛼∗ | = 𝛼 +𝛼 | +⋯+𝛼 | .   |     |     |     |
|     |     | 3      | 4    | 𝑘   |       | 3      | 4    | 𝑘   |     |     |     |

) es una muestra aleatoria de la distribución normal(𝜃,𝜎2), donde
| 13. Suponga que y |     |     | = (𝑦 | ,⋯,𝑦 |     |     |     |     |     |     |     |
| ----------------- | --- | --- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- |
|                   |     |     |      | 1    | 𝑛   |     |     |     |     |     |     |
ambos parámetros son desconocidos. La densidad a priori es 𝑓(𝜃,𝜎2) (𝜃|𝜎2)𝑓 (𝜎2) donde
= 𝑓
|     |                             |     |     |     |                              |     |     |     |     | 1   | 2   |
| --- | --------------------------- | --- | --- | --- | ---------------------------- | --- | --- | --- | --- | --- | --- |
|     | (𝜃|𝜎2) es normal(𝜇,𝜏𝜎2) y 𝑓 |     |     |     | (𝜎2) es gamma inversa(𝛼,𝛽).  |     |     |     |     |     |     |
𝑓
|     | 1   |     |     |     | 2   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a.  Demostrar que 𝑓(𝜃,𝜎2|𝐲) = 𝑓 (𝜃|𝜎2,𝐲)𝑓 (𝜎2|𝐲) donde 𝑓 (𝜃|𝜎2,𝐲) es una densidad normal
|     |     |     |     |     |     | 1   | 2   |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
y 𝑓 (𝜎2|𝐲) es una densidad gamma inversa. ¿Cuáles son los parámetros de las distribuciones
2
anteriores?
b.  Demostrar que 𝑓(𝜃|𝐲) tiene distribución 𝑡-student. ¿Cuáles son sus parámetros?

14. Suponga que y = (𝑦 ,⋯,𝑦 ) es una muestra aleatoria de la distribución normal(𝜃,𝜙−1), donde
|     |     |     |     | 1   | 𝑛   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ambos parámetros son desconocidos. La densidad a priori es 𝑓(𝜃,𝜙) = 𝑓 (𝜃|𝜙)𝑓 (𝜙) donde
|     |                                 |     |     |     |     |                     |     |     |     | 1   | 2   |
| --- | ------------------------------- | --- | --- | --- | --- | ------------------- | --- | --- | --- | --- | --- |
|     | 𝑓 (𝜃|𝜙) es normal(𝜇,(𝜏𝜙)−1) y 𝑓 |     |     |     |     | (𝜙) es gamma(𝛼,𝛽).  |     |     |     |     |     |
|     | 1                               |     |     |     |     | 2                   |     |     |     |     |     |
|     |                                 |     |     |     |     |                     |     | 2 2 |     |     |     |
a.  Demostrar que 𝑓(𝜃,𝜙|𝐲) = 𝑓 (𝜃|𝜙,𝐲)𝑓 (𝜙|𝐲) donde 𝑓 (𝜃|𝜙,𝐲) es una densidad normal y
|     |     |     |     |     |     | 1   | 2   |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
𝑓 (𝜙|𝐲) es una densidad gamma. ¿Cuáles son los parámetros de las distribuciones anteriores?
2
|     |              |     |                           |     |     |     |     | (𝜙|𝐲)~𝒢ℐ(𝛼∗ | ,𝛽∗       |     |     |
| --- | ------------ | --- | ------------------------- | --- | --- | --- | --- | ----------- | --------- | --- | --- |
|     | Respuesta: 𝑓 |     | (𝜃|𝜙,𝐲)~𝒩(𝜇∗,(𝜏∗𝜙)−1) y 𝑓 |     |     |     |     |             | ) donde:  |     |     |
|     |              |     | 1                         |     |     |     |     | 2           |           |     |     |
2 2
𝜏𝜇+𝑛𝑦̅
|     |     |     |     |     |     | 𝜇∗  | =   | , 𝜏∗ = | 𝜏+𝑛  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ---- | --- | --- |
𝜏+𝑛
|     |     |     |     | 𝛼∗  | +𝑛 y 𝛽∗ |     |     | +(𝑛−1)𝑠2 | 𝜏𝑛 (𝜇−𝑦̅)2.  |     |     |
| --- | --- | --- | --- | --- | ------- | --- | --- | -------- | ------------ | --- | --- |
|     |     |     |     |     | = 𝛼     |     | = 𝛽 |          | +            |     |     |
𝜏+𝑛
b.  Demostrar que 𝑓(𝜃|𝐲) tiene distribución 𝑡-student. ¿Cuáles son sus parámetros? Respuesta:
|     | 𝑓(𝜃|𝐲)~𝒯 |     | (𝜇∗, | 𝛽∗ )  |     |     |     |     |     |     |     |
| --- | -------- | --- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- |
|     |          |     | 𝛼∗   | 𝛼∗𝜏∗  |     |     |     |     |     |     |     |

15. Suponga que 𝑦 |𝜃 ~𝒫(𝜃 ) son variables aleatorias independientes para 𝑖 = 1,2,⋯,𝑝. Hallar la
|     |     |     | 𝑖 𝑖 | 𝑖   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
distribución  marginal  para  𝐲 = (𝑦 ,𝑦 ,⋯,𝑦 )  considerando  que  𝜃 ~𝒢(𝛼,𝛽)  son  variables
|     |     |     |     |     |     | 1 2 | 𝑝   |     |     | 𝑖   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
aleatorias independientes.

|                   |     |     |         |     |          | 1,2,⋯,𝑝 y 𝑓(𝜃 |     | ) es la distribución a priori no informativa  |     |     |     |
| ----------------- | --- | --- | ------- | --- | -------- | ------------- | --- | --------------------------------------------- | --- | --- | --- |
| 16. Suponer que 𝑦 |     |     | |𝜃 ~𝑓(𝑦 | |𝜃  | ) para 𝑖 | =             |     |                                               |     |     |     |
|                   |     |     | 𝑖 𝑖     | 𝑖 𝑖 | 𝑖        |               |     | 𝑖 𝑖                                           |     |     |     |
de Jeffreys. Si los 𝑦 |𝜃  son independientes, demostrar que la distribución a priori no informativa
𝑖 𝑖
|     | de Jeffreys para 𝜽 |     | =   | (𝜃 ,⋯,𝜃 | ) es ∏𝑛 |     | 𝑓(𝜃 ).  |     |     |     |     |
| --- | ------------------ | --- | --- | ------- | ------- | --- | ------- | --- | --- | --- | --- |
|     |                    |     |     | 1       | 𝑝       | 𝑖=1 | 𝑖 𝑖     |     |     |     |     |

La Molina, 24 de octubre del 2026

4
