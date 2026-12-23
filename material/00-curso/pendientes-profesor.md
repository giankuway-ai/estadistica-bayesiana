# Pendiente: consultar con el profesor

Puntos donde su material no cuadra con el recálculo. En cada solución está el aviso. Al tener respuesta, marcar la casilla y anotarla debajo.

## Por preguntar

- [ ] **Capítulo 2, examen (Lévy), c.** ¿Se pedía $\Pr(\sigma>2\mid y=5)=0.4349$? Con $\sigma\ge2$ la respuesta es 1.
- [ ] **Capítulo 4, práctica, pregunta 4.** G(2, 0.009) usa θ como tasa: θ grande significa pocos linfocitos, pero θ > 400 se llama «inicial». ¿Están invertidas las etapas?
- [ ] **Capítulo 4, práctica, pregunta 5b.** 77.8 es la pérdida esperada posterior de la muestra observada; promediando sobre todas las muestras (diapositiva 4) sale 18.75. ¿Cuál espera en el examen?
- [ ] **Capítulo 4, práctica, pregunta 7.** La priori continua suma 0.01 y no 0.1. ¿Es 300000 en ambos lugares (riesgo −82 550) o 30000 (riesgo −21 330)? Al pie de la letra (300000 y 30000) sale −18 333, pero la priori no suma 1.
- [ ] **Capítulo 4, práctica, pregunta 15d.** Las hipótesis dejan fuera θ > 4, con probabilidad posterior 0.567. ¿Es a propósito?
- [ ] **Capítulo 4, práctica, pregunta 17.** Dice media 4 cm, pero son los datos de la pregunta 7 de la práctica 2 (media 5). Con 4 se elige 0.8 < σ < 1.1; con 5, σ ≤ 0.8. ¿Qué media vale?
- [ ] **Capítulo 5, diapositiva 7.** Escribe $\sqrt{1-h_{ii}}$; la deducción y `bayesresiduals` usan $\sqrt{h_{ii}}$. En la pregunta 4c la media pasa de 0.0485 a 0.1345. ¿Cuál vale? A favor de $h_{ii}$: dado σ y los datos, $\epsilon_i\sim N(\hat\epsilon_i,\sigma^2h_{ii})$.
- [ ] **Capítulo 5, práctica, pregunta 4b.** ¿La norma $\mathcal L_1$ se calcula con las medianas de los coeficientes (27.64251) o en cada simulación, tomando luego la mediana (27.69426)?
- [ ] **Capítulo 5, práctica, pregunta 4c.** ¿«Media de los residuales» es el promedio de las probabilidades $p_i$ con $k=2$ (0.04846)?
- [ ] **Capítulo 6, práctica, pregunta 9.** La densidad no integra 1; con $y^2$ en el exponente sí. ¿Era $y^2$? La posterior pasaría a GI(5.5, 22.25). A favor de $y^2$: es la misma densidad y los mismos datos de la pregunta 15 de la práctica 4, que sí lleva $y^2$ y da GI(5.5, 22.2514).
- [ ] **Capítulo 6, práctica, pregunta 9c.** 3988 y 0.4326076 salen con la posterior del Ejemplo 23 y m = 2; con la de esta pregunta y m = 12 salen 666 y 0.9124. ¿Se corrige?

## Resueltas sin preguntar

Recalculadas en R desde el enunciado: sus propias respuestas o la definición aclaran la duda. Las erratas igual conviene avisarlas.

- [x] **Capítulo 1, práctica, pregunta 5b.** La hoja da 0.6424; con la logística (locación θ, escala 2) sale 0.5464. El 0.6424 sale si se omite el cuadrado del denominador. ¿Se corrige a 0.5464?
  → **Resuelta:** errata comprobada: 0.6424 solo sale omitiendo el cuadrado; vale 0.5464.
- [x] **Capítulo 1, práctica, pregunta 7.** El enunciado llama a α «parámetro de locación» de la Weibull; se resolvió como forma, con escala 2: $\Pr(3\le\alpha\le6\mid y=1)=0.7754$. ¿Es lo que se pide?
  → **Resuelta:** es un nombre mal puesto: la Weibull no tiene locación α; es la forma. Vale 0.7754.
- [x] **Capítulo 2, práctica, pregunta 1.** No dice qué significa el 1. ¿Es 1 = defectuoso? Así sale BE(14, 10).
  → **Resuelta:** 1 = defectuoso: con eso salen BE(14, 10) y su 0.4437373.
- [x] **Capítulo 2, práctica, pregunta 5a.** La hoja da $\mu_{12}=-0.05829174$; el cálculo da $-0.005829174$. ¿Falta un cero?
  → **Resuelta:** errata: su propia respuesta de (b), 0.2881518, solo sale con −0.005829174.
- [x] **Capítulo 2, práctica, pregunta 22.** Pide el EMV «para μ», pero el parámetro es θ. ¿Es el mismo?
  → **Resuelta:** errata de símbolo: el único parámetro desconocido es θ.
- [x] **Capítulo 2, práctica, pregunta 27c.** Pide «cinco semanas», pero θ es por día y 0.754865 sale con 5 días. ¿Son cinco días?
  → **Resuelta:** son cinco días: 0.754865; con 35 días la probabilidad es 1.
- [x] **Capítulo 2, práctica, pregunta 30b.** La hoja da 0.3975602; sin redondear los parámetros sale 0.3975618. ¿Se aceptan ambas?
  → **Resuelta:** solo es redondeo (difieren en la sexta cifra).
- [x] **Capítulo 3, práctica, pregunta 11.** Da 29474 animales genotipados, pero las respuestas salen con los 3591 portadores. ¿$\theta_j$ es la proporción entre portadores?
  → **Resuelta:** es entre portadores: su 0.7136314 solo sale así; con 29474 da 0.
- [x] **Capítulo 3, práctica, pregunta 14a.** La respuesta dice $\mathcal{GI}(\alpha^*/2,\beta^*/2)$, pero se pide una gamma y la deducción da $\mathcal G(\alpha^*/2,\beta^*/2)$. ¿Es una errata?
  → **Resuelta:** errata: el enunciado pide una gamma y la deducción la da.
- [x] **Capítulo 3, práctica, pregunta 16.** El producto va hasta $n$, pero hay $p$ parámetros. ¿Es hasta $p$?
  → **Resuelta:** errata: hay un factor por parámetro, así que es hasta $p$.
- [x] **Capítulo 4, práctica, pregunta 12c.** Pide la probabilidad posterior de cada hipótesis (0.106 y 0.894), pero la respuesta da 1.0, 8.43 y 8.43.
  → **Resuelta:** sus tres valores son odds a priori, odds posterior y factor de Bayes; las probabilidades son 0.106 y 0.894.
- [x] **Capítulo 4, práctica, pregunta 13.** Con 10 tiempos positivos de media 5.25 la desviación no pasa de 16.6. ¿44.95 es la varianza? No afecta el resultado.
  → **Resuelta:** la desviación 44.95 es imposible, pero no se usa en ningún inciso.
- [x] **Capítulo 4, práctica, pregunta 21b.** ¿«4 horas» son 4 miles de horas? Al pie de la letra la decisión cambia.
  → **Resuelta:** son miles de horas, como dice el enunciado; con 4 horas la probabilidad es 0 antes y después de los datos.
- [x] **Capítulo 6, práctica, preguntas 1 y 2.** Ambas usan UD(N), pero en la 1 es 1/N y en la 2 es 1/(N+1). ¿Se puede aclarar?
  → **Resuelta:** no hay contradicción: los teleféricos van de 1 a N (N valores) y los errores de 0 a N (N + 1). Las respuestas salen así.
- [x] **Capítulo 6, práctica, pregunta 3c.** La hoja da 2 para la pérdida 0-1, pero f(3) > f(2). ¿La moda es 3?
  → **Resuelta:** errata comprobada: f(3) = 0.298 y f(2) = 0.165; la moda es 3.
- [x] **Capítulo 6, práctica, pregunta 5.** Dice «escala 0.5», pero las respuestas salen usando 0.5 como tasa. ¿Era tasa?
  → **Resuelta:** es tasa: la constante 74.2627 y las estimaciones solo salen así.
- [x] **Capítulo 6, práctica, pregunta 5c.** El límite inferior dice 0.942254; el cálculo da 0.494235. ¿Error de tipeo?
  → **Resuelta:** errata: el límite inferior es 0.494235 (0.942 no deja 2.5 % a la izquierda).
