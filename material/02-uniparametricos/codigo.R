########################################
######### Modelo de Bernoulli
######### Ejemplo 6
########################################

## Pregunta 1: Distribucion posterior

alpha <- 3
beta <- 7
n <- 15
suma.y <- 9
alpha.n <- suma.y + alpha
beta.n <- n - suma.y + beta
alpha.n
beta.n

library(LearnBayes)
windows()
triplot(prior = c(alpha, beta), data = c(n, n - suma.y), where = "topleft")

## Pregunta 2: Probabilidad posterior

1 - pbeta(0.6, shape1 = alpha.n, shape2 = beta.n)

## Pregunta 3: Probabilidad predictiva posterior

library(extraDistr)
dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)

############################################
######### Distribucion normal: Caso 1
######### Ejemplo 7: Varianza conocida
############################################

## Pregunta 1: Distribucion posterior

y <- c(3.7, -6.7, 10.5, -6.1, -17.6, 2.3, -7.9, -8.9)
sigma2 <- 25
n <- length(y)
mu.0 <- 0
tau2.0 <- 100

mu.n <- (mu.0/tau2.0 + n*mean(y)/sigma2)/(1/tau2.0 + n/sigma2)
tau2.n <- 1/(1/tau2.0 + n/sigma2)
mu.n
tau2.n

## Pregunta 2: Probabilidad posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n))

## Pregunta 3: Probabilidad predictiva posterior

pnorm(0, mean = mu.n, sd = sqrt(tau2.n + sigma2))

##########################################
######### Distribucion normal: Caso 2
######### Ejemplo 8: Media conocida
##########################################

## Pregunta 1: Distribucion posterior

y <- c(499.75, 500.42, 500.20, 500.16, 500.26, 500.18, 500.06, 500.10, 500.28, 499.85,
       500.27, 499.75, 499.81, 499.95)
n <- length(y)
theta <- 500
v0 <- 4
sigma2.0 <- 0.025

vn <- v0 + n
sigma2.n <- (v0*sigma2.0 + sum((y - theta)^2))/vn
vn
sigma2.n

## Pregunta 2: Probabilidad posterior

1 - pinvchisq(0.05, nu = vn, tau = sigma2.n)

##########################################
######### Distribucion de Poisson
######### Ejemplo 9
##########################################

## Pregunta 1: Distribucion posterior

y <- c(1, 0, 2, 0, 0, 0, 1, 0, 0, 0)
n <- length(y)
alpha <- 2
beta <- 1

alpha.n <- alpha + sum(y)
beta.n <- beta + n
alpha.n
beta.n

## Pregunta 2: Probabilidad posterior

pgamma(1, shape = alpha.n, rate = beta.n)

## Pregunta 3: Probabilidad predictiva posterior

pnbinom(2, size = alpha.n, prob = beta.n/(1 + beta.n))

##########################################
######### Distribucion exponencial
######### Ejemplo 10
##########################################

## Pregunta 1: Distribucion posterior

y <- c(0.052, 0.105, 0.234, 0.031, 0.061, 0.243, 0.118, 0.173, 0.042, 0.007)
n <- length(y)
alpha <- 45
beta <- 5

alpha.n <- alpha + n
beta.n <- beta + sum(y)
alpha.n
beta.n

## Pregunta 2: Probabilidad posterior

pgamma(10, shape = alpha.n, rate = beta.n)

##########################################
######### Distribucion no informativa
######### Ejemplo 11
##########################################

## Pregunta 2: Distribucion posterior

n <- 15
sum.y <- 9
alpha <- 1/2
beta <- 1/2

alpha.n <- sum.y + alpha
beta.n <- n - sum.y + beta
alpha.n
beta.n

windows()
triplot(prior = c(alpha, beta), data = c(n, n - sum.y))

## Pregunta 3: Probabilidad predictiva posterior

dbbinom(2, size = 5, alpha = alpha.n, beta = beta.n)

############################################
######### Mixtura de distribuciones a priori
######### Ejemplo 12
############################################

## Pregunta 1: Distribucion posterior

priori.1 <- c(6, 14)
priori.2 <- c(7, 3)
beta.priori <- rbind(priori.1, priori.2)
beta.priori

beta.post <- binomial.beta.mix(probs = c(1, 3), betapar = beta.priori,
                               data = c(4, 6))
beta.post$probs
beta.post$betapar

## Pregunta 2: Probabilidad posterior

p1 <- pbeta(0.7, shape1 = 10, shape2 = 20) - pbeta(0.3, shape1 = 10, shape2 = 20)
p2 <- pbeta(0.7, shape1 = 11, shape2 = 9) - pbeta(0.3, shape1 = 11, shape2 = 9)
p <- c(p1, p2)
p

beta.post$probs%*%p

# Graficos

theta <- seq(0, 1, by = 0.01)
densidad.mix.priori <- 0.25*dbeta(theta, 6, 14) + 0.75*dbeta(theta, 7, 3)
plot(theta, densidad.mix.priori, type = "l", col = "red")
densidad.mix.post <- 0.4719616*dbeta(theta, 10, 20) + 0.5280384*dbeta(theta, 11, 9)
plot(theta, densidad.mix.post, type = "l", col = "blue")

## Otras funciones importantes

library(LaplacesDemon)
pst(q = , mu = , sigma = , nu = )

library(extraDistr)
ppareto(q = , a = , b = )
pbetapr(q, shape1 = , shape2 = )

pf(q = , df1 = , df2 = )

