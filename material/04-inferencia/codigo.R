
########################################
######### Estimacion e Intervalos 
######### Ejemplo 20
########################################

## Distribucion posterior

y <- c(0, 2, 0, 0, 0, 1, 0, 0, 0, 1)
sum(y)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

## Funcion perdida cuadratica

theta.est.1 <- alpha.n/beta.n
theta.est.1

## Funcion perdida valor absoluto

theta.est.2 <- qgamma(0.5, shape = alpha.n, rate = beta.n)
theta.est.2

## Funcion perdida 0-1

theta.est.3 <- (alpha.n - 1)/beta.n
theta.est.3

########################################
######### Intervalos 
######### Ejemplo 20
########################################


## Intervalo de credibilidad central posterior al 98% para el parametro

q1 <- qgamma(0.01, shape = alpha.n, rate = beta.n)
q1
q2 <- qgamma(0.99, shape = alpha.n, rate = beta.n)
q2

## Intervalo de maxima densidad posterior al 98% para el parametro

library(TeachingDemos)
hpd(qgamma, shape = alpha.n, rate = beta.n, conf = 0.98)

## Graficos de los intervalos de credibilidad

library(fastGraph)
windows()
shadeDist(c(0.1622986, 1.19168), "dgamma", parm1 = alpha.n, parm2 = beta.n,
          lower.tail = FALSE, col = c("black", "lightblue"))

shadeDist(c(0.1262341, 1.1174434), "dgamma", parm1 = alpha.n, parm2 = beta.n,
          lower.tail = FALSE, col = c("black", "lightblue"))

########################################
######### Pruebas de hipotesis 
######### Ejemplo 20
########################################

## Odds a priori

pi.1 <- pgamma(1, shape = alpha, rate = beta)
pi.1
pi.0 <- 1 - pi.1
pi.0
odds.priori <- pi.1/pi.0
odds.priori

## Odds posterior

alpha.1 <- pgamma(1, shape = alpha.n, rate = beta.n)
alpha.1
alpha.0 <- 1 - alpha.1
alpha.0
odds.posterior <- alpha.1/alpha.0
odds.posterior

## Factor de Bayes

B <- odds.posterior/odds.priori
B

########################################
######### Adicionales 
######### Integrales
########################################

integrand <- function(theta) {theta*exp(-0.5*theta^2)}
integrate(integrand, lower = 2, upper = Inf)
