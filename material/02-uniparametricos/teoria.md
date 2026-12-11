# Teoría: uniparametricos

> Texto de las diapositivas. Las fórmulas pueden verse desarmadas: para ellas, usar teoria.pdf.

## 1. Modelo Bernoulli

```text
      Se tiene una secuencia de ensayos independientes de Bernoulli
      y = (y1 , · · · , yn ).
      La función de verosimilitud es:
                                         Pn                         Pn
                         L (θ|y) = θ           i=1 yi   (1 − θ)n−       i=1 yi



      Si la distribución a priori conjugada es θ ∼ BE (α, β), entonces:
                                  n                   n
                                                               !
                                X                    X
             θ|y ∼ BE αn =          yi + α, βn = n −    yi + β
                                       i=1                                 i=1
                                                                        Pm
      La distribución predictiva posterior para ye = i=1 yei , el número
      de éxitos en una nueva muestra de tamaño m, es:

                                  ye|y ∼ BB (m, αn , βn )
```

## 2. Ejemplo: Tratamiento para cáncer

```text
  Ejemplo 6: Tratamiento para cáncer
        Un médico propone un nuevo tratamiento para una forma de
        cáncer. Sea θ la proporción de pacientes con el nuevo trata-
        miento que sobreviven más de seis meses. Se considera que
        θ ∼ BE(α = 3, β = 7).
    1   Una muestra de 15 pacientes recibió el tratamiento y 9 sobrevi-
        vieron más de seis meses. Hallar la distribución posterior.
    2   Calcular la probabilidad posterior que la proporción de pacientes
        con el nuevo tratamiento que sobreviven más de seis meses sea
        mayor del 60 %.
    3   ¿Cuál es la probabilidad que en una nueva muestra de 5 pacien-
        tes solo 2 de ellos sobrevivan más de seis meses?
```

## 3. Caso 1: Modelo normal con varianza conocida

```text
      Se tiene una muestra y = (y1 , · · · , yn ) obtenida a partir de la
      distribución normal:
                               1               1

                                                          2
                  f (y |θ) = √     exp − 2 (y − θ)
                               2πσ           2σ

      La función de verosimilitud es:
                                                         n
                                  (                                    )
                                    1 X
                    L (θ|y) ∝ exp − 2     (yi − θ)2
                                   2σ
                                      i=1
                                 n n
                            ∝ exp − 2 θ2 − 2θy
                                                o
                                   2σ
```

## 4. Caso 1: Modelo normal con varianza conocida

```text
      La distribución a priori conjugada es:

                                       θ ∼ N µ0 , τ02



      La distribución posterior es:
                                          1
                                                                             
                                         τ02
                                               µ0 + σn2 y                1
               θ|y ∼ N µn =                   1              , τn2 = 1       
                                               τ02
                                                     + σn2            τ2
                                                                         + n
                                                                           σ20

      La distribución predictiva posterior para una nueva observación
      ye = yei es:
                          ye|y ∼ N µn , τn2 + σ 2
```

## 5. Ejemplo: Presión sanguínea

```text
  Ejemplo 7: Presión sanguínea
      Un pequeño estudio piloto evaluó la efectividad de una droga
      experimental en el control de la presión sanguínea de pacientes
      con moderada hipertensión.
      El cambio en la presión sanguínea de los pacientes (en mmHg)
      después de tomar la droga tiene una distribución normal con
      media desconocida y variancia 25.
      El experimento fue llevado a cabo con una muestra de 8 pa-
      cientes obteniéndose los siguientes resultados (valores negativos
      significan que la droga disminuyó la presión sanguínea, valores
      positivos que la incrementó): 3.7, 6.7, 10.5, 6.1, 17.6, 2.3,
      7.9 y 8.9.
```

## 6. Ejemplo: Presión sanguínea

```text
  Ejemplo 7: Presión sanguínea
    1   Obtener la distribución posterior para la media a partir de una
        distribución a priori θ ∼ N (0, 100).
    2   Calcular la probabilidad posterior de que el cambio promedio en
        la presión sanguínea de los pacientes sea menor que cero.
    3   Hallar la distribución predictiva posterior para el cambio en la
        presión sanguínea de un nuevo paciente. Calcular la probabilidad
        que la droga disminuya su presión sanguínea.
```

## 7. Caso 2: Modelo normal con media conocida

```text
     La función de verosimilitud para y = (y1 , · · · , yn ) es:
                                                    n
                                       (                           )
               2            2 −n/2          1 X                  2
           L σ |y ∝ σ

                                   exp − 2              (yi − θ)
                                           2σ
                                                               i=1

     La distribución a priori conjugada es:

                               σ 2 ∼ χ2 inv esc υ0 , σ02



     La distribución posterior es:
                                                                                   2
                                                         υ0 σ02 +
                                                                      Pn               !
                                                                       i=1 (yi − θ)
     σ 2 |y ∼ χ2 inv esc υn = υ0 + n, σn2 =
                                                                       υn
```

## 8. Ejemplo: Máquina empaquetadora

```text
  Ejemplo 8: Máquina empaquetadora
      Una máquina empaqueta un determinado producto de tal ma-
      nera que el peso de los paquetes se distribuye normalmente con
      una media igual a 500 gramos.
      Ultimamente se ha recibido un número importante de quejas
      relacionadas al peso de los paquetes por lo que se considera la
      posibilidad que el proceso no se encuentre funcionando de forma
      correcta.
      El proceso de control de calidad toma en cuenta la variabilidad
      que es un indicador de confiabilidad del producto.
      Se considera que el proceso se encuentra bajo control cuando
      la varianza no supera los 0.05 gramos2 .
```

## 9. Ejemplo: Máquina empaquetadora

```text
  Ejemplo 8: Máquina empaquetadora
       Se elige al azar una muestra de 14 paquetes cuyos pesos (en
       gramos) se muestran a continuación:

    499.75     500.42        500.20       500.16      500.26         500.18   500.06
    500.10     500.28        499.85       500.27      499.75         499.81   499.95

       Suponga que a priori: σ 2 ∼ χ2 inv esc υ0 = 4, σ02 = 0,025 .


   1   Hallar la distribución posterior.
   2   Calcular la probabilidad posterior que el proceso se encuentre
       fuera de control.
```

## 10. Modelo Poisson

```text
     Se tiene una muestra y = (y1 , · · · , yn ) obtenida desde la distri-
     bución de Poisson con parámetro θ.
     La distribución a priori conjugada es :

                                        θ ∼ G (α, β)

     La distribución posterior es:
                                               n
                                                                       !
                                               X
                   θ|y ∼ G        αn = α +           yi , βn = β + n
                                               i=1

     La distribución predictiva posterior para una nueva observación
     ye = yei , cuando α es entero positivo, es:

                                   ye|y ∼ BN (αn , βn )
```

## 11. Ejemplo: Incendios semanales

```text
  Ejemplo 9: Incendios semanales
        Suponga que el número de incendios semanales ocurridos en
        una ciudad tiene distribución de Poisson con parámetro θ.
        Se decide utilizar una distribución a priori θ ∼ G (α = 2, β = 1).
    1   Hallar la distribución posterior si el número total de incendios
        observados en una muestra de 10 semanas fue 4.
    2   Calcular la probabilidad posterior que el número promedio de
        incendios semanales en la ciudad sea menor que uno.
    3   Calcular la probabilidad que, para la siguiente semana, el número
        de incendios en la ciudad sea menor que tres.
```

## 12. Modelo exponencial

```text
     La distribución exponencial es usada para modelar tiempos de
     espera. Su función de densidad es:

                         f (y |θ) = θ exp {−θy }              y >0

     y el parámetro θ es llamado la tasa.
     La distribución a priori conjugada es:

                                        θ ∼ G (α, β)

     La correspondiente distribución posterior es:
                                                                   n
                                                                              !
                                                                   X
                   θ|y ∼ G        αn = α + n, βn = β +                   yi
                                                                   i=1
```

## 13. Ejemplo: Tiempo de vida

```text
  Ejemplo 10: Tiempo de vida
        Suponga que el tiempo de vida de un componente eléctrico tiene
        distribución exponencial con parámetro θ y que su distribución
        a priori es θ ∼ G (α = 45, β = 5).
        En una muestra de 10 componentes se encontraron los siguientes
        resultados (en miles de horas):

                    0.052       0.105       0.234     0.031       0.061
                    0.243       0.118       0.173     0.042       0.007

    1   Hallar la distribución posterior para θ.
    2   Calcular la probabilidad posterior que el tiempo medio de vida
        sea mayor de 100 horas.
```

## 14. Distribuciones no informativas

```text
      Muchas veces se desean distribuciones a priori que puedan ga-
      rantizar una mínima influencia en la distribución posterior.
      Tales distribuciones son llamadas distribuciones a priori de refe-
      rencia y la densidad a priori es descrita como vaga, plana, difusa
      o no informativa.
      La razón para utilizar distribuciones a priori no informativas es
      dejar que los datos hablen por sí mismos de modo que el proceso
      de inferencia no se encuentre afectado por información externa
      a ellos.
      Una aproximación usada para definir distribuciones a priori no in-
      formativas fue desarrollada por Jereys, quien se basó en trans-
      formaciones uno a uno del parámetro.
```

## 15. Principio de invariancia de Jereys

```text
      El principio considera que cualquier regla para determinar la
      distribución a priori debe conducir a un resultado equivalente si
      se aplica al parámetro transformado.
      La distribución a priori no informativa de Jereys es:

                                     f (θ) ∝ [J (θ)]1/2

      donde J (θ) es la información de Fisher:
                                   2 #
                                                  d2
                "                             "                  #
                    d
      J (θ) = E        log f (y |θ)   θ = −E          log f (y |θ) θ
                   dθ                             dθ2
```

## 16. Ejemplo: Tratamiento para cáncer

```text
  Ejemplo 11: Continuación Tratamiento para cáncer
        Considerar la información del ejemplo 6 sobre un nuevo trata-
        miento para una forma de cáncer. Suponga que el médico no
        tiene información previa sobre θ.
    1   Hallar la distribución a priori no informativa de Jereys para θ.
    2   Una muestra de 15 pacientes recibió el tratamiento y 9 de ellos
        sobrevivieron más de seis meses. Hallar la distribución posterior
        para θ.
    3   ¿Cuál es la probabilidad que en una nueva muestra de 5 pacien-
        tes solo 2 de ellos sobrevivan más de seis meses?
```

## 17. Mixtura de distribuciones a priori

```text
      Suponga que f1 (θ) , f2 (θ) , · · · , fk (θ) son distribuciones a priori
      conjugadas para θ que conducen a las distribuciones posteriores:
      f1 (θ|y) , f2 (θ|y) , · · · , fk (θ|y) respectivamente.
      Considere la siguiente mixtura de distribuciones:
                                                k
                                                X
                                     f (θ) =          wi fi (θ)
                                                i=1

      donde wi es el peso de cada distribución a priori fi (θ).
      La distribución posterior es:
                                                k
                                                X
                                 f (θ|y) =            wi∗ fi (θ|y)
                                                i=1
```

## 18. Ejemplo: Moneda con imperfecciones

```text
  Ejemplo 12: Moneda con imperfecciones
        Suponga que una moneda se hace girar sobre una mesa y sea θ
        la probabilidad de que aparezca cara.
        Dadas las posibles imperfecciones en el borde de la moneda, se
        podría pensar que θ es aproximadamente 0.3 o 0.7.
        Se considera la siguiente distribución a priori:
                                 1              3
                          f (θ) = BE 1 (6, 14) + BE 2 (7, 3)
                                 4              4
    1   Hallar la distribución posterior asumiendo que en diez lanza-
        mientos de la moneda se observaron 4 caras y 6 sellos.
    2   Calcular la probabilidad que θ se encuentre entre 0.3 y 0.7.
```
