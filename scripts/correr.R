# función del tema JAGS («Una función para no repetir»); los ejercicios la cargan desde aquí
library(rjags)
correr <- function(modelo, datos, ver, inicios = NULL, N = 10000){
  ini <- lapply(1:4, function(c) c(if (!is.null(inicios)) inicios(c),
           list(.RNG.name = "base::Mersenne-Twister", .RNG.seed = 500 + c)))
  m <- jags.model(textConnection(modelo), data = datos, inits = ini, n.chains = 4, quiet = TRUE)
  update(m, 1000, progress.bar = "none")
  sim <- coda.samples(m, ver, n.iter = N, progress.bar = "none")
  x <- as.matrix(sim)
  tabla <- cbind(media = colMeans(x), t(apply(x, 2, quantile, c(0.025, 0.5, 0.975))),
                 Rhat = gelman.diag(sim, multivariate = FALSE)$psrf[, 1], ESS = effectiveSize(sim))
  list(sim = sim, x = x, tabla = tabla)
}
