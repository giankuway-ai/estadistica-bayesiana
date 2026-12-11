# Teoría: computacionales

> Texto de las diapositivas. Las fórmulas pueden verse desarmadas: para ellas, usar teoria.pdf.

## 1. Introducción

```text
      En muchos problemas prácticos la distribución posterior no tiene
      una forma analítica simple, especialmente cuando la distribución
      a priori no es conjugada con la función de verosimilitud
      Para superar estas dificultades, se emplean métodos compu-
      tacionales Bayesianos basados en simulación.
      El método de Monte Carlo se usa cuando es posible simular
      muestras a partir de una distribución posterior que pertenece a
      una función de probabilidad conocida.
      El muestreo de rechazo es una alternativa que permite obtener
      una muestra a partir de la distribución posterior utilizando dis-
      tribuciones auxiliares más fáciles de simular.


         Dr. Carlos López de Castilla Vásquez   Estadística Bayesiana
```

## 2. Distribuciones no conjugadas

```text
      Cuando la distribución a priori no es conjugada con la verosimi-
      litud se tienen modelos bayesianos no conjugados.
      La distribución posterior:
                                    f (y |θ) f (θ)
                     f (θ|y ) =                    = k f (y |θ) f (θ)
                                        f (y )

      donde k es la constante de normalización.
      El principal desafío en modelos no conjugados es que la cons-
      tante rara vez tiene una forma analítica cerrada.
      Para modelos de un solo parámetro:
                             
                                         1
                             P                         si θ es discreta
                                    θ f (y |θ)f (θ)
                      k=                 1
                             R                         si θ es continua
                                  θ f (y |θ)f (θ)dθ


        Dr. Carlos López de Castilla Vásquez      Estadística Bayesiana
```

## 3. Ejemplo: Componentes con falla

```text
  Ejemplo 22: Componentes con falla
      Una planta industrial produce un componente electrónico que
      tiene probabilidad 0.50 de presentar una falla menor detectable
      en inspección.
      En cada turno se producen n componentes, cuyo valor es alea-
      torio, ya que la producción se detiene cuando ocurre una falla
      crítica en la maquinaria.
      Sea y el número de componentes con falla menor en el turno.
      Se sabe por experiencia histórica que n ∼ GE (0,25).
    1   Hallar la distribución posterior para n si y = 5.
    2   Calcular el valor esperado y la variancia posterior de n.
    3   Calcular la mediana y moda posterior de n.

           Dr. Carlos López de Castilla Vásquez   Estadística Bayesiana
```

## 4. Ejemplo: Tiempo de respuesta

```text
  Ejemplo 23: Tiempo de respuesta
      Un ingeniero de sistemas está evaluando el tiempo de respuesta
      de un servidor que atiende solicitudes de consulta.
      Se asume que el tiempo de respuesta tiene distribución expo-
      nencial con parámetro θ que representa la tasa de atención del
      servidor.
      Se decide utilizar la siguiente distribución a priori:
                                                2
                              f (θ) =                              θ≥0
                                          π(1 + θ2 )

      Se registraron los tiempos de respuesta (en segundos) en una
      muestra de 5 solicitudes: 1.61, 3.72, 2.00, 1.53 y 0.43.

         Dr. Carlos López de Castilla Vásquez       Estadística Bayesiana
```

## 5. Ejemplo: Tiempo de respuesta

```text
  Ejemplo 23: Tiempo de respuesta
    1 Hallar la distribución posterior.
    2 Calcular el valor esperado y la variancia posterior.
    3 Calcular la mediana y moda posterior.
    4 Obtener un intervalo de credibilidad central posterior del 92 %
      para θ.
    5 Encontrar el estimador para θ, cuando la función pérdida es:

                                                  (θ − a)2
                                     L(θ, a) =
                                                     θ



         Dr. Carlos López de Castilla Vásquez   Estadística Bayesiana
```

## 6. Método de Monte Carlo

```text
     El método de Monte Carlo es una familia de técnicas de simula-
     ción que utilizan números aleatorios para aproximar cantidades
     matemáticas complejas.
     Suponga que se desea estimar h(θ) usando su media posterior:
                                                Z
                            E (h(θ)|y) =            h(θ)f (θ|y)dθ

     Se simula una muestra independiente θ(1) , · · · , θ(m) a partir de
     la distribución posterior.
     El estimador de Monte Carlo para h(θ) y su error estándar aso-
     ciado son:
                                             v
              m                                                    m
            1 X                                           1
                                             u
                                                                                         2
                                       EEh = t
                                                                   X
                           (j)
                                             u
      h=              h(θ )                                               h(θ(j) ) − h
            m                                       m(m − 1)
                j=1                                                 j=1

        Dr. Carlos López de Castilla Vásquez    Estadística Bayesiana
```

## 7. Ejemplo: Reacción frente a un antibiótico

```text
  Ejemplo 24: Reacción frente a un antibiótico
      Se desea estudiar la proporción de pacientes que presentan una
      reacción negativa frente a un nuevo antibiótico.
      Se llevó a cabo un estudio administrando una dosis del antibió-
      tico a una muestra de 16 pacientes de los cuales 7 presentaron
      una reacción negativa.
      Luego de consultar con algunos especialistas se decide usar a
      priori una distribución θ ∼ BE (α = 2, β = 4).
      Usar el método de Monte Carlo para estimar el logaritmo de
      la probabilidad que tiene un paciente de presentar una reacción
      negativa usando una muestra de 1000 valores simulados sobre
      la distribución posterior con set.seed(500).

         Dr. Carlos López de Castilla Vásquez   Estadística Bayesiana
```

## 8. Muestreo de rechazo

```text
     El muestreo de rechazo es usado para simular valores a partir de
     una distribución posterior f (θ|y) que no pertenece a una familia
     de distribuciones conocida.
     Se debe encontrar una distribución fácil de muestrear g (θ), lla-
     mada función envolvente, tal que para m > 0:

                                      f (θ|y) < mg (θ)

     Se genera un valor θ(j) ∼ g (θ) y se calcula el ratio:

                                               f (θ(j) |y)
                                       R=
                                               mg (θ(j) )

     Se genera u ∼ U(0, 1) y se acepta que θ(j) ∈ f (θ(j) |y) si u < R .

        Dr. Carlos López de Castilla Vásquez    Estadística Bayesiana
```

## 9. Ejemplo: Reacción frente a un antibiótico

```text
  Ejemplo 25: Métodos de muestreo
      El número de incendios semanales ocurridos en una ciudad tiene
      distribución de Poisson con parámetro θ, cuya distribución a
      priori es Rayleigh con parámetro σ = 2.
    1   Hallar la distribución posterior si en una muestra de cinco se-
        manas se observaron en total dos incendios.
    2   Implementar el muestreo de rechazo con set.seed(4572) usan-
        do 5000 valores simulados desde una función envolvente
                                                          √       gam-
        ma(shape = 2, scale = 0.5) para estimar h(θ) = θ.




          Dr. Carlos López de Castilla Vásquez   Estadística Bayesiana
```
