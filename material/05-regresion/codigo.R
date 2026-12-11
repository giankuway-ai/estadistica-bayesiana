
########################################
######### Regresion Bayesiana 
######### Ejemplo 21
########################################

## Pregunta 1: Distribucion posterior

modelo <- lm(Precio ~ Area + Distancia + Antiguedad, x = TRUE, y = TRUE, data = AlfaroSolano)
modelo

## Pregunta 2: Simulacion del vector de coeficientes de regresion

RNGkind(sample.kind = "Rejection")
set.seed(500)
library(LearnBayes)
theta <- blinreg(modelo$y, modelo$x, 5000)
attributes(theta)
head(theta$beta)
head(theta$sigma)
windows()
par(mfrow = c(2, 2))
hist(theta$beta[,2], main = "Area", xlab = expression(beta[1]), freq = FALSE)
hist(theta$beta[,3], main = "Distancia", xlab = expression(beta[2]), freq = FALSE)
hist(theta$beta[,4], main = "Antiguedad", xlab = expression(beta[3]), freq = FALSE)
hist(theta$sigma^2, main = "Varianza", xlab = expression(sigma^2), freq = FALSE)

## Pregunta 3: Estimacion de los coeficientes de regresion

apply(theta$beta, 2, median)

## Pregunta 4: Estimacion del precio promedio de los departamentos a partir de la distribucion posterior

xA <- c(1, 200, 8, 0)
xB <- c(1, 150, 8, 0)
xC <- c(1, 200, 10, 1)
xD <- c(1, 150, 10, 1)
X <- rbind(xA, xB, xC, xD)
media.precio <- blinregexpected(X, theta)
dim(media.precio)
head(media.precio)
par(mfrow = c(2, 2))
hist(media.precio[,1], main = "xA", xlab = "Precio promedio", freq = FALSE)
hist(media.precio[,2], main = "xB", xlab = "Precio promedio", freq = FALSE)
hist(media.precio[,3], main = "xC", xlab = "Precio promedio", freq = FALSE)
hist(media.precio[,4], main = "xD", xlab = "Precio promedio", freq = FALSE)

# Estimacion puntual

apply(media.precio, 2, median)

## Pregunta 5: Simulacion del precio de los departamentos a partir de la distribucion predictiva posterior

set.seed(600)
pred.precio <- blinregpred(X, theta)
dim(pred.precio)
head(pred.precio)
par(mfrow = c(2, 2))
hist(pred.precio[,1], main = "xA",xlab = "Precio", freq = FALSE)
hist(pred.precio[,2], main = "xB",xlab = "Precio", freq = FALSE)
hist(pred.precio[,3], main = "xC",xlab = "Precio", freq = FALSE)
hist(pred.precio[,4], main = "xD",xlab = "Precio", freq = FALSE)

## Pregunta 6: Estimacion del precio de los departamentos

apply(pred.precio, 2, median)

## Pregunta 7: Validacion del modelo

# Distribucion predictiva posterior

set.seed(700)
pred.precio.X <- blinregpred(modelo$x, theta)
dim(pred.precio.X)
cuantil.pred.precio.X <- apply(pred.precio.X, 2, quantile, c(0.05, 0.95))

# Probabilidades posteriores

prob.outlier <- bayesresiduals(modelo, theta, k = 2)

### Graficos

par(mfrow = c(2, 2))
obsv <- 1:length(AlfaroSolano$Precio)
matplot(rbind(obsv,obsv), cuantil.pred.precio.X, type = "l", lty = 1, col = 1,
        xlab = "Observaciones",ylab = "Precio")
points(obsv, AlfaroSolano$Precio, pch = 19, col = "blue")
plot(AlfaroSolano$Area, prob.outlier)
text(AlfaroSolano$Area, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Distancia, prob.outlier)
text(AlfaroSolano$Distancia, prob.outlier, labels = 1:21, pos = 1)
plot(AlfaroSolano$Antiguedad, prob.outlier)
text(AlfaroSolano$Antiguedad, prob.outlier, labels = 1:21, pos = 1)
