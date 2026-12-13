# Regresión bayesiana: apuntes revisados

## El patrón del capítulo

### 1. Etapas de un ejercicio de regresión

> [!note] Resumen añadido en la revisión a partir de las fotos, el código R y la práctica 5.

1. **Variables:** definir en palabras $y$ y cada $x_j$, con sus unidades.
2. **Modelo:** $y_i=\beta_0+\beta_1x_{i1}+\dots+\beta_kx_{ik}+\varepsilon_i$, con $\varepsilon_i\sim N(0,\sigma^2)$ independientes.
3. **Mínimos cuadrados (OLS):** `lm(..., x = TRUE, y = TRUE)`
4. **Dist. a priori** no informativa y **simulación de la posterior:** `blinreg`
5. **Modelo estimado:** mediana de los valores simulados.
6. **Valor promedio**, $E(y\mid x)$: `blinregexpected`
7. **Predicción de una observación**, $\tilde y$: `blinregpred`
8. **Validación:** predictiva posterior y probabilidad de outlier con `bayesresiduals`.

> [!note] Semillas. El resultado solo coincide si se respeta el orden: `set.seed` antes de `blinreg`, y el segundo `set.seed` antes de `blinregpred`. Todos los números de este capítulo se volvieron a calcular en R con el paquete `LearnBayes` y los datos del curso.

## Teoría

### 2. Distribución a priori y posterior

![foto 2](fotos-revisados/01-261210-WA0023.jpg)

**Dist. a priori**

$$f(\boldsymbol\beta,\sigma^2)\propto\frac{1}{\sigma^2}$$

**Dist. posterior** $f(\boldsymbol\beta,\sigma^2\mid\underline{y})$, que se separa en dos:

Condicional:

$$\boldsymbol\beta\mid\sigma^2,\underline{y}\sim N\left(\hat{\boldsymbol\beta},\;\sigma^2V_\beta\right),\qquad\hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\underline{y},\qquad V_\beta=(X^TX)^{-1}$$

Marginal:

$$\sigma^2\mid\underline{y}\sim\chi^2\text{-inv}\left(n-k-1,\;s^2\right),\qquad s^2=\frac{(\underline{y}-X\hat{\boldsymbol\beta})^T(\underline{y}-X\hat{\boldsymbol\beta})}{n-k-1}$$

**Valores ajustados** (matriz sombrero $H$):

$$\hat{\underline{y}}=X\hat{\boldsymbol\beta}=\underbrace{X(X^TX)^{-1}X^T}_{H}\,\underline{y}$$

**Dist. predictiva posterior**

$$f(\tilde y\mid\underline{y})=\iint f(\tilde y\mid\boldsymbol\beta,\sigma^2)\,f(\boldsymbol\beta,\sigma^2\mid\underline{y})\,d\boldsymbol\beta\,d\sigma^2$$

En la práctica no se integra: se simula.

### 3. Validación del modelo

![foto 3](fotos-revisados/03-261210-WA0077.jpg)

- **Con la predictiva posterior:** para cada observación se simulan 5000 valores $\tilde y_i$ y se toman los percentiles 5 y 95. Si el $y_i$ observado cae fuera o en un extremo, es un posible outlier.
- **Con los residuales bayesianos:** la probabilidad a priori de ser outlier es $\Pr(|\varepsilon_i|>k\sigma)=2\Phi(-k)$, con $\Phi(z)=\Pr(Z\le z)$ y $Z\sim N(0,1)$. Se compara con la posterior $p_i=\Pr(|\varepsilon_i|>k\sigma\mid\underline{y})$.

## Ejercicios

### 4. Ejemplo 21: precio de departamentos

![foto 4](fotos-revisados/02-261210-WA0009.jpg)

**Variables:** $y$ = precio de un departamento (miles de dólares); $x_1$ = área construida (m²); $x_2$ = distancia al centro comercial (cientos de metros); $x_3$ = antigüedad (años). Datos `AlfaroSolano` ($n=21$).

**Mínimos cuadrados**

$$\hat y=75.7293+0.2847x_1+0.9182x_2-3.3766x_3$$

**Modelo bayesiano** (5000 simulaciones, `set.seed(500)`) ✅

$$\hat y=75.9718+0.2840x_1+0.9127x_2-3.3746x_3$$

**Precio promedio y predicción** (`set.seed(600)`) ✅

| Combinación | Área | Distancia | Antigüedad | Precio promedio | Precio de un departamento |
|---|---|---|---|---|---|
| A | 200 | 8 | 0 | 140.10 | 139.90 |
| B | 150 | 8 | 0 | 125.94 | 125.25 |
| C | 200 | 10 | 1 | 138.46 | 137.87 |
| D | 150 | 10 | 1 | 124.33 | 123.77 |

La columna del promedio sale de la posterior y la última, de la predictiva posterior.

> [!note] Validación con $k=2$, calculada en la revisión: la probabilidad a priori es $2\Phi(-2)=0.0455$. Las mayores probabilidades posteriores son las observaciones 17 (0.145), 2 (0.144) y 16 (0.097).

### 5. Práctica 5, ejercicio 1: peso de un recién nacido

![foto 5](fotos-revisados/04-260615-WA0059.jpg)

**Variables:** $y$ = peso al nacer (gramos); $x_1$ = tiempo de gestación (semanas); $x_2$ = género (0 masculino, 1 femenino).

**a. Mínimos cuadrados:** $\hat y=-1610.3+120.9x_1-163.0x_2$ ✅

**b. Modelo bayesiano** (5000 simulaciones, `set.seed(5971)`): ✅

$$\hat y=-1603.1038+120.6177x_1-165.4259x_2$$

**c. Peso promedio:** niño de 36 semanas, 2743.448 g; niña de 40 semanas, 3063.292 g. ✅

**d. Predicción de un bebé** (`set.seed(4987)`): niño de 35 semanas, 2615.231 g; niña de 39 semanas, 2942.815 g. ✅

**e.** Con $k=1.5$, la mayor probabilidad de ser outlier es la de la observación 4 ($x_1=35$, $x_2=0$, $y=2925$): $p_4=0.638$. ✅

> [!note] En una de las fotos el coeficiente de $x_2$ aparece como $-165.4251$. El valor correcto es $-165.4259$.

### 6. Práctica 5, ejercicio 2: consumo de cerveza

> [!note] No hay foto de este ejercicio; se resolvió en la revisión. La respuesta de b coincide con la que trae la práctica.

**Variables:** $y$ = consumo (litros por persona por semana); $x_1$ = precio (soles por litro); $x_2$ = ingreso mensual (soles); $x_3$ = temperatura (°F).

**a.** 8000 simulaciones, `set.seed(9302)`:

$$\hat y=0.6409370-0.3426141x_1+0.0000181x_2+0.0021453x_3$$

**b.** Precio 1.35, ingreso 3500 y temperatura 60, con `set.seed(6471)`: $\tilde y=0.3685159$ litros ✅

### 7. Práctica 5, ejercicio 3: resistencia de un cable (salió en examen)

![foto 7](fotos-revisados/05-261211-WA0016.jpg)

**Variables:** $y$ = resistencia del cable; $x_1$ = fuerza (g); $x_2$ = potencia (mW); $x_3$ = temperatura (°C); $x_4$ = tiempo (años). Datos `ResistenciaCable`.

**a.** 8000 simulaciones, `set.seed(7543)`:

$$\hat y=-37.4929370+0.2107123x_1+0.4973679x_2+0.1293623x_3+0.2559043x_4$$

**b.** $x=(32,\,70,\,200,\,18)$, con `set.seed(8291)`: $\tilde y=34.67779$

> [!note] ❌ La solución de la foto está mal: el profesor le puso 0.0 en la parte a ($-37.2775931+0.2067827x_1+\dots$) y la parte b quedó en blanco. Los valores de arriba se calcularon en R con los datos del curso.

### 8. Examen: resistencia de un adhesivo

![foto 8](fotos-revisados/06-261211-WA0009.jpg)

**Variables:** $y$ = resistencia al corte (gramos-fuerza); $x_1$ = fuerza de unión (gf); $x_2$ = potencia de curado (mW); $x_3$ = temperatura (°C); $x_4$ = envejecimiento (años).

**a.** 7000 simulaciones, `set.seed(4796)`: ✅

$$\hat y=-37.5919280+0.2077662x_1+0.4972081x_2+0.1312372x_3+0.2597371x_4$$

**b.** $x=(32,\,70,\,200,\,18)$: $\tilde y=34.76214$ ✅

> [!note] Para obtener 34.76214 hay que volver a poner `set.seed(4796)` antes de `blinregpred` (el enunciado dice “usar donde sea necesario”). Sin reiniciar la semilla sale 34.64283.

### 9. Pregunta de la misma hoja: muestra uniforme

> [!note] No es de regresión; aparece en la foto anterior. Se revisó el desarrollo y es correcto. ✅

**Dist. fundamental:** $y\mid\theta\sim U\left(\theta-\tfrac12,\;\theta+\tfrac12\right)$, así que $f(y\mid\theta)=1$ en ese intervalo.

**F.V.:** $L(\theta\mid\underline{y})=\prod_{i=1}^n I\left(\theta-\tfrac12<y_i<\theta+\tfrac12\right)$. Todas las indicadoras valen 1 solo si $\theta<y_{(1)}+\tfrac12$ y $\theta>y_{(n)}-\tfrac12$.

**Dist. a priori:** $f(\theta)\propto 1$

**Dist. posterior:**

$$\theta\mid\underline{y}\sim U\left(y_{(n)}-\tfrac12,\;y_{(1)}+\tfrac12\right)$$
