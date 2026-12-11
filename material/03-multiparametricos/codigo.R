########################################
######### Modelo normal
######### Ejemplo 15
########################################

y <- c(28, 29, 24, 37, 36, 26, 29, 26, 22, 20, 25, 23, 32, 27, 33, 24,
       36, 28, 27, 32, 28, 24, 21, 32, 26, 27, 24, 29, 34, 25, 36, 30,
       28, 39, 16, 30, 28, 32, 27, 28, 23, 27, 23, 25, 36, 31, 24, 16,
       29, 21, 26, 27, 25, 40, 31, 28, 30, 26, 32, 19, 29, 22, 33, 25)

n <- length(y)
y.mean <- mean(y)
s2 <- var(y) 

windows()
hist(y, freq = FALSE)

## Pregunta 1: Intervalo de credibilidad central al 95% para la media

y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt(s2/n)

library(LaplacesDemon)
q1 <- qst(0.025, mu = y.mean, sigma = sqrt(s2/n), nu = n - 1)
q1
q2 <- qst(0.975, mu = y.mean, sigma = sqrt(s2/n), nu = n - 1)
q2

## Pregunta 2: Intervalo de credibilidad central al 95% para la varianza

library(extraDistr)
q1 <- qinvchisq(0.025, nu = n - 1, tau = s2)
q1
q2 <- qinvchisq(0.975, nu = n - 1, tau = s2)
q2

## Pregunta 3: Intervalo de credibilidad central al 95% para una nueva observacion

y.mean + c(-1, 1)*qt(0.975, df = n - 1)*sqrt((1 + 1/n)*s2)

q1 <- qst(0.025, mu = y.mean, sigma = sqrt((1 + 1/n)*s2), nu = n - 1)
q1
q2 <- qst(0.975, mu = y.mean, sigma = sqrt((1 + 1/n)*s2), nu = n - 1)
q2

########################################
######### Modelo normal
######### Ejemplo 16
########################################

n <- 20
y.mean <- 11.5
s2 <- 0.3567^2

mu.0 <- 12
k0 <- 2
v0 <- 3
sigma2.0 <- 4

mu.n <- (k0/(k0 + n))*mu.0 + (n/(k0 + n))*y.mean
kn <- k0 + n
vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + (n - 1)*s2 + (k0*n/(k0 + n))*(y.mean - mu.0)^2)/vn

mu.n
kn
vn
sigma2.n

## Pregunta 1: Intervalo de credibilidad al 95% para la media

mu.n + c(-1, 1)*qt(0.975, df = vn)* sqrt(sigma2.n/kn)

q1 <- qst(0.025, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q1
q2 <- qst(0.975, mu = mu.n, sigma = sqrt(sigma2.n/kn), nu = vn)
q2

## Pregunta 2: Intervalo de credibilidad al 95% para la varianza

q1 <- qinvchisq(0.025, nu = vn, tau = sigma2.n)
q1
q2 <- qinvchisq(0.975, nu = vn, tau = sigma2.n)
q2

## Pregunta 3: Simulacion

set.seed(200)
RNGkind(sample.kind = "Rejection")
sigma2 <- rinvchisq(1000, nu = vn, tau = sigma2.n)
mu <- rnorm(1000, mean = mu.n, sd = sqrt(sigma2/kn)) 

## Pregunta 4:

windows()
hist(mu, freq = FALSE)

########################################
######### Modelo multinomial
######### Ejemplo 17
########################################

## Pregunta 1: Parametros de la distribucion posterior

y1 <- 660
y2 <- 581
y3 <- 329
alpha.1 <- 2
alpha.2 <- 2
alpha.3 <- 2

alpha.post.1 <- alpha.1 + y1
alpha.post.2 <- alpha.2 + y2
alpha.post.3 <- alpha.3 + y3

alpha.post.1
alpha.post.2
alpha.post.3

## Pregunta 2: Simulacion de valores a partir de la distribucion posterior

library(LaplacesDemon)
RNGkind(sample.kind = "Rejection")
set.seed(300)
theta <- rdirichlet(1000, alpha = c(alpha.post.1, alpha.post.2, alpha.post.3))
head(theta)

windows()
hist(theta[, 1] - theta[, 2], freq = FALSE, xlab = "theta1 - theta2",
     main = "Histograma de theta1 - theta2")

mean(theta[, 1] - theta[, 2] > 0)
