# Teoría: multiparametricos

> Texto de las diapositivas. Las fórmulas pueden verse desarmadas: para ellas, usar teoria.pdf.

## 1. Introducción

```text
      Aunque un problema puede considerar modelos con varios pa-
      rámetros, las conclusiones se suelen presentar solo para algunos
      pocos parámetros.
      En este caso el objetivo del análisis bayesiano será obtener la
      distribución posterior marginal de estos parámetros.
      Se empieza por calcular la distribución posterior conjunta y lue-
      go las distribuciones marginales de interés, por integración o a
      través del proceso de simulación.
      En muchos problemas no existe un real interés en algunos de
      los parámetros involucrados pero deben ser considerados para
      poder construir un modelo realista. Parámetros de este tipo son
      llamados parámetros de ruido.
```

## 2. Distribución a priori de Jereys

```text
      La versión multivariada para la distribución a priori no informa-
      tiva de Jereys es:
                                 f (θ) ∝ | det (J(θ)) |1/2

      donde J(θ) es la matriz de información de Fisher cuyos elemen-
      tos son:
                ∂ 2 log f (y |θ)                                ∂ 2 log f (y |θ)
                   "                           #                     "                #
       Jii = −E                  θ                     Jij = −E                  θ
                      ∂θi2                                          ∂θi ∂dθj

      Una alternativa es usar el producto de las distribuciones a priori
      de Jereys asumiendo independencia.
```

## 3. Ejemplo: Distribución a priori de Jereys

```text
  Ejemplo 13: Modelo normal
      Sea la distribución fundamental y |θ ∼ N µ, σ 2 . Hallar la dis-


      tribución a priori no informativa de Jereys para θ = µ, σ 2 .



  Ejemplo 14: Modelo multinomial
      Sea la distribución fundamental y|π ∼ M (n, π1 , π2 , π3 ). Ha-
      llar la distribución a priori no informativa de Jereys para
      π = (π1 , π2 , π3 ).
```

## 4. Caso 1: Distribución a priori no informativa

```text
      Considere un vector y1 , · · · , yn de n observaciones independien-
      tes desde la distribución N µ, σ 2 .
      La distribución a priori no informativa para µ y σ2 asumiendo
      independencia entre ambos parámetros es f µ, σ 2 ∝ σ −2 .
      La distribución posterior conjunta es:
                               1 h
                                                        i
             2      −n−2                  2            2
      f µ, σ |y ∝ σ      exp − 2 (n − 1) s + n (µ − y )

                              2σ
      La distribución posterior conjunta se puede factorizar de la si-
      guiente manera:
                         f µ, σ 2 |y = f µ|σ 2 , y f σ 2 |y
```

## 5. Caso 1: Distribución a priori no informativa

```text
      La distribución posterior condicional de µ dado σ 2 es:
                                                            σ2

                                       2
                                  µ|σ , y ∼ N            y,
                                                            n

      La distribución posterior marginal de σ 2 es:
                            σ 2 |y ∼ χ2 −inv esc n − 1, s 2



      La distribución posterior marginal para µ es:
                                               Z ∞
                         f (µ|y) =           f µ, σ 2 |y dσ 2

                                          0
                                                  s2

                                       ∼ tn−1 y ,
                                                  n
```

## 6. Caso 1: Distribución a priori no informativa

```text
      Un intervalo de credibilidad central al (1 − α) × 100 % para µ
      basado en su distribución marginal es:
                                 s                      s
                 y − tn−1,1−α/2 √ ≤ µ ≤ y + tn−1,1−α/2 √
                                  n                      n

      La distribución predictiva posterior para ye = yei es:
                              Z ∞Z ∞
              y |y) =              f ye|µ, σ 2 f µ, σ 2 |y dµdσ 2

           f (e
                           0
                              −∞
                                        1 2

                        ∼ tn−1 y , 1 +       s
                                        n
```

## 7. Ejemplo: Estimación de la velocidad de la luz

```text
  Ejemplo 15: Estimación de la velocidad de la luz
      Se realizó un experimento para medir el tiempo que requiere
      la luz para viajar una distancia de 7442 metros. Las medidas
      tomadas son desviaciones con respecto de 24 800 nanosegundos.
      El objetivo es realizar el proceso de inferencia para la media y
      varianza considerando un modelo normal y una distribución a
      priori no informativa.
    1 Hallar un intervalo de credibilidad central del 95 % para µ usan-
      do su distribución posterior marginal.
    2 Hallar un intervalo de credibilidad central del 95 % para σ 2 usan-
      do su distribución posterior marginal.
    3 Hallar un intervalo de credibilidad central del 95 % para y  e = yei
      usando su distribución predictiva posterior.
```

## 8. Caso 2: Distribución a priori conjugada

```text
      La distribución a priori conjugada se obtiene multiplicando las
      siguientes distribuciones:
                                                        σ2

                               2
                         µ|σ        ∼ N            µ0 ,
                                                        k0
                            σ 2 ∼ χ2 − inv escala υ0 , σ02



      La distribución obtenida es llamada normal χ2 −inversa de escala
      y se denota por:
                                              σ2

                                2              2       2
                         µ, σ       ∼ N χ µ0 , , υ0 , σ0
                                              k0
```

## 9. Caso 2: Distribución a priori conjugada

```text
      La distribución posterior es:
                                         σ2

                             2                 2  2
                       µ, σ |y ∼ N χ µn , , υn , σn
                                         kn

      donde se puede demostrar que:
                            k0           n
                 µn =            µ0 +        y
                          k0 + n      k0 + n
                 kn     = k0 + n
                 υn = υ0 + n
                                                            k0 n
              υn σn2 = υ0 σ02 + (n − 1) s 2 +                     (y − µ0 )2
                                                           k0 + n
```

## 10. Caso 2: Distribución a priori conjugada

```text
      La distribución posterior condicional de µ dado σ 2 es:
                                    σ2

                        2
                   µ|σ , y ∼ N µn ,
                                    kn
                                               k0
                                                                 1
                                                                               !
                                                  µ + σn2 y
                                               σ2 0
                                ∼ N               k0
                                                            , k
                                                       n
                                                     + σ2      0 + σn2
                                                  σ2          σ2

      La distribución posterior marginal de σ 2 es:
                            σ 2 |y ∼ χ2 − inv esc υn , σn2
```

## 11. Caso 2: Distribución a priori conjugada

```text
      La distribución posterior marginal de µ es:
                                                                #−(υn +1)/2
                                 kn (µ − µn )2
                                      "
                  f (µ|y) ∝ 1 +
                                      υn σn2
                                    σ2

                          ∼ tυn µn , n
                                     kn

      Un intervalo de credibilidad al (1 − α) × 100 % para µ es:
                                σn                      σn
                µn − tυn ,1−α/2 √ ≤ µ ≤ µn + tυn ,1−α/2 √
                                 kn                       kn
```

## 12. Ejemplo: Rendimiento de un proceso químico

```text
  Ejemplo 16: Rendimiento de un proceso químico
      Se sabe que el rendimiento porcentual promedio de un proceso
      químico es aproximadamente 12 %. Sin embargo se han obser-
      vado rendimientos por debajo del valor mencionado.
      Para comprobar si el rendimiento ha disminuido se toma una
      muestra aleatoria de tamaño 20 de un lote de materia prima
      y se obtuvo una media de 11.5 y una desviación estándar de
      0.3567.
      Suponga que el rendimiento porcentual tiene distribución normal
      y que la distribución a priori conjunta es:
                                    σ2   σ2

             µ, σ 2 ∼ N χ2 µ0 = 12,    =    , υ0 = 3, σ02 = 4
                                    k0   2
```

## 13. Ejemplo: Rendimiento de un proceso químico

```text
  Ejemplo 16: Rendimiento de un proceso químico
    1 Hallar un intervalo de credibilidad central del 95 % para µ usan-
      do su distribución posterior marginal.
    2 Hallar un intervalo de credibilidad central del 95 % para σ 2 usan-
      do su distribución posterior marginal.
    3 Simular 1000 números pseudoaletorios para (µ, σ 2 ) usando la
      distribución posterior conjunta. Considerar set.seed(200).
    4 Graficar los valores simulados para µ en la pregunta anterior.
      ¿Es posible afirmar que el rendimiento promedio del proceso ha
      disminuido?
```

## 14. Distribución a priori conjugada

```text
      Si y = (y1 , · · · , yk ) es el vector de observaciones entonces:
                                   y|θ ∼ M(n, θ)

      donde θ = (θ1 , · · · , θk ), kj=1 θj = 1 y kj=1 yj = n.
                                    P            P

      La distribución a priori conjugada es Dirichlet:
                                   θ ∼ D(α1 , · · · , αk )

      La distribución posterior es:
                  θ|y ∼ D(α1n = α1 + y1 , · · · , αkn = αk + yk )
```

## 15. Ejemplo: Intención de voto

```text
  Ejemplo 17: Intención de voto
      Se realizó una encuesta para analizar la intención de voto entre
      dos candidatos.
      De las 1570 personas encuestadas y1 = 660 apoyaron al candi-
      dato A, y2 = 581 al candidato B y y3 = 329 votarían en blanco
      o anularían su voto.
      Se asume que y|θ ∼ M(n = 1570, θ1 , θ2 , θ3 ) y que a priori
      θ ∼ D(α1 = 2, α2 = 2, α3 = 2).
    1 Calcular los parámetros de la distribución posterior.
    2 Usar el proceso de simulación para estimar la diferencia entre
      las proporciones de los que apoyan a los dos candidatos θ1 − θ2
      considerando 1000 números pseudoaleatorios y set.seed(300).
```
