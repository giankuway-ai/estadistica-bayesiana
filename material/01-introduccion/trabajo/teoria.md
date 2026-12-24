# Teoría: introduccion

> Texto de las diapositivas. Las fórmulas pueden verse desarmadas: para ellas, usar teoria.pdf.

## 1. Introducción

```text
      La estadística Bayesiana le debe su nombre al trabajo pionero
      del reverendo Thomas Bayes titulado: An Essay towards solving
      a Problem in the Doctrine of Chances publicado en 1764.

      El artículo fue enviado a la Real Sociedad de Londres por Richard
      Price en 1763 quién escribió: Yo ahora le mando un ensayo
      que he encontrado entre los papeles de nuestro fallecido amigo

      Thomas Bayes y el cual, en mi opinión, tiene un gran mérito y

      bien merece ser preservado  ...
      Aunque la obra de Thomas Bayes data ya de más de dos siglos
      la estadística Bayesiana es relativamente nueva y actualmente
      ostenta un gran desarrollo aunque no ajena también a grandes
      controversias.
```

## 2. Introducción

```text
      La Estadística es el estudio de la incertidumbre. Una forma de
      lidiar con ella es pensar en las probabilidades.
      Algunos ejemplos: ¿cuál es la probabilidad de lanzar dos dados y
      obtener como suma cuatro? ¿cuál es la probabilidad que llueva
      mañana? ¿cuál es la probabilidad que el universo siga expan-
      diéndose para siempre?
      Existen tres enfoques diferentes para definir probabilidades.
      La definición clásica se basa en la suposición de que cada resul-
      tado es igualmente probable.
      La definición frecuentista requiere que se tenga una secuencia
      hipotética de eventos infinitos.
```

## 3. Introducción

```text
      La definición Bayesiana se basa en una perspectiva personal,
      donde la probabilidad es una medida del conocimiento que se
      tiene sobre un fenómeno de interés.
      Se trata de un enfoque subjetivo, pero que puede funcionar bien
      en una base estadística rigurosa, y que conduce a resultados
      mucho más intuitivos en comparación al enfoque frecuentista.
      En el ejemplo de la expansión del universo se podría considerar
      la teoría del multiverso, donde existe un número infinito de uni-
      versos paralelos y preguntarse qué fracción tiene universos que
      se expanden para siempre. Dependiendo de lo que se sepa sobre
      el universo, se podrían obtener diferentes respuestas.
```

## 4. Teorema de Bayes

```text
     Sean A y B dos eventos con Pr (B) > 0, entonces:
                                              Pr (B|A) Pr (A)
                            Pr (A|B) =
                                                  Pr (B)

     Si se tiene k eventos A1 , · · · , Ak , los cuales constituyen una
     partición del espacio muestral Ω:
                          Pr (B|Ai ) Pr (Ai )     Pr (B|Ai ) Pr (Ai )
        Pr (Ai |B) =                          = Pk
                               Pr (B)            j=1 Pr (B|Aj ) Pr (Aj )

     donde Pr (B) se le conoce como probabilidad total.
```

## 5. Teorema de Bayes

```text
  Ejemplo 1: Transmición de señales
      Un transmisor está enviando un mensaje mediante un código
      binario con señales de 0 y 1.
      Cada señal transmitida debe pasar por dos relevadores antes de
      llegar finalmente al receptor.
      En cada relevador, la probabilidad de que la señal enviada sea
      diferente de la señal recibida (inversión de señal) es de 0,10. Los
      relevadores funcionan independientemente uno de otro.
      El 60 % de todas las señales enviadas desde el transmisor son 1.
      Si un 1 es recibido por el receptor ¿cuál es la probabilidad de
      que haya sido enviado realmente un 1?
```

## 6. Estadística Bayesiana

```text
      Los objetivos en la estadística Bayesiana son representar y ac-
      tualizar la incertidumbre asociada a un parámetro θ .

      Un punto importante en la definición clásica de inferencia es
      que el parámetro θ es considerado como constante.
      La diferencia fundamental entre la teoría clásica y la Bayesiana
      está en que θ es considerado una variable aleatoria.
      La incertidumbre inicial sobre θ se representa usando una distri-
      bución inicial o distribución a priori.
      El proceso de actualización de la distribución a priori se realiza
      incorporando la información contenida en los datos, lo que per-
      mite hallar la distribución posterior para θ.
```

## 7. Estadística Bayesiana

```text
      El teorema de Bayes, definido anteriormente usando eventos,
      puede presentarse en términos de funciones de probabilidad o
      densidad:
                                               f (y |θ) f (θ)
                                 f (θ|y ) =
                                                   f (y )
      La distribución marginal para y se puede obtener de la siguiente
      manera:
                        (P
                              f (y |θ) f (θ)               si θ es discreta
                f (y ) = R θ
                          θ f (y |θ) f (θ) dθ              si θ es continua

      y es llamada la distribución predictiva a priori.
```

## 8. Estadística Bayesiana

```text
      La distribución a priori representa lo que es conocido de θ antes
      de observar los datos y se denota por f (θ).
      La distribución posterior representa lo que se conoce de θ des-
      pués de observar los datos y se denota por f (θ|y ).
      La función f (y |θ) es la distribución muestral e incorpora la
      información proporcionada por los datos.
      El núcleo de la distribución posterior es:

                                  f (θ|y ) ∝ f (y |θ) f (θ)

      En muchos casos la distribución muestral se reemplaza por la
      función de verosimilitud L (θ|y) en el teorema de Bayes cuando

      se dispone de una muestra aleatoria.
```

## 9. Estadística Bayesiana

```text
  Ejemplo 2: Modelo Bernoulli
      Suponga que se toma una muestra aleatoria de tamaño n desde
      la distribución:
                                         y |θ ∼ B (θ)
      y que a priori θ ∼ BE (α, β). Hallar la distribución posterior.


  Ejemplo 3: Modelo Poisson
      Suponga que se toma una muestra aleatoria de tamaño n desde
      la distribución:
                                         y |λ ∼ P (λ)
      y que a priori λ ∼ G (α, β). Hallar la distribución posterior.
```

## 10. Distribución predictiva posterior

```text
      Luego de obtener la distribución posterior es posible realizar el
      proceso de predicción sobre una cantidad no observable ỹ que
      se define a partir de la distribución muestral.
      Algunas opciones son:
                                                                         m
                                           Pm                     1 X
                       ỹ = yei     ỹ =       i=1 y
                                                   ei    ỹ =                yei
                                                                 m
                                                                      i=1

      La distribución predictiva posterior:
                     (P
                           f (ỹ |θ) f (θ|y)                si θ es discreta
          f (ỹ |y) = R θ
                       θ f (ỹ |θ) f (θ|y) dθ               si θ es continua
```

## 11. Distribución predictiva posterior

```text
  Ejemplo 4: Distribución predictiva posterior modelo Bernoulli
      Considerar el modelo Bernoulli del ejemplo 2. Hallar la distri-
      bución predictiva posterior para ỹ = yei , un nuevo ensayo de
      Bernoulli.


  Ejemplo 5: Distribución predictiva posterior modelo Poisson
      Considerar el modelo de Poisson del ejemplo    3. Hallar la distri-
      bución predictiva posterior para ỹ = m   i=1 i , el número total
                                             P
                                                   y
                                                   e
      de eventos de interés en una nueva muestra ye1 , · · · , yem . Asumir
      que α es un número entero.
```
