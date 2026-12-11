# Teoría: regresion

> Texto de las diapositivas. Las fórmulas pueden verse desarmadas: para ellas, usar teoria.pdf.

## 1. Modelo de regresión lineal

```text
      El objetivo es describir el comportamiento de una variable res-
      puesta y en función de k variables predictoras x1 , · · · , xk .
      Se define el valor de la media de yi como:

          E (Yi |β, X) = β0 + β1 xi 1 + · · · + βk xik                  i = 1, · · · , n

      Si xi = (1, xi 1 , · · · , xik ) y β = (β0 , · · · , βk )T entonces:

                    E (Yi |β, X) = xi β y Var (Yi |β, X) = σ 2

      Se asume que los errores son independientes con distribución
      normal cuya media es cero y varianza σ 2 .

                                   Yi = E (Yi |β, X) + ϵi
```

## 2. Modelo de regresión Bayesiano

```text
      Se asume a priori una distribución no informativa:
                                                  1
                                       f β, σ 2 ∝ 2

                                                 σ
      La distribución condicional para β dado σ 2 :

                                 β|σ 2 , y ∼ N β̂, σ 2 Vβ



      donde:
                            −1                               − 1
                    β̂ = XT X    XT y                 Vβ = XT X
```

## 3. Modelo de regresión Bayesiano

```text
      Se puede probar que:

                  σ 2 |y ∼ χ2 − inversa de escala n − k − 1, s 2



      donde:
                                     1                        T
                      s2 =

                                                    y − Xβ̂          y − Xβ̂
                              n−k −1
      La distribución predictiva posterior es:
                                 ZZ
                  f (ỹ |y) =            f ỹ |β, σ 2 f β, σ 2 |y dβdσ 2



      El proceso de estimación Bayesiano del modelo de regresión se
      realiza usando el proceso de simulación.
```

## 4. Validación del modelo

```text
      Uno de los métodos para validar el modelo usa la distribución
      predictiva posterior.

      Se simulan varias muestras ỹ1 , · · · , ỹn de la distribución predic-
      tiva posterior usando las observaciones del conjunto de datos.
      Se observará la posición relativa de yi con respecto a la distri-
      bución de los valores simulados de ỹi .
      Si yi se encuentra hacia alguno de los extremos significa que es
      un outlier potencial.
      Se puede resumir cada distribución predictiva usando los cuan-
      tiles 5 y 95 para luego unir sus valores con una línea.
```

## 5. Validación del modelo

```text
      Un segundo método para validar el modelo está basado en el
      uso de los residuales Bayesianos.
      Se sabe que:

                      ϵi ∼ N 0, σ 2            donde ϵi = yi − xi β



      La probabilidad a priori que yi sea un outlier es:

                                Pr(|ϵi | > kσ) = 2Φ(−k)

      donde Φ es la función de distribución acumulada de la normal
      estándar.
```

## 6. Validación del modelo

```text
      La probabilidad posterior que yi sea un outlier es:
                                          Z
        pi = Pr(|ϵi | > kσ|y) =                (1 − Φ(z1 ) + Φ(z2 ))f (σ 2 |y)dσ 2

      Las funciones z1 y z2 son:
                         (k − ϵ̂i /σ)                       (−k − ϵ̂i /σ)
                     z1 = √                        z2 =       √
                            1 − hii                             1 − hii

      donde ϵ̂i = yi − xi β̂ y hii es el i−ésimo valor leverage.
      Las probabilidades posteriores pueden ser graficadas con cada
      una de las variables predictoras para detectar la presencia de
      outliers.
```

## 7. Ejemplo 21: Empresa inmobiliaria

```text
  Ejemplo 21: Empresa inmobiliaria
      Una empresa inmobiliaria desea hallar un modelo de regresión
      para Y = precio de un departamento (miles de dólares) en fun-
      ción de: X1 = área construida (m2 ), X2 = distancia al centro
      comercial (cientos de metros) y X3 = antigüedad (años).
      La empresa quiere estimar el precio de los departamentos para
      las siguientes combinaciones:
      Combinación                Área            Distancia              Antigüedad
          A                      200                 8                       0
          B                      150                 8                       0
          C                      200                10                       1
          D                      150                10                       1
```

## 8. Ejemplo 21: Empresa inmobiliaria

```text
  Ejemplo 21: Empresa inmobiliaria
    1 Hallar el modelo de regresión lineal múltiple usando el método

      de mínimos cuadrados ordinarios.
    2 Realizar el proceso de simulación de los coeficientes de regresión

      del modelo, considerando una distribución a priori no informa-
      tiva. Usar 5000 números pseudoaleatorios y set.seed(500).
    3 Estimar los coeficientes de regresión del modelo usando los va-

      lores simulados obtenidos en la pregunta anterior.
    4 Estimar el precio promedio de los departamentos en las combi-

      naciones A, B, C y D usando los valores simulados obtenidos en
      la pregunta 2.
```

## 9. Ejemplo 21: Empresa inmobiliaria

```text
  Ejemplo 21: Empresa inmobiliaria
    5 Realizar el proceso de simulación del precio de los departamentos

      en las combinaciones A, B, C y D a partir de la distribución
      predictiva posterior usando set.seed(600).
    6 Estimar el precio de los departamentos en las combinaciones A,

      B, C y D usando los valores simulados obtenidos en la pregunta
      anterior.
    7 Validar el modelo de regresión estimado usando la distri-

      bución predictiva posterior y los residuales Bayesianos. Usar
      set.seed(700).
```
