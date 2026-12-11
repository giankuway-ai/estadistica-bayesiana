Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026 – 2
Grupo I
Dr. Carlos López de Castilla Vásquez: clopez@lamolina.edu.pe
Primera Práctica Dirigida de Estadística Bayesiana
1. La hemofilia es heredada mediante un gen recesivo ligado al cromosoma X, lo cual significa que
un hombre que hereda el gen en su cromosoma X es afectado por la enfermedad, mientras que
una mujer que hereda este gen en solo uno de sus cromosomas X no es afectada. La enfermedad
es generalmente fatal para las mujeres que heredan dos de tales genes, aunque esto es muy raro,
ya que la ocurrencia de este gen es baja en poblaciones humanas. Suponga que Dolores tiene un
hermano enfermo cuyos padres no tienen la enfermedad.
a. Se sabe que el primer hijo de Dolores no se encuentra afectado por la enfermedad. ¿Cuál es
la probabilidad que Dolores sea portadora de la enfermedad? Respuesta: 0.3333
b. ¿Cuál es la probabilidad que Dolores sea portadora si se sabe que su segundo hijo tampoco se
encuentra afectado por la enfermedad? Respuesta: 0.20
2. Hallar la función de verosimilitud, considerando una muestra aleatoria de tamaño 𝑛, obtenida de
las siguientes distribuciones:
a. Bernoulli(𝜃).
b. Poisson(𝜆).
c. Exponencial(𝜆).
d. Normal(𝜇,𝜎2). Expresar la función de verosimilitud en términos de la media y la varianza
muestral.
3. Suponga que si 𝜃 = 1, entonces 𝑦 tiene distribución normal con media uno y desviación estándar
𝜎, y si 𝜃 = 2 entonces 𝑦 tiene distribución normal con media 2 y desviación estándar 𝜎. Además,
se sabe que Pr(𝜃 = 1) = Pr(𝜃 = 2) = 0.5.
a. Hallar la distribución marginal para 𝑦 cuando 𝜎 = 2.
b. Calcular Pr(𝜃 = 1|𝑦 = 1) considerando nuevamente que 𝜎 = 2. Respuesta: 0.531
c. Describir como la distribución posterior de 𝜃|𝑦 = 1 cambia de forma cuando 𝜎 aumenta o
disminuye. Usar R o Python para el cálculo de las probabilidades.
4. Suponga que 𝑦 tiene distribución exponencial con parámetro 𝜃. Además, se sabe que 𝜃 solo puede
tomar los valores 1, 2 y 3 con probabilidades iguales a 0.2, 0.3 y 0.5 respectivamente.
a. Hallar la distribución marginal de 𝑦.
b. Obtener la distribución posterior para 𝜃.
c. Calcular Pr(𝜃 > 1|𝑦 = 2). Respuesta: 0.3521
d. Hallar la distribución predictiva posterior para 𝑦̃ = 𝑦̃ y luego calcular Pr(𝑦̃ ≤ 3|𝑦 = 2).
𝑖
Respuesta: 0.9670783
e. Hallar la distribución predictiva posterior para 𝑦̃ = ∑𝑚 𝑦̃ .
𝑖=1 𝑖
5. Suponga que 𝑦 tiene distribución logística con parámetro de locación 𝜃 y parámetro de escala
𝜎 = 2. Además, se sabe que 𝜃 solo puede tomar los valores 2, 3 y 4 con probabilidades iguales a
0.4, 0.5 y 0.1 respectivamente.
a. Hallar la distribución marginal de 𝑦.
b. Calcular Pr(𝜃 ≥ 3|𝑦 = 1). Respuesta: 0.6424
c. Hallar la distribución predictiva posterior para 𝑦̃ = 𝑦̃ .
𝑖
1

6.  Suponga que 𝑦 tiene distribución de Laplace con parámetro de locación 𝜇 y parámetro de escala
𝜎 = 2. Además, se sabe que 𝜇 solo puede tomar los valores 1, 2 y 3 con probabilidades iguales a
0.5, 0.2 y 0.3 respectivamente.
a.  Hallar la distribución marginal de 𝑦.
b.  Hallar la distribución posterior para 𝜇.
| c.  Calcular Pr(𝜇                                       | ≥ 2|𝑦 = | 3). Respuesta: 0.69609  |      |     |
| ------------------------------------------------------- | ------- | ----------------------- | ---- | --- |
| d.  Hallar la distribución predictiva posterior para 𝑦̃ |         |                         | = 𝑦̃ | .   |
𝑖

7.  Suponga que 𝑦 tiene distribución de Weibull con parámetro de locación 𝛼 y parámetro de escala
𝛽 = 2. Además, se sabe que 𝛼 solo puede tomar los valores 3, 5 y 7 con probabilidades iguales a
0.1, 0.4 y 0.5 respectivamente.
a.  Hallar la distribución marginal de 𝑦.
b.  Hallar la distribución posterior para 𝛼.
| c.  Calcular Pr(3                                       | ≤ 𝛼 ≤ 6|𝑦 | = 1).  |      |     |
| ------------------------------------------------------- | --------- | ------ | ---- | --- |
| d.  Hallar la distribución predictiva posterior para 𝑦̃ |           |        | = 𝑦̃ | .   |
𝑖

|     | 1   | 𝑦   |     |     |
| --- | --- | --- | --- | --- |
8.  Suponga que 𝑓(𝑦|𝜃) = exp{− }, para 𝑦 > 0, y que la distribución a priori de 𝜃 es gamma
|     | 𝜃   | 𝜃   |     |     |
| --- | --- | --- | --- | --- |
inversa (𝛼,𝛽).
a.  Hallar la función de verosimilitud considerando 𝑛 observaciones obtenidas al azar desde la
distribución fundamental.
b.  Obtener la distribución posterior.
| c.  Hallar la distribución predictiva posterior para 𝑦̃ |     |     | = 𝑦̃ | .   |
| ------------------------------------------------------- | --- | --- | ---- | --- |
𝑖
d.  Sea 𝑤̃ = 𝑦̃ +𝛽 . Probar que 𝑤̃|𝐲 tiene distribución de Pareto(𝛼 ,𝛽 ).
|     | 𝑛   |     |     | 𝑛 𝑛 |
| --- | --- | --- | --- | --- |

9.  Sea la distribución de Erlang definida por:

(𝜃𝑦)𝑘−1
|     |     | 𝑓(𝑦|𝜃) | = 𝜃exp{−𝜃𝑦} |     |
| --- | --- | ------ | ----------- | --- |
(𝑘−1)!

para 𝑦 > 0 y 𝑘 conocido. Suponga que la distribución a priori de 𝜃 es gamma(𝛼,𝛽).
a.  Hallar la función de verosimilitud considerando 𝑛 observaciones obtenidas al azar desde la
distribución fundamental.
b.  Obtener la distribución posterior.
| c.  Hallar la distribución predictiva posterior para 𝑦̃ |     |     | = 𝑦̃ | .   |
| ------------------------------------------------------- | --- | --- | ---- | --- |
𝑖
𝛼
d.  Sea 𝑤̃ = 𝑛 𝑦̃. Probar que 𝑤̃|𝐲 tiene distribución de Fisher(2𝑘,2𝛼 ).
𝑛
𝑘𝛽 𝑛

10. Suponga que se toma una muestra aleatoria de tamaño 𝑛 desde la distribución de Maxwell:

|     |     |        | 2                | 𝜃    |
| --- | --- | ------ | ---------------- | ---- |
|     |     | 𝑓(𝑦|𝜃) | = √  𝜃3⁄2𝑦2exp{− | 𝑦2}  |
|     |     |        | 𝜋                | 2    |

para 𝑦 > 0 y que la distribución a priori de 𝜃 es gamma(𝛼,𝛽).
a.  Hallar la función de verosimilitud.
b.
Obtener la distribución posterior.
| c.  Hallar la distribución predictiva posterior para 𝑦̃ |     |     | = 𝑦̃ | .   |
| ------------------------------------------------------- | --- | --- | ---- | --- |
𝑖
d.  Sea 𝑤̃ = 𝛼 𝑛 𝑦̃2. Probar que 𝑤̃|𝐲 tiene distribución de Fisher(3,2𝛼 ). Ayuda: Considerar que
𝑛
3𝛽
𝑛
| 3 √𝜋   |     |     |     |     |
| ------ | --- | --- | --- | --- |
| Γ( ) = |     |     |     |     |
| 2 2    |     |     |     |     |

2

11. Suponga que se toma una muestra aleatoria de tamaño 𝑛 desde la distribución:
1 |𝑦|
𝑓(𝑦|𝜃) = exp{− }, 𝑦 ∈ ℜ
2𝜃 𝜃
y que la distribución a priori de 𝜃 es gamma inversa(𝛼,𝛽).
a. Hallar la función de verosimilitud.
b. Obtener la distribución posterior.
c. Hallar la distribución predictiva posterior para 𝑦̃ = 𝑦̃ .
𝑖
d. Sea 𝑤̃ = |𝑦̃|+𝛽 . Probar que 𝑤̃|𝐲 tiene distribución de Pareto(𝛼 ,𝛽 ).
𝑛 𝑛 𝑛
12. Suponga que se toma una muestra aleatoria de tamaño 𝑛 desde la distribución:
𝑦 𝑦2
𝑓(𝑦|𝜎) = exp{− }, 𝑦 > 0
𝜎 2𝜎
y que la distribución a priori de 𝜎 es gamma inversa(𝛼,𝛽).
a. Hallar la función de verosimilitud.
b. Obtener la distribución posterior.
c. Hallar la distribución predictiva posterior para 𝑦̃ = 𝑦̃ .
𝑖
𝑦̃2
d. Sea 𝑤̃ = +𝛽 . Probar que 𝑤̃|𝐲 tiene distribución de Pareto(𝛼 ,𝛽 ).
𝑛 𝑛 𝑛
2
e. Sea 𝑧̃ = 𝛼 𝑛 𝑦̃2. Probar que 𝑧̃|𝐲 tiene distribución de Fisher(2,2𝛼 ).
𝑛
2𝛽
𝑛
13. Sea la distribución de Nakagami definida por:
2𝑚𝑚 𝑚𝑦2
𝑓(𝑦|𝜃) = 𝑦2𝑚−1exp{− }
Γ(𝑚)𝜃𝑚 𝜃
para 𝑦 > 0, 𝜃 > 0 y 𝑚 > 1/2 es conocido. Suponga que la distribución a priori de 𝜃 es gamma
inversa(𝛼,𝛽).
a. Hallar la función de verosimilitud considerando 𝑛 observaciones obtenidas al azar desde la
distribución fundamental.
b. Obtener la distribución posterior.
c. Hallar la distribución predictiva posterior para 𝑦̃ = 𝑦̃ .
𝑖
d. Sea 𝑤̃ = 𝛼 𝑛𝑦̃2. Probar que 𝑤̃|𝐲 tiene distribución de Fisher(2𝑚,2𝛼 ).
𝑛
𝛽
𝑛
14. Sean 𝑦 ,𝑦 ,⋯,𝑦 observaciones independientes tales que 𝑦 |𝜃~𝒫(𝑡 𝜃), donde los 𝑡 son valores
1 2 𝑛 𝑖 𝑖 𝑖
positivos y conocidos de una variable explicativa 𝑡 y 𝜃 es el parámetro desconocido de interés.
En epidemiología, el parámetro 𝜃 es llamado tasa y 𝑡 es llamado la exposición de la 𝑖-ésima
𝑖
unidad. Hallar la distribución posterior para 𝜃, considerando que su distribución a priori es
𝒢(𝛼,𝛽).
15. Sean 𝑦 ,𝑦 ,⋯,𝑦 observaciones independientes tales que 𝑦 |𝜃~ℬℐ(𝑁,𝜃), donde los 𝑁 son
1 2 𝑛 𝑖 𝑖 𝑖
valores conocidos y 𝜃 es el parámetro desconocido de interés. Hallar la distribución posterior para
𝜃, considerando que su distribución a priori es ℬℰ(𝛼,𝛽).
16. Suponga que y = (𝑦 ,⋯,𝑦 ) es una muestra aleatoria de la distribución normal(𝜃,𝜎2), donde 𝜃
1 𝑛
es un valor conocido, y que 𝜎2~𝒢ℐ(𝛼,𝛽).
a. Probar que la distribución posterior es 𝒢ℐ(𝛼 = 𝑛+𝛼,𝛽 = 𝛽+ 1 ∑𝑛 (𝑦 −𝜃)2).
𝑛 2 𝑛 2 𝑖=1 𝑖
3

b.  Probar que la distribución predictiva posterior para 𝑦̃ = 𝑦̃  es 𝒯 (𝜃, 𝛽 𝑛).
|     |     |     |     | 𝑖 2𝛼 𝑛 𝛼 |     |     |
| --- | --- | --- | --- | -------- | --- | --- |
𝑛
𝑚𝛽
c.  Probar que la distribución predictiva posterior para 𝑦̃ = ∑𝑚 𝑦̃  es 𝒯 (𝑚𝜃, 𝑛).
𝑖=1 𝑖 2𝛼
𝑛 𝛼 𝑛

17. Suponga que y = (𝑦 ,⋯,𝑦 ) es una muestra aleatoria de la distribución uniforme(0,𝜃) y que 𝜃
| 1   | 𝑛   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
tiene distribución de Pareto(𝛼,𝛽), cuya función de densidad es:

𝛼𝛽𝛼
|     | 𝑓(𝜃) | =   |  para 𝜃 > 𝛽  |     |     |     |
| --- | ---- | --- | ------------ | --- | --- | --- |
𝜃𝛼+1

a.  Probar que la distribución posterior es Pareto(𝛼 = 𝛼 +𝑛,𝛽 = max{𝛽,𝜔 }), donde 𝜔 =
|     |     |     | 𝑛   | 𝑛   | 𝑛   | 𝑛   |
| --- | --- | --- | --- | --- | --- | --- |
max{𝑦 ,⋯,𝑦 }.
1 𝑛
| b.  Probar que la distribución predictiva posterior para 𝑦̃ |     |     | = 𝑦̃ |  es:  |     |     |
| ----------------------------------------------------------- | --- | --- | ---- | ----- | --- | --- |
𝑖

|         | 𝛼       |         | 𝛼 𝛽       | 𝛼 𝑛    |       |     |
| ------- | ------- | ------- | --------- | ------ | ----- | --- |
|         | 𝑛       |         | 𝑛 𝑛       |        |       |     |
| 𝑓(𝑦̃|y) | =       | 𝐼 (𝑦̃)+ |           | 𝐼      | (𝑦̃)  |     |
|         |         | (0,𝛽 )  |           | (𝛽 ,∞) |       |     |
|         | (𝛼 +1)𝛽 | 𝑛       | (𝛼 +1)𝑦̃𝛼 | 𝑛 +1 𝑛 |       |     |
|         | 𝑛       | 𝑛       | 𝑛         |        |       |     |

c.  Probar que la distribución marginal para 𝑦 es:

𝛼𝛽𝛼
𝛼
| 𝑓(𝑦) |        | (𝑦)+  |           | (𝑦)   |     |     |
| ---- | ------ | ----- | --------- | ----- | --- | --- |
|      | =      | 𝐼     |           | 𝐼     |     |     |
|      | (𝛼+1)𝛽 | (0,𝛽) | (𝛼+1)𝑦𝛼+1 | (𝛽,∞) |     |     |

La Molina, 26 de agosto del 2026
4
