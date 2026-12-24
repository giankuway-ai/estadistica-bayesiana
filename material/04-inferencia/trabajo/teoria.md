# Teoría: inferencia

> Texto de las diapositivas. Las fórmulas pueden verse desarmadas: para ellas, usar teoria.pdf.

## 1. Introducción

```text
      La teoría de decisión es un área de suma importancia en esta-
      dística ya que muchos problemas del mundo real pueden tomar
      la forma de un problema de decisión.
      El proceso de inferencia estadística puede ser entendido como
      un problema de decisión.
      Luego de observar un conjunto de datos: ¿qué valor debo uti-
      lizar para estimar el parámetro?¿qué decisión debo tomar con
      respecto a las hipótesis consideradas?
      En la estadística Bayesiana el proceso de inferencia se realiza
      sobre la distribución posterior.
```

## 2. Elementos en la teoría de decisión

```text
      Existen muchos enfoques en la teoría de la decisión pero quizás
      el más coherente sea el enfoque Bayesiano ya que considera toda
      la información disponible para la toma de decisiones.

      Se tiene un espacio paramétrico Θ que describe todos los posi-
      bles estados de la naturaleza.
      Se considera un conjunto de acciones A sobre las cuales tomar
      la decisión.
      Se define una función pérdida L (θ, a) que determina la pérdida
      en la que se incurre al tomar la decisión a cuando el verdadero
      estado de la naturaleza es θ.
```

## 3. Pérdida esperada posterior

```text
      Se requiere una distribución posterior f (θ|y ) que contenga toda
      la información disponible sobre el parámetro.
      La idea es optar por la acción que minimice la pérdida esperada
      posterior.

      Se busca minimizar la siguiente expresión:
                                           Z
                           ρ (a, y ) =             L (θ, a) f (θ|y ) dθ
                                               θ

      El resultado anterior representa la pérdida esperada al tomar la
      acción a habiendo observado el valor y .
```

## 4. Regla de decisión y riesgo de Bayes

```text
      Los diferentes valores de y determinarán distintos valores de a
      que minimicen la pérdida esperada posterior.
      El conjunto de estos valores, denotados por d(y ), constituyen
      la regla de decisión de Bayes.
      Para una regla de Bayes se puede calcular el riesgo asociado a
      este conjunto de acciones usando el riesgo de Bayes:
                                         Z
                         RB (d) =              ρ (d (y ) , y ) f (y ) dy
                                           y

      El riesgo de Bayes será menor al costo esperado de cualquier
      otra estrategia o decisión.
```

## 5. Ejemplo: Política de vacunación

```text
  Ejemplo 18: Política de vacunación
      Una autoridad en salud pública desea desarrollar una política de
      vacunación contra una enfermedad la cual es causa de ausen-
      tismo en el trabajo.
      Estudios realizados sugieren que el 60 % de la población ya está
      inmunizada.
      Se ha desarrollado una prueba simple en la piel para decidir a
      quién se debe vacunar, pero no es completamente confiable.
      La pérdida por no vacunar a un individuo vulnerable es 20 soles
      mientras que la pérdida por vacunar a una persona inmune es 8
      soles. No hay pérdida cuando se vacuna a una persona vulnerable
      o cuando no se vacuna a una persona inmune.
```

## 6. Ejemplo: Política de vacunación

```text
  Ejemplo 18: Política de vacunación
      Las probabilidades de reacción a la prueba mencionada se pre-
      sentan a continuación:
                      Insignificante              Suave         Moderada   Fuerte
     Inmune                0.35                   0.30          0.21       0.14
    Vulnerable             0.09                   0.17          0.25       0.49

    1   Calcular las probabilidades posteriores.
    2   Hallar las pérdidas esperadas posteriores y la correspondiente
        regla de Bayes.
    3   Calcular el riesgo de Bayes.
```

## 7. Ejemplo: Densidad de un material

```text
  Ejemplo 19: Densidad de un material
      Un material es clasificado por la compañía que lo produce según
      su densidad. Sea θ la verdadera densidad del material.
      Si 0 < θ ≤ 1 el material es de tipo A, si 1 < θ ≤ 2 el material
      es de tipo B y si θ > 2 el material es de tipo C.
      El material es sometido a una prueba cuyo resultado, y , definirá
      como será clasificado.
      Suponga que:

                          f (y |θ) = exp {−y + θ}                 y >θ

      y que θ ∼ E (1).
```

## 8. Ejemplo: Densidad de un material

```text
  Ejemplo 19: Densidad de un material
      La pérdida (en soles) obtenida por clasificar incorrectamente el
      material se da en la siguiente tabla:
         Verdadero                               Clasificado como
            tipo                     A                   B                 C
              A                      0                   2                 4
              B                      1                   0                 1
              C                      2                   1                 0

    1   Obtener la distribución posterior.
    2   ¿Como clasificaría un material sometido a prueba cuyo resultado
        es y = 4?
```

## 9. Estimación puntual

```text
      La distribución posterior ofrece un resumen completo del proce-
      so de inferencia sobre el parámetro θ.
      Sin embargo, en algunos casos es necesario obtener un valor
      estimado del parámetro desconocido: ¿qué valor elegir como
      estimador de θ?
      Se define una función pérdida L (θ, a) que determina la pérdida
      en la que se incurre al tomar la decisión a cuando el verdadero
      estado de la naturaleza es θ.
      La idea es optar por la acción que minimice la pérdida esperada
      posterior:                  Z
                           ρ (a, y ) =             L (θ, a) f (θ|y ) dθ
                                               θ
```

## 10. Estimación puntual

```text
  Teorema
  El estimador para θ bajo la función pérdida cuadrática:


                               L (θ, a) = (θ − a)2

  es la media de la distribución posterior.


  Teorema
  El estimador para θ bajo la función pérdida valor absoluto:


                                L (θ, a) = |θ − a|

  es la mediana de la distribución posterior.
```

## 11. Estimación puntual

```text
  Teorema
  El estimador para θ bajo la función pérdida 0-1:

                                         (
                                            0 si |a − θ| ≤ ϵ
                          L (θ, a) =
                                            1 si |a − θ| > ϵ

  es la moda de la distribución posterior.
```

## 12. Ejemplo: Incendios semanales

```text
  Ejemplo 20: Incendios semanales
      Suponga que el número de incendios semanales ocurridos en
      una ciudad tiene distribución de Poisson con parámetro θ.
      Se decide utilizar una distribución a priori conjugada:

                                  θ ∼ G (α = 2, β = 1)

      Suponga que el número total de incendios observados en una
      muestra de 10 semanas fue 4.
      Hallar la distribución posterior y luego estimar el número medio
      de incendios por semana usando las funciones pérdida cuadráti-
      ca, valor absoluto y 0-1.
```

## 13. Intervalos de credibilidad

```text
      El intervalo de credibilidad central posterior del 100 (1 − α) %
      consiste de dos cuantiles debajo y por encima de los cuales se
      tiene exactamente 100 (α/2) % de la probabilidad posterior.
      El intervalo de máxima densidad posterior (highest posterior
      density) es la región que contiene el 100 (1 − α) % de la pro-
      babilidad posterior, tal que la función de densidad dentro de la
      región nunca es menor a la de cualquier punto fuera de la mis-
      ma.
  Ejemplo 20: Incendios semanales (continuación)
      Hallar el intervalo de credibilidad central y de máxima densidad
      posterior del 98 % para θ.
```

## 14. Pruebas de hipótesis

```text
      Una prueba de hipótesis consiste en tomar una decisión entre
      dos alternativas: H0 : θ ∈ Ω0 y H1 : θ ∈ Ω1 .
      En el análisis Bayesiano se calculan las probabilidades a priori y
      a posteriori para H0 y H1 :

                        A favor de H0                           A favor de H1
   A priori      π0 = Pr (θ ∈ Ω0 |f (θ))                π1 = Pr (θ ∈ Ω1 |f (θ))
   Posterior    α0 = Pr (θ ∈ Ω0 |f (θ|y ))             α1 = Pr (θ ∈ Ω1 |f (θ|y ))

      La razón π1 /π0 es llamada odds a priori y la razón α1 /α0 es
      llamada odds posterior.
```

## 15. Pruebas de hipótesis

```text
       Se elige como verdadera la hipótesis que tenga la mayor proba-
       bilidad sobre la distribución posterior.
       El factor de Bayes a favor de H1 es:
                                           α1 /α0   α1 π 0
                                    B=            =
                                           π1 /π0   α0 π 1

       y nos informa de los cambios en nuestras creencias luego de
       observar los datos.
  Ejemplo 20: Incendios semanales (continuación)
      ¿Se puede afirmar que el número medio de incendios por semana
      es menor a 1? Hallar el odds a priori, el odds posterior y el factor
      de Bayes.
```

## 16. Pruebas de hipótesis

```text
          Factor de Bayes                      Evidencia             A favor de
           Mayor de 100                         Extrema           Hipótesis alterna
       De 30 a menos de 100                    Muy fuerte         Hipótesis alterna
       De 10 a menos de 30                       Fuerte           Hipótesis alterna
        De 3 a menos de 10                     Moderada           Hipótesis alterna
      Mayor de 1 a menos de 3                    Débil            Hipótesis alterna
                 1                              Ninguna               Ninguna
        De 0.3 a menos de 1                      Débil             Hipótesis nula
       De 0.1 a menos de 0.3                   Moderada            Hipótesis nula
      De 0.03 a menos de 0.1                     Fuerte            Hipótesis nula
      De 0.01 a menos de 0.03                  Muy fuerte          Hipótesis nula
           Menor de 0.01                        Extrema            Hipótesis nula
```
