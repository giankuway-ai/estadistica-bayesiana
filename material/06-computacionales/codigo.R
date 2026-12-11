########################################
######### Distribuciones no conjugadas 
######### Ejemplo 22
########################################

#### Pregunta 1

suma <- 0
for (n in 5:50){
  p <- (factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(suma)
}

k <- 1/14.92992
k

#### Pregunta 2

E <- 0
for (n in 5:50){
  p <- n*k*(factorial(n)/factorial(n - 5))*(0.375^n)
  E <- E + p
  print(E)
} 

E.2 <- 0
for (n in 5:50){
  p <- (n^2)*k*(factorial(n)/factorial(n - 5))*(0.375^n)
  E.2 <- E.2 + p
  print(E.2)
} 

E.2 - E^2

#### Pregunta 3

suma <- 0
for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  suma <- suma + p
  print(n)
  print(suma)
}

for (n in 5:50){
  p <- k*(factorial(n)/factorial(n - 5))*(0.375^n)
  print(n)
  print(p)
}

########################################
######### Distribuciones no conjugadas 
######### Ejemplo 23
########################################

#### Pregunta 1

y <- c(1.61, 3.72, 2.00, 1.53, 0.43)
n <- length(y)
suma.y <- sum(y)

f <- function(theta){
  (theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(theta) {
  k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

windows()
curve(posterior, from = 0, to = 2, xname = 'theta', ylab = 'Distribucion posterior')

#### Pregunta 2

esperado <- function(theta){
  theta*k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

E <- integrate(esperado, lower = 0, upper = Inf)$value
E

esperado.2 <- function(theta){
  (theta^2)*k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
}

E.2 <- integrate(esperado.2, lower = 0, upper = Inf)$value
E.2

E.2 - E^2

#### Pregunta 3

cuantiles <- function(theta, q){
  integrate(posterior, lower = 0, upper = theta)$value - q
}

uniroot(cuantiles, interval = c(0.4, 1.0), q = 0.5, tol = 1e-10)$root

optimize(posterior, interval = c(0,4, 0.6), maximum = TRUE, tol = 1e-10)
abline(v = 0.4957732, col = 'red')

#### Pregunta 4

uniroot(cuantiles, interval = c(0, 0.5), q = 0.04)$root
uniroot(cuantiles, interval = c(1, 1.5), q = 0.96)$root

#### Pregunta 5

a <- seq(from = 0, to = 2, by = 0.001)
rho <- rep(0, length(a))
for (i in 1:length(a)){
  integrand <- function(theta) {
    (((theta - a[i])^2)/theta)*k*(theta^n)*exp(-theta*suma.y)/(1 + theta^2)
  }
  rho[i] <- integrate(integrand, lower = 0, upper = 2)$value
}

plot(a, rho, type = 'l')

which.min(rho)
a[which.min(rho)]

########################################
######### Método de MonteCarlo 
######### Ejemplo 24
########################################

## Distribución posterior

n <- 16
y <- 7
alpha <- 2
beta <- 4

alpha.n <- y + alpha
beta.n <- n - y + beta
alpha.n
beta.n

## Simulación a partir de la distribución posterior

RNGkind(sample.kind = "Rejection")
set.seed(500)
theta <- rbeta(1000, shape1 = alpha.n, shape2 = beta.n) 
h <- mean(log(theta)) 
h 

ee.h <- sqrt(var(log(theta))/1000)
ee.h

## Histograma para los valores simulados de log(theta)

windows()
hist(log(theta), freq = FALSE)

########################################
######### Métodos de muestreo 
######### Ejemplo 23
########################################

## Pregunta 1

f <- function(x){
  (x^3)*exp(-5*x - (x^2)/8)
}

integrate(f, lower = 0, upper = Inf)$value

k <- 1/integrate(f, lower = 0, upper = Inf)$value
k

posterior <- function(x){
  114.5456*(x^3)*exp(-5*x - (x^2)/8)
}

windows()
curve(posterior, from = 0, to = 3)

## Pregunta 2

m <- 1
curve(m*dgamma(x, shape = 2, scale = 0.5), from = 0, to = 3,
      add = TRUE, col = "blue")

m <- 2
curve(m*dgamma(x, shape = 2, scale = 0.5), from = 0, to = 3,
      add = TRUE, col = "red")

RNGkind(sample.kind = "Rejection")
set.seed(4572)
theta <- rgamma(5000, shape = 2, scale = 0.5)
aceptacion <- c()
for (i in 1:5000){
  R <- posterior(theta[i])/(m*dgamma(theta[i], shape = 2, scale = 0.5))
  u <- runif(1, min = 0, max = 1)
  ifelse (u < R, aceptacion[i] <- 1, aceptacion[i] <- 0)
}

muestra <- data.frame(theta, aceptacion)
head(muestra)
muestra.si <- subset(muestra[, 1], aceptacion == 1)
length(muestra.si)

hist(muestra.si, freq = FALSE)
curve(posterior, from = 0, to = 3, add = TRUE, col = "blue")
