# Plan de estudio: Estadística Bayesiana

> **Pendiente (anotado el 2026-12-14): rediseñar este plan, en conjunto y con Opus.** Es una versión básica.
>
> - Requisito: respetar los pasos del profesor, en este orden: Variable (dominio y muestra) → Dist. fundamental → F.V. → A priori → Posterior → Predictiva.
> - Punto de partida: la versión de abajo y el material de los seis capítulos.

## Ciclo de aprendizaje

1. **Tutor IA** (skill `socratic-tutor`): diagnostica y ubica los huecos.
2. **Obsidian**: entender esos temas con los apuntes.
3. **Practicar**: resolver prácticas dirigidas y exámenes sin mirar la solución.
4. **Anki**: convertir en tarjeta lo que falló.
5. Volver a evaluarse.

## Sobre el tutor

- Es la IA, no una persona. Hace preguntas, ajusta la dificultad y retoma lo fallado.
- Puede equivocarse: contrastar con las diapositivas y soluciones del profe.
- Complemento útil: alguien que haya aprobado el curso, para saber qué suele preguntar el profesor.

## Dónde voy

Paso 1 (diagnóstico). Pregunta pendiente, capítulo 1:

> Una enfermedad la tiene el 1 % de la población. Una prueba da positivo en el 95 % de los enfermos y en el 5 % de los sanos. Si una persona da positivo, ¿cuál es la probabilidad de que esté enferma? ¿Cuál es la priori, la verosimilitud y la posterior?

## Al resolver ejercicios: elegir el camino (skill `grilling`)

Antes de calcular, decir qué opción se elige y por qué; la IA lo cuestiona.

1. ¿Qué tipo de dato es? Eso define la verosimilitud.
2. ¿Qué parámetro se desconoce?
3. ¿Qué priori: conjugada, Jeffreys o mixtura?
4. ¿Qué piden: posterior, predictiva, estimación, intervalo o prueba de hipótesis?

| Datos | Parámetro | Priori conjugada |
|---|---|---|
| Éxito / fracaso (Bernoulli, binomial) | proporción | Beta |
| Conteos (Poisson) | tasa | Gamma |
| Tiempos de espera (exponencial) | tasa | Gamma |
| Normal, varianza conocida | media | Normal |
| Normal, media conocida | varianza | Gamma inversa |
| Varias categorías (multinomial) | proporciones | Dirichlet |
