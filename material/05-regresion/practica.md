Universidad Nacional Agraria La Molina
Departamento de Estadística e Informática
Ciclo 2026 – 2
Grupo H
Dr. Carlos López de Castilla Vásquez: clopez@lamolina.edu.pe

Quinta Práctica Dirigida de Estadística Bayesiana

1.  Se  realiza  un  experimento  para  predecir el  peso  de  un  recién  nacido  (gramos)  en  función  del
tiempo de gestación (en semanas) y el género (0 = masculino y 1 = femenino).  El conjunto de
datos PesoBebe se encuentra en el aula virtual del curso. Se asume que el modelo de regresión es:

𝑦𝑖 = 𝛽0 + 𝛽1𝑥1𝑖 + 𝛽2𝑥2𝑖 + 𝜀𝑖

donde 𝑦 = Peso, 𝑥1 = Tiempo y 𝑥2 = Género. Se asume que los 𝜀𝑖 son independientes, tienen
distribución normal con media cero y variancia 𝜎2.
a.  Estimar el modelo usando los mínimos cuadrados ordinarios.
b.  Simular  una  muestra  de  tamaño  5000  de  la  distribución  posterior  conjunta  de  (β, 𝜎2)
considerando una distribución a priori conjunta proporcional a  𝜎−2 usando  set.seed(5971).
Presentar el modelo de regresión estimado usando los valores simulados.

c.  Estimar el peso promedio al nacer de los niños que tuvieron 36 semanas de gestación y el peso

promedio al nacer de las niñas que tuvieron 40 semanas de gestación.

d.  Estimar el peso al nacer de un niño que tuvo 35 semanas de gestación y el peso de una niña

que tuvo 39 semanas de gestación. Usar set.seed(4987).

e.  Graficar la probabilidad posterior que tiene cada observación de ser outlier versus la variable
predictora cuantitativa usando 𝑘 = 1.5. Identificar los valores de las variables predictoras con
los que se obtiene la mayor probabilidad posterior.

2.  Se hizo un estudio de mercado  para estimar el consumo de cerveza (litros por persona  en una
semana) durante el verano en función del precio por litro de cerveza (soles), el ingreso promedio
mensual por consumidor (soles) y la temperatura del ambiente (grados Fahrenheit). Se decide
utilizar un modelo de regresión lineal múltiple bayesiano considerando la distribución a priori no
informativa  vista  en  clase.  Los  datos  obtenidos  se  encuentran  en  el  conjunto  de  datos
ConsumoCerveza.  Presentar  sus  resultados  usando  todos  los  decimales  obtenidos  en  su
resolución.
a.  Estimar y presentar el modelo de regresión lineal usando una muestra de tamaño 8000 a partir
de  la  distribución  posterior  conjunta  de  (𝛃, 𝜎2)  considerando  una  distribución  a  priori  no
informativa. Usar set.seed(9302).

b.  Estimar el consumo de cerveza por semana de una persona cuyo ingreso es 3500 soles, cuando
el  precio  de  la  cerveza  es  1.35  soles  por  litro  y  la temperatura  del  ambiente  es  60  grados
Fahrenheit. Usar set.seed(6471). Respuesta: 0.3685159

3.  Se realizó un experimento para evaluar el impacto de las variables: fuerza (g), potencia (mW),
temperatura (°C) y tiempo (años) sobre la resistencia de un cable (gm). Los datos se encuentran
en el archivo ResistenciaCable. Presentar sus resultados usando todos los decimales obtenidos en
su resolución.
a.  Presentar  el modelo  de regresión lineal usando una muestra de tamaño  8000 a partir de la
distribución  posterior  conjunta  de  (𝛃, 𝜎2)  considerando  una  distribución  a  priori  no
informativa. Usar set.seed(7543).

b.  Estimar la resistencia de un cable que fue sometido a 32 g de fuerza, 70 mW de potencia, 200

°C de temperatura y un tiempo 18 años. Usar set.seed(8291).

1

4.  El conjunto de datos Boston contiene información recopilada por el Servicio del Censo de los
Estados Unidos sobre el valor de las viviendas. Las variables consideradas son: crim = tasa de
criminalidad per cápita por ciudad, zn = proporción de tierra residencial zonificada para lotes de
más de 25,000 pies cuadrados, indus = proporción de acres no comerciales por ciudad, chas =
variable ficticia de Charles River (1 si el límite de tramo está en el río; 0 en caso contrario), nox
= concentración de óxidos nítricos (partes por 10 millones), rm = número medio de habitaciones
por  viviendas,  age  =  proporción  de  unidades  ocupadas  por el  propietario construidas  antes  de
1940, dis = distancia ponderada a cinco centros de empleo de Boston, rad = índice de accesibilidad
a las autopistas, tax = tasa de impuesto a la propiedad de valor total por 10,000 dólares, ptratio =
proporción alumno-docente por ciudad, black = 1000 (Bk - 0,63) ^ 2 donde Bk es la proporción
de negros por ciudad, lstat = % de la población de estatus bajo y medv = valor mediano  de las
casas ocupadas por propietarios en 1000 dólares. La variable respuesta es medv y el resto son
variables predictoras potenciales.
a.  Obtener  y  presentar  un  modelo  de  regresión  Bayesiano  usando  la  distribución  a  priori  no

informativa vista en clase. Use 6000 iteraciones y set.seed(6341).

b.  Estimar la norma ℒ1 = ∑ |𝛽𝑖|
c.  Hallar la media de los residuales Bayesiano a posteriori usando 𝑘 = 2.
d.  ¿Cuál es  la  distribución  posterior marginal  de  la  varianza?  ¿Cuáles  son  los  valores  de  sus

 usando los resultados obtenidos en la pregunta anterior.

𝑝
𝑖=1

parámetros?

La Molina, 7 de noviembre del 2026

2


