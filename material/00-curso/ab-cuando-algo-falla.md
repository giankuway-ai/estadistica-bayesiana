# Cuando la prueba A/B no sale como esperabas

La [página anterior](bayes-experimentos-no-parametrica.md#2-pruebas-ab) resuelve una prueba A/B donde todo sale bien. Aquí va lo demás: qué hacer cuando algo falla, cuando no hubo experimento y cuándo sirve probar con datos pasados (*backtesting*).

<picture>
<source media="(max-width: 600px)" srcset="../../assets/ab-celular.svg">
<img src="../../assets/ab.svg" width="100%" alt="Seis situaciones en que una prueba A/B no sale como se esperaba, con qué revisar y qué hacer en cada una">
</picture>

**Bayes no arregla un experimento mal hecho.** Si el reparto está roto, entrega una posterior muy segura y equivocada. Por eso la primera fila se revisa siempre, antes de mirar el resultado.

| Qué pasó | Para estudiarlo |
|---|---|
| El reparto salió mal | capítulos 2 y 4 del curso · Fabijan y otros (2019), [*Diagnosing Sample Ratio Mismatch*](https://doi.org/10.1145/3292500.3330722) |
| Un grupo afecta al otro, no usan lo asignado o faltan resultados | tema 3.6 del [mapa](mas-alla-del-silabo.md) · Ohnishi y Sabbaghi (2024), [*Bayesian Analysis*](https://doi.org/10.1214/22-ba1347) |
| Pocos datos o un resultado dudoso | temas 3.4 y 4.1 |
| El efecto cambia con los días | tema 5.22 |
| Lanzaste a todos | tema 5.22 · Brodersen y otros (2015), [*Inferring causal impact*](https://doi.org/10.1214/14-aoas788) |
| Nunca hubo reparto al azar | tema 5.6 · Li, Ding y Mealli (2023), [*Bayesian causal inference: a critical review*](https://doi.org/10.1098/rsta.2022.0153) |

Todos los datos de los ejemplos son inventados.

## 1. ¿Se rompió el reparto?

Planeaste mitad y mitad, y de 10 000 personas llegaron 5300 a A y 4700 a B. Parece poca diferencia. ¿Es azar?

```r
yA <- 5300; yB <- 4700; n <- yA + yB
chisq.test(c(yA, yB))$p.value
#> 1.973175e-09
# logaritmo del factor de Bayes, con priori Beta(1, 1)
lbf <- lbeta(1 + yA, 1 + yB) - n * log(0.5)
exp(lbf)   # factor de Bayes contra el 50/50
#> 830313.5
round(qbeta(c(0.025, 0.975), 1 + yA, 1 + yB), 3)
#> 0.52 0.54
```

**No es azar.** Los datos son unas 830 000 veces más probables con un reparto distinto que con el 50/50. No sirve corregir los números: algo decidió quién quedó en cada grupo (un error de registro, un filtro, una página que carga lento) y ese algo también puede cambiar la conversión.

## 2. Lanzaste a todos, sin grupo de control

El cambio salió en toda una ciudad el día 61. Hay otra ciudad parecida que no lo recibió. La idea es usarla para predecir **qué habría pasado sin el cambio** y restar. Es la predictiva de la regresión del capítulo 5:

```r
set.seed(1)
dia <- 1:80; antes <- dia <= 60
# x: ciudad sin el cambio; y: ciudad con el cambio desde el día 61 (efecto real: 10)
x <- 100 + 0.3 * dia + 8 * sin(2 * pi * dia / 7) + rnorm(80, 0, 3)
y <- 20 + 0.8 * x + rnorm(80, 0, 4) + ifelse(antes, 0, 10)
# predictiva de la regresión lineal con priori no informativa
efecto <- function(y, x, fit, pred, S = 10000) {
  X <- cbind(1, x[fit]); V <- solve(t(X) %*% X); b <- drop(V %*% t(X) %*% y[fit])
  gl <- sum(fit) - 2; s2 <- sum((y[fit] - X %*% b)^2) / gl
  sig <- sqrt(gl * s2 / rchisq(S, gl))
  B <- b + t(chol(V)) %*% matrix(rnorm(2 * S), 2) %*% diag(sig)
  sin <- cbind(1, x[pred]) %*% B + matrix(rnorm(sum(pred) * S), sum(pred)) %*% diag(sig)
  colMeans(y[pred] - sin)
}
q <- c(0.025, 0.5, 0.975)
# comparar antes y después, sin más
mean(y[!antes]) - mean(y[antes])
#> 17.90143
# qué habría pasado sin el cambio
round(quantile(efecto(y, x, antes, !antes, 4000), q), 1)
#> 7.6 9.6 11.6
# prueba falsa: fingir que el cambio fue el día 41
round(quantile(efecto(y, x, dia <= 40, dia > 40 & antes, 4000), q), 1)
#> -2.9 -0.5 1.9
```

- **Comparar antes y después da 17,9**, casi el doble del efecto real. Las ventas ya venían creciendo solas.
- **Con la otra ciudad sale 9,6**, entre 7,6 y 11,6. El efecto real, 10, queda dentro.
- **La prueba falsa da cerca de cero**, como debe ser. Si diera un efecto donde no hubo nada, el método no sería confiable.

Esto funciona **si el cambio no afectó a la otra ciudad** y si la relación entre las dos se habría mantenido. Los datos no pueden probar eso. El paquete `CausalImpact` (Brodersen) hace lo mismo con un modelo mejor, que admite tendencia y estacionalidad.

## 3. Backtesting: probar con el pasado

Se usa la misma palabra para tres cosas:

| Qué pruebas | Cómo | Cuidado |
|---|---|---|
| **un pronóstico** | entrenas hasta un mes, predices el siguiente, y repites | nunca usar datos del futuro. Bürkner y otros (2020), [*leave-future-out*](https://doi.org/10.1080/00949655.2020.1783262) |
| **una decisión** | «¿qué habría pasado si mostraba B?» | hace falta que antes se haya mostrado algo al azar. Li y otros (2011), [*Unbiased offline evaluation*](https://doi.org/10.1145/1935826.1935878) |
| **tu método de A/B** | lo corres con A contra A y cuentas los falsos ganadores | es la [simulación de mirar 20 veces](bayes-experimentos-no-parametrica.md#puedo-mirar-antes-de-terminar) |

### Ejemplo: ¿qué pronóstico es más confiable?

Son 120 meses de ventas. Desde el mes 36, cada modelo predice el mes siguiente usando solo el pasado, con un intervalo de 80 %. Con priori no informativa, estos intervalos coinciden con los de la predictiva bayesiana.

```r
set.seed(1)
ventas <- 100 + cumsum(rnorm(120, 0.5, 3))
prueba <- t(sapply(36:119, function(m) {
  d <- data.frame(t = 1:m, v = ventas[1:m]); real <- ventas[m + 1]
  # modelo 1: recta con todo el pasado
  r <- predict(lm(v ~ t, d), data.frame(t = m + 1), interval = "prediction", level = 0.80)
  # modelo 2: último mes más el cambio promedio
  c1 <- diff(d$v); h <- qt(0.90, m - 2) * sd(c1) * sqrt(1 + 1 / (m - 1)); p <- d$v[m] + mean(c1)
  c(abs(real - r[1]), real > r[2] & real < r[3], abs(real - p), abs(real - p) < h)
}))
colnames(prueba) <- c("error_recta", "acierto_recta", "error_ultimo", "acierto_ultimo")
round(colMeans(prueba), 2)
#>    error_recta  acierto_recta   error_ultimo acierto_ultimo
#>           3.79           0.75           2.13           0.81
```

- **Error:** la recta falla por 3,8 en promedio, y el segundo modelo, por 2,1.
- **Calibración:** el intervalo de 80 % debería acertar 8 de cada 10 veces. La recta acierta 75 %, y el segundo, 81 %.

Gana el segundo en las dos cosas.

**Un buen backtest no demuestra una causa.** Dice que predices bien mientras todo siga igual. Para saber si un cambio *provoca* algo, el experimento sigue siendo lo mejor.

## Límites de esta página

- Los ejemplos son versiones sencillas. Con datos reales, los días seguidos se parecen entre sí, y los intervalos del segundo ejemplo saldrían demasiado cortos.
- De los papers se leyó el resumen, salvo el de Fabijan, del que solo se comprobó que existe.
