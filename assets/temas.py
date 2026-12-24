"""Temas más allá del sílabo, por capítulo del curso que continúan. De aquí salen el mapa (mapa.py) y las tablas de mas-alla-del-silabo.md.

Tema: (nombre, rótulo en dos líneas, qué responde, referencias, capítulo del material extra con ejercicios o 0, 1 si suele necesitar MCMC)
Referencia: (libro, 'cap. 5' o apartado '5.6', página impresa o None). La primera es por donde empezar.
"""
LIBROS = {  # clave: (autor corto, capítulos del libro)
    'K': ('Kruschke', 25), 'G': ('Gelman', 23), 'L': ('Lee', 10), 'C': ('Christensen', 15), 'S': ('Lesaffre', 17), 'N': ('Ntzoufras', 11),
    'Y': ('Lynch', 11), 'B': ('Barber', 28), 'J': ('Berger', 8), 'R': ('Correa', 13), 'M': ('Migon', 8), 'A': ('Casella', None)}

# capítulos que no abren un tema nuevo: ya los cubre el curso, o son introducción, apoyo o cierre
CURSO = {'K': [1, 2, 3, 4, 5, 6, 15], 'G': [1, 2, 3, 10, 14], 'L': [1, 2, 3, 4, 5, 6], 'C': [1, 2, 3, 4, 5, 6, 7, 9], 'S': [1, 2, 3, 4, 5, 17],
         'N': [1, 5], 'Y': [1, 2, 3, 7, 11], 'B': [1, 8], 'J': [1, 4], 'R': [1, 2, 3, 4, 6, 7, 8, 12], 'M': [1, 2, 4, 6, 7]}

# (color, capítulo del curso, qué se vio ahí, ramas); rama: (nombre, al terminar puedes, proyecto o vacío, temas).
# Los dos últimos bloques no son capítulos: machine learning, y lo que pide varios de los anteriores.
CAPITULOS = [
 ('#fb923c', '1. Introducción', 'teorema de Bayes y predictiva', [
  ('Fundamentos', 'justificar por qué el método funciona y cuándo dejar de tomar datos',
   '', [
   ('Intercambiabilidad', 'Intercam-|biabilidad', '¿Por qué puedo tratar los datos como iid dado θ?', [('S', '3.5', 58), ('M', '2.4', 37), ('G', '5.2', 104)], 0, 0),
   ('Principio de verosimilitud y reglas de parada', 'Reglas de|parada', '¿Importa por qué dejé de tomar datos?', [('L', '7.1', None), ('J', '1.6', 27), ('K', 'cap. 11', 297)], 4, 0)]),
  ('Diagnosticar', 'decir qué tan buena es una prueba',
   'estimar la sensibilidad de una prueba sin una referencia perfecta y ver cuánto cambia con la prevalencia', [
   ('Pruebas diagnósticas', 'Pruebas|diagnósticas', '¿Qué tan buena es una prueba?', [('C', 'cap. 14', 365), ('S', '13.2', 382)], 0, 0)]),
  ('Muchas variables conectadas', 'razonar con muchas variables a la vez',
   'construir una red bayesiana de cinco variables y usarla para responder preguntas', [
   ('Redes bayesianas', 'Redes|bayesianas', '¿Cómo aplico Bayes con diez variables conectadas?', [('B', 'cap. 3', 37), ('B', 'cap. 2', 29)], 0, 0),
   ('Calcular en una red', 'Calcular en|una red', '¿Cómo se hace la cuenta sin sumar todo?', [('B', 'cap. 5', 83), ('B', 'cap. 4', 65), ('B', 'cap. 6', 107)], 0, 0),
   ('Aprender la red de los datos', 'Aprender|la red', '¿Quién está conectado con quién?', [('B', 'cap. 9', 203)], 0, 0),
   ('Causas con una red', 'Causas|con una red', '¿Qué pasa si intervengo, en vez de solo mirar?', [('B', '3.4', 53), ('G', '8.6', 220)], 0, 0)])]),
 ('#facc15', '2. Un parámetro', 'conjugadas, Jeffreys y mixturas de prioris', [
  ('Elegir la priori', 'defender una priori ante alguien que no está de acuerdo',
   'preguntar a tres personas lo que creen de una proporción, convertirlo en tres betas y ver cuántos datos hacen falta para que coincidan', [
   ('Elicitar prioris', 'Elicitar|prioris', '¿Cómo convierto lo que sabe un experto en una distribución?', [('S', '5.5', 121), ('J', 'cap. 3', 74), ('M', '3.1', 65)], 0, 0),
   ('Prioris de referencia y poco informativas', 'Prioris de|referencia', '¿Qué uso cuando sé poco, además de Jeffreys?', [('G', '2.9', 55), ('M', '3.4', 80), ('L', '3.11', None)], 0, 0),
   ('Sensibilidad y robustez', 'Sensibilidad|a la priori', '¿Cambia mi conclusión si cambio la priori?', [('R', 'cap. 5', 51), ('J', '4.7', 195)], 0, 0)]),
  ('Tiempos y censura', 'analizar tiempos aunque algunos casos no hayan terminado',
   '', [
   ('Censura y truncamiento', 'Censura y|truncamiento', '¿Y si solo sé que el valor es mayor que un límite?', [('G', '8.7', 224), ('K', '25.4', 732)], 2, 0),
   ('Supervivencia', 'Super-|vivencia', '¿Cuánto tarda en ocurrir algo, si algunos casos no terminaron?', [('C', 'cap. 12', 301), ('S', 'cap. 14', 390)], 0, 0)])]),
 ('#4ade80', '3. Varios parámetros', 'normal con media y varianza, multinomial', [
  ('Varios grupos a la vez', 'comparar muchos grupos aunque algunos tengan pocos datos',
   'estimar la tasa de cada distrito o tienda con un modelo jerárquico y ver cuáles se mueven más hacia el promedio', [
   ('Comparar grupos (ANOVA)', 'Comparar grupos|(ANOVA)', '¿Qué grupos difieren y cuánto?', [('L', '6.5', None), ('K', 'cap. 19', 553), ('K', 'cap. 20', 583), ('N', '5.4', 167), ('N', 'cap. 6', 189), ('C', '9.5', 243)], 5, 0),
   ('Encoger hacia el promedio (Stein)', 'Encoger al|promedio', '¿Por qué estimar cada grupo por separado es peor?', [('L', '8.3', None), ('K', '9.3', 245)], 6, 0),
   ('Bayes empírico', 'Bayes|empírico', '¿Puedo sacar la priori de los mismos datos?', [('M', '4.4', 119), ('J', '4.5', 167), ('S', '9.3', 238), ('L', '7.8', None)], 0, 0),
   ('El modelo jerárquico', 'Modelo|jerárquico', '¿Cómo aprenden unos grupos de otros?', [('K', 'cap. 9', 221), ('G', 'cap. 5', 101), ('L', 'cap. 8', None), ('S', 'cap. 9', 227), ('N', 'cap. 9', 305), ('J', '4.6', 180)], 6, 1),
   ('Metaanálisis', 'Meta-|análisis', '¿Cómo junto varios estudios del mismo tema?', [('G', '5.6', 124)], 0, 1)]),
  ('Datos incompletos', 'completar los datos que faltan sin inventar información',
   'borrar a propósito el 20 % de una base, completarla de dos formas y comparar con la verdadera', [
   ('Datos faltantes', 'Datos|faltantes', '¿Cómo uso filas incompletas?', [('G', 'cap. 18', 449), ('Y', '7.4', 182), ('S', '15.3', 420), ('C', '10.5', 285)], 0, 1)])]),
 ('#f87171', '4. Inferencia', 'decisión, estimación, intervalos e hipótesis', [
  ('Decidir mejor', 'elegir la mejor acción y saber cuánto vale medir más',
   '', [
   ('Utilidad y valor de la información', 'Utilidad e|información', '¿Vale la pena medir más antes de decidir?', [('G', 'cap. 9', 237), ('J', 'cap. 2', 46), ('B', 'cap. 7', 131)], 4, 0),
   ('Decisiones en cadena', 'Decisiones|en cadena', '¿Qué hago hoy si mañana vuelvo a decidir?', [('G', '9.3', 245), ('B', '7.5', 143)], 0, 0),
   ('Decidir en grupo', 'Decidir|en grupo', '¿Cómo junto opiniones de varios expertos?', [('J', '4.11', 271)], 0, 0),
   ('Minimax y admisibilidad', 'Minimax y|admisibilidad', '¿Qué reglas de decisión nunca conviene usar?', [('J', 'cap. 5', 308), ('J', '4.8', 253), ('J', 'cap. 6', 388), ('J', 'cap. 8', 521)], 0, 0)]),
  ('Hipótesis y modelos', 'comparar explicaciones sin depender de un valor p',
   '', [
   ('Hipótesis sin valor p', 'Hipótesis|sin valor p', '¿La diferencia es tan chica que da igual?', [('K', 'cap. 12', 335), ('K', 'cap. 11', 297)], 0, 0),
   ('Factor de Bayes a fondo', 'Factor de Bayes|a fondo', '¿Por qué depende tanto de la priori, y cómo se calcula?', [('K', 'cap. 10', 265), ('N', 'cap. 11', 389), ('C', '4.8', 74), ('B', 'cap. 12', 279)], 4, 0),
   ('Promediar modelos', 'Promediar|modelos', '¿Y si no elijo uno, sino que los combino?', [('K', '10.4', 289), ('S', '11.11', 357)], 0, 0)]),
  ('Diseño de experimentos y pruebas A/B', 'diseñar un experimento, decir cuántos datos pedir y cuándo parar',
   'simular una prueba A/B que se detiene por precisión y medir cuántas veces se equivoca', [
   ('Cómo se recogieron los datos', 'Encuestas y|experimentos', '¿Qué cambia si es una encuesta o un experimento?', [('G', 'cap. 8', 197)], 0, 0),
   ('Experimento al azar y prueba A/B', 'Prueba A/B|al azar', '¿La versión B es mejor que la A, y por cuánto?', [('K', '16.3', 468), ('G', '8.4', 214)], 0, 0),
   ('Tamaño de muestra', 'Tamaño de|muestra', '¿Cuántos datos necesito para la precisión que quiero?', [('K', 'cap. 13', 359), ('C', '5.4', 136), ('J', '7.2', 435)], 0, 0),
   ('Pruebas secuenciales', 'Pruebas|secuenciales', '¿Puedo ir mirando los datos y parar antes?', [('K', '13.3', 383), ('J', 'cap. 7', 432)], 0, 0),
   ('Bloques y cuadrado latino', 'Bloques y|cuadr. latino', '¿Cómo quito la variación que no me interesa?', [('G', '8.4', 216)], 0, 0),
   ('Diseños factoriales', 'Diseños|factoriales', '¿El efecto de un factor depende del otro?', [('K', 'cap. 20', 583)], 0, 1),
   ('Parcelas divididas', 'Parcelas|divididas', '¿Y si un factor solo se puede cambiar en grupos grandes?', [('K', '20.5.2', 610), ('G', '15.7', 398)], 0, 1),
   ('Diseño cruzado', 'Diseño|cruzado', '¿Y si cada persona prueba los dos tratamientos?', [('N', '9.3.1', 321)], 0, 1)])]),
 ('#c084fc', '5. Regresión', 'regresión lineal y validación del modelo', [
  ('Otro tipo de respuesta', 'modelar una respuesta sí/no, un conteo, un orden o una categoría',
   'predecir una respuesta sí/no con datos públicos y explicar cada coeficiente en probabilidades', [
   ('Varias respuestas a la vez', 'Varias|respuestas', '¿Y si predigo dos cosas que están relacionadas?', [('Y', 'cap. 10', 271), ('C', '10.3', 278), ('G', '3.6', 72)], 0, 0),
   ('Dosis y respuesta', 'Dosis y|respuesta', '¿Qué dosis afecta a la mitad?', [('G', '3.7', 74), ('S', 'cap. 12', 365), ('N', '6.3', 203)], 6, 0),
   ('Logística y probit', 'Logística|y probit', '¿Y si la respuesta es sí o no?', [('K', 'cap. 21', 621), ('C', 'cap. 8', 181), ('G', 'cap. 16', 405), ('Y', 'cap. 8', 193), ('R', 'cap. 13', 183)], 6, 1),
   ('Poisson y conteos con demasiada variación', 'Poisson y|conteos', '¿Y si cuento eventos y varían más de lo esperado?', [('C', 'cap. 11', 287), ('K', 'cap. 24', 703), ('N', 'cap. 7', 229), ('N', 'cap. 8', 275)], 3, 1),
   ('Categorías y órdenes', 'Categorías|y órdenes', '¿Y si la respuesta es una categoría o una escala de satisfacción?', [('K', 'cap. 23', 671), ('K', 'cap. 22', 649), ('Y', '8.2', 217), ('G', '16.6', 423)], 0, 1)]),
  ('Datos difíciles y causas', 'usar mediciones imperfectas y decir qué no se puede concluir',
   '', [
   ('Estudios observacionales y causas', 'Causalidad', '¿Cuándo puedo decir que algo causa otra cosa?', [('G', '8.6', 220), ('G', '14.3', 358), ('B', '3.4', 53)], 0, 0),
   ('Error de medición', 'Error de|medición', '¿Y si la variable X también se midió mal?', [('S', 'cap. 13', 375)], 5, 1),
   ('Regresión de supervivencia', 'Regresión de|supervivencia', '¿Qué acelera o retrasa el evento?', [('C', 'cap. 13', 325)], 0, 1)]),
  ('Revisar y elegir el modelo', 'decir si un modelo sirve y por qué lo prefieres a otro',
   'ajustar tres regresiones a los mismos datos, revisar qué falla en cada una y elegir con dos criterios distintos', [
   ('Revisión predictiva', 'Revisión|predictiva', '¿El modelo produce datos como los reales?', [('G', 'cap. 6', 141), ('N', 'cap. 10', 341), ('S', '10.3', 288), ('R', 'cap. 11', 151)], 0, 0),
   ('DIC, WAIC y validación cruzada', 'WAIC y valid.|cruzada', '¿Cuál modelo predice mejor?', [('G', 'cap. 7', 165), ('S', 'cap. 10', 267), ('N', '11.11', 424)], 0, 0),
   ('Regresión robusta', 'Regresión|robusta', '¿Cómo evito que un dato raro mueva la recta?', [('K', 'cap. 17', 477), ('K', 'cap. 16', 449), ('G', 'cap. 17', 435)], 0, 1),
   ('Regularizar', 'Lasso|y ridge', '¿Cómo evito que muchos coeficientes se disparen?', [('G', '14.6', 367), ('S', '11.8', 345), ('K', '18.3', 530)], 5, 1),
   ('Selección de variables', 'Selección de|variables', '¿Qué variables dejo en el modelo?', [('K', '18.4', 536), ('S', 'cap. 11', 319), ('N', '11.5', 405)], 0, 1)]),
  ('Curvas', 'ajustar formas que no son una recta',
   'ajustar una curva a una serie de temperatura', [
   ('Splines', 'Splines', '¿Y si la relación no es una recta?', [('G', 'cap. 20', 487), ('C', '15.2', 402)], 0, 0),
   ('Procesos gaussianos', 'Procesos|gaussianos', '¿Puedo poner una priori sobre una función entera?', [('B', 'cap. 19', 399), ('G', 'cap. 21', 501)], 0, 0),
   ('Modelos no lineales', 'Modelos|no lineales', '¿Y si la ciencia me da la fórmula de la curva?', [('C', '9.8', 259), ('G', 'cap. 19', 471)], 0, 1)]),
  ('Datos con grupos', 'darle una recta a cada grupo sin perder lo que comparten',
   '', [
   ('Rankings y habilidad', 'Rankings y|habilidad', '¿Quién juega mejor? ¿Qué pregunta es más difícil?', [('B', 'cap. 22', 459)], 0, 0),
   ('Regresión jerárquica', 'Regresión|jerárquica', '¿Y si cada grupo tiene su propia recta?', [('K', '17.3', 490), ('G', 'cap. 15', 381), ('Y', 'cap. 9', 231), ('M', 'cap. 8', 281), ('S', '9.5', 244)], 0, 1),
   ('Logística y Poisson con grupos', 'Logística|con grupos', '¿Y si además la respuesta es sí/no o un conteo?', [('G', '16.4', 420), ('N', '9.3', 320), ('C', '8.5', 213)], 0, 1),
   ('Medidas repetidas', 'Medidas|repetidas', '¿Cómo analizo a las mismas personas en varias fechas?', [('S', 'cap. 15', 407), ('C', 'cap. 10', 263)], 0, 1)]),
  ('Series de tiempo', 'seguir algo que cambia y pronosticarlo con su incertidumbre',
   'pronosticar una serie mensual pública y comprobar cuántas veces el intervalo acierta', [
   ('Modelos autorregresivos', 'Autorre-|gresivos', '¿El valor de hoy depende del de ayer?', [('B', '24.2', 499)], 0, 0),
   ('Modelos lineales dinámicos', 'Lineales|dinámicos', '¿Y si los coeficientes cambian con el tiempo?', [('M', '8.5', 302), ('B', 'cap. 24', 497)], 0, 0),
   ('Filtro de Kalman', 'Filtro de|Kalman', '¿Cómo actualizo una posición con cada medida nueva?', [('B', '24.4', 504)], 0, 0),
   ('Estacionalidad', 'Estaciona-|lidad', '¿Qué se repite cada semana o cada año?', [('G', '21.2', 505)], 0, 0),
   ('Volatilidad (ARCH y GARCH)', 'Volatilidad|(GARCH)', '¿Y si lo que cambia es la variación?', [('B', '24.2', 502)], 0, 1),
   ('Estados ocultos', 'Estados|ocultos', '¿En qué estado está el sistema, si no lo veo?', [('B', 'cap. 23', 469)], 0, 0),
   ('Cambios de régimen', 'Cambios de|régimen', '¿Cuándo cambió el comportamiento?', [('B', 'cap. 25', 521)], 0, 0)])]),
 ('#22d3ee', '6. Simulación', 'Monte Carlo y muestreo de rechazo', [
  ('Simular cualquier posterior', 'obtener la posterior de casi cualquier modelo y saber si la simulación es de fiar',
   'programar Metropolis en R para un problema de la práctica, repetirlo en JAGS y comparar con la respuesta exacta', [
   ('Muestreo por importancia', 'Muestreo por|importancia', '¿Puedo simular de otra distribución y corregir con pesos?', [('G', '10.4', 265), ('L', '10.1', None), ('M', '5.6', 193), ('B', 'cap. 27', 557)], 6, 0),
   ('MCMC: Gibbs y Metropolis', 'MCMC: Gibbs|y Metropolis', '¿Cómo simulo si no conozco la forma de la posterior?', [('K', 'cap. 7', 143), ('G', 'cap. 11', 275), ('Y', 'cap. 4', 77), ('Y', 'cap. 5', 107), ('S', 'cap. 6', 139), ('N', 'cap. 2', 31), ('L', 'cap. 9', None), ('R', 'cap. 9', 103)], 6, 1),
   ('Diagnosticar la convergencia', 'Diagnóstico de|convergencia', '¿La cadena ya llegó a la posterior?', [('S', 'cap. 7', 175), ('G', '11.4', 281), ('Y', 'cap. 6', 131), ('R', 'cap. 10', 129)], 0, 1),
   ('JAGS y BUGS', 'JAGS|y BUGS', '¿Cómo escribo el modelo y dejo que el programa simule?', [('K', 'cap. 8', 193), ('N', 'cap. 3', 83), ('N', 'cap. 4', 125), ('S', 'cap. 8', 202)], 0, 1),
   ('Stan y Monte Carlo hamiltoniano', 'Stan y|HMC', '¿Y si Gibbs avanza muy lento?', [('K', 'cap. 14', 399), ('G', 'cap. 12', 293), ('G', 'apéndice C', 589)], 0, 1),
   ('Saltar entre modelos (RJMCMC)', 'Saltar entre|modelos', '¿Puede la cadena cambiar de número de parámetros?', [('S', '6.6', 168), ('N', '11.9', 420), ('L', '10.5', None)], 0, 1)]),
  ('Aproximar sin simular tanto', 'obtener una respuesta rápida cuando simular tarda demasiado',
   '', [
   ('Teoría con muestras grandes', 'Muestras|grandes', '¿Cuándo la posterior se parece a una normal?', [('G', 'cap. 4', 83), ('S', '3.6', 60), ('M', '5.3', 176)], 6, 0),
   ('EM y aumento de datos', 'EM y aumento|de datos', '¿Ayuda inventar una variable que no se ve?', [('L', '9.2', None), ('G', '13.4', 320), ('B', 'cap. 11', 253), ('S', '7.5', 195), ('A', '7.2.4', 326)], 6, 0),
   ('Inferencia aproximada: variacional y ABC', 'Variacional|y ABC', '¿Qué hago si simular tarda demasiado o no puedo escribir la verosimilitud?', [('L', 'cap. 10', None), ('G', 'cap. 13', 311), ('B', 'cap. 28', 585), ('M', 'cap. 5', 163)], 0, 0)])]),
 ('#f472b6', 'Machine learning', 'continúa los capítulos 1, 2, 3 y 5', [
  ('Supervisado: hay una respuesta conocida', 'clasificar y predecir sabiendo cuánta duda queda',
   'entrenar un filtro de correo no deseado con Naive Bayes, compararlo con otros dos clasificadores y ver si sus probabilidades son creíbles', [
   ('Naive Bayes', 'Naive|Bayes', '¿Cómo clasifico con el teorema del capítulo 1?', [('B', 'cap. 10', 241)], 0, 0),
   ('Clasificación bayesiana', 'Clasificación|bayesiana', '¿Qué gana un clasificador si conoce su incertidumbre?', [('B', 'cap. 18', 381), ('B', 'cap. 13', 303), ('B', 'cap. 14', 317), ('B', 'cap. 16', 351), ('B', 'cap. 17', 359)], 0, 0),
   ('Vecinos más cercanos', 'Vecinos|cercanos', '¿A qué se parece este caso nuevo?', [('B', 'cap. 14', 317)], 0, 0),
   ('Vectores de soporte y de relevancia', 'SVM|y RVM', '¿Cómo separo dos grupos con una frontera curva?', [('B', '17.5', 373), ('B', '18.1', 388)], 0, 0)]),
  ('No supervisado: nadie dio la respuesta', 'encontrar grupos y resumir variables que nadie etiquetó',
   'buscar cuántos grupos hay en una base de clientes simulada', [
   ('Factores y componentes', 'Factores y|componentes', '¿Puedo resumir muchas variables en pocas?', [('B', 'cap. 21', 443), ('B', 'cap. 15', 323)], 0, 0),
   ('Mezclas', 'Mezclas', '¿Hay subgrupos que nadie registró?', [('G', 'cap. 22', 519), ('B', 'cap. 20', 417)], 0, 1),
   ('Procesos de Dirichlet', 'Procesos de|Dirichlet', '¿Y si no sé cuántos grupos hay?', [('C', 'cap. 15', 385), ('G', 'cap. 23', 545)], 0, 1),
   ('Temas en textos', 'Temas en|textos', '¿De qué hablan miles de documentos?', [('B', '20.6', 433)], 0, 1)]),
  ('Recomendar y aprender actuando', 'elegir la siguiente acción mientras todavía aprendes',
   '', [
   ('Sistemas de recomendación', 'Recomen-|daciones', '¿Qué le gustaría a esta persona, si vio pocas cosas?', [('B', '15.5', 335)], 0, 0),
   ('Aprendizaje por refuerzo', 'Aprendizaje|por refuerzo', '¿Cómo aprende un programa por prueba y error?', [('B', '7.9', 154), ('B', '7.5', 143)], 0, 0)])]),
 ('#a3acb7', 'Más lejos del curso', 'piden varios de los temas de arriba', [
  ('Especializados', 'leer modelos de mapas, imágenes, pacientes y secuencias',
   '', [
   ('Redes de neuronas', 'Redes de|neuronas', '¿Cómo aprende secuencias una red?', [('B', 'cap. 26', 539)], 0, 0),
   ('Mapas de enfermedades', 'Mapas de|enfermedades', '¿Los distritos vecinos se parecen?', [('S', 'cap. 16', 430)], 0, 1),
   ('Análisis de imágenes', 'Análisis de|imágenes', '¿Cómo limpio una imagen con ruido?', [('S', '16.3', 444)], 0, 1),
   ('Supervivencia con medidas repetidas', 'Modelos|conjuntos', '¿La evolución del paciente anuncia el evento?', [('S', '15.4', 424)], 0, 1)])])]


def cita(r, corto=False):
    l, d, p = r
    return f'{LIBROS[l][0]}, {d}' + (f', p. {p}' if p else '')


def capitulo(d):
    return None if d.startswith('ap') else int(d.replace('cap. ', '').split('.')[0])


def ramas():
    return [(k, c, r) for k, c in enumerate(CAPITULOS, 1) for r in c[3]]


def sin_ubicar():
    """Capítulos de algún libro que no están en el curso ni en un tema."""
    usados = {(l, capitulo(d)) for _, _, r in ramas() for t in r[3] for l, d, _ in t[3]}
    return [f'{n}, cap. {c}' for l, (n, k) in LIBROS.items() if k for c in range(1, k + 1) if (l, c) not in usados and c not in CURSO.get(l, [])]


TOTAL = sum(len(r[3]) for _, _, r in ramas())
if __name__ == '__main__':
    print(TOTAL, 'temas en', len(ramas()), 'ramas; sin ubicar:', sin_ubicar() or 'ninguno')
