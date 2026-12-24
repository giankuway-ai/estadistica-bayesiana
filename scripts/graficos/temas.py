"""Temas más allá del sílabo, por capítulo del curso que continúan. De aquí salen el mapa (mapa.py) y las tablas de material/mas-alla/README.md.

Tema: (nombre, rótulo en dos líneas, qué responde, referencias, 0 si no tiene ejercicios (si tiene, el capítulo del material extra o el enlace al caso resuelto o al material completo), 1 si suele necesitar MCMC)
Referencia: (libro, 'cap. 5' o apartado '5.6', página impresa o None). La primera es por donde empezar.
Los temas que ningún libro trata usan ('P', 'Autor (año)', enlace).
"""
TEMA_MCMC = 'https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-mcmc.html'   # material completo del tema, para descargar
TEMA_JAGS = 'https://github.com/giankuway-ai/estadistica-bayesiana/releases/download/material/bayesiana-tema-jags.html'
LIBROS = {  # clave: (autor corto, capítulos del libro)
    'K': ('Kruschke', 25), 'G': ('Gelman', 23), 'L': ('Lee', 10), 'C': ('Christensen', 15), 'S': ('Lesaffre', 17), 'N': ('Ntzoufras', 11),
    'Y': ('Lynch', 11), 'B': ('Barber', 28), 'J': ('Berger', 8), 'R': ('Correa', 13), 'M': ('Migon', 8), 'A': ('Casella', None)}

# dónde leer cada libro: PDF oficial (con la diferencia entre la página del PDF y la impresa) o vista previa de Google Books
PDF = {'G': ('https://sites.stat.columbia.edu/gelman/book/BDA3.pdf', 10),
       'B': ('https://web.archive.org/web/20260528081846/http://web4.cs.ucl.ac.uk/staff/D.Barber/textbook/200620.pdf', 24)}
GOOGLE = {'K': 'FzvLAwAAQBAJ', 'C': 'PBnSBQAAQBAJ', 'S': 'WV7KVjEQnJMC', 'N': '1yZnwnOxXsEC', 'Y': 'JN0rPpEpw3IC', 'J': 'oY_x7dE15_AC',
          'R': 'A8tMDwAAQBAJ', 'M': 'PRwbBAAAQBAJ', 'A': 'LhgFEQAAQBAJ'}
# la vista previa abre en otra página, o es de otra edición: se enlaza el libro, sin página
SIN_PAGINA = {'N', 'A', 'R'}
SIN_VISTA = {('Y', 77), ('Y', 271)}


def enlace(l, p=None):
    """Dónde leer el libro l, en la página impresa p si se puede."""
    if l in PDF:
        return PDF[l][0] + (f'#page={p + PDF[l][1]}' if p else '')
    if l in GOOGLE:
        return f'https://books.google.com/books?id={GOOGLE[l]}' + (f'&pg=PA{p}' if p and l not in SIN_PAGINA and (l, p) not in SIN_VISTA else '')
    return 'https://www.york.ac.uk/depts/maths/histstat/pml1/bayes/book.htm'   # Lee: página del autor


# capítulos que no abren un tema nuevo: ya los cubre el curso, o son introducción, apoyo o cierre
CURSO = {'K': [1, 2, 3, 4, 5, 6, 15], 'G': [1, 2, 3, 10, 14], 'L': [1, 2, 3, 4, 5, 6], 'C': [1, 2, 3, 4, 5, 6, 7, 9], 'S': [1, 2, 3, 4, 5, 17],
         'N': [1, 5], 'Y': [1, 2, 3, 7, 11], 'B': [1, 8], 'J': [1, 4], 'R': [1, 2, 3, 4, 6, 7, 8, 12], 'M': [1, 2, 4, 6, 7]}

# (color, capítulo del curso, qué se vio ahí, ramas); rama: (nombre, al terminar puedes, proyecto o vacío, temas).
# Del séptimo en adelante no son capítulos: áreas que continúan varios de ellos, y al final lo que pide varios de los anteriores.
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
   ('Minimax y admisibilidad', 'Minimax y|admisibilidad', '¿Qué reglas nunca conviene usar, y por qué las bayesianas suelen salvarse?', [('J', 'cap. 5', 308), ('J', '4.8', 253), ('J', 'cap. 6', 388), ('J', 'cap. 8', 521)], 0, 0)]),
  ('Hipótesis y modelos', 'comparar explicaciones sin depender de un valor p',
   '', [
   ('Hipótesis sin valor p', 'Hipótesis|sin valor p', '¿La diferencia es tan chica que da igual?', [('K', 'cap. 12', 335), ('K', 'cap. 11', 297)], 0, 0),
   ('Factor de Bayes a fondo', 'Factor de Bayes|a fondo', '¿Por qué depende tanto de la priori, y cómo se calcula?', [('K', 'cap. 10', 265), ('N', 'cap. 11', 389), ('C', '4.8', 74), ('B', 'cap. 12', 279)], 4, 0),
   ('Promediar modelos', 'Promediar|modelos', '¿Y si no elijo uno, sino que los combino?', [('K', '10.4', 289), ('S', '11.11', 357)], 0, 0)])]),
 ('#c084fc', '5. Regresión', 'regresión lineal y validación del modelo', [
  ('Otro tipo de respuesta', 'modelar una respuesta sí/no, un conteo, un orden o una categoría',
   'predecir una respuesta sí/no con datos públicos y explicar cada coeficiente en probabilidades', [
   ('Varias respuestas a la vez', 'Varias|respuestas', '¿Y si predigo dos cosas que están relacionadas?', [('Y', 'cap. 10', 271), ('C', '10.3', 278), ('G', '3.6', 72)], 0, 0),
   ('Dosis y respuesta', 'Dosis y|respuesta', '¿Qué dosis afecta a la mitad?', [('G', '3.7', 74), ('S', 'cap. 12', 365), ('N', '6.3', 203)], 6, 0),
   ('Logística y probit', 'Logística|y probit', '¿Y si la respuesta es sí o no?', [('K', 'cap. 21', 621), ('C', 'cap. 8', 181), ('G', 'cap. 16', 405), ('Y', 'cap. 8', 193), ('R', 'cap. 13', 183)], 6, 1),
   ('Poisson y conteos con demasiada variación', 'Poisson y|conteos', '¿Y si cuento eventos y varían más de lo esperado?', [('C', 'cap. 11', 287), ('K', 'cap. 24', 703), ('N', 'cap. 7', 229), ('N', 'cap. 8', 275)], 3, 1),
   ('Categorías y órdenes', 'Categorías|y órdenes', '¿Y si la respuesta es una categoría o una escala de satisfacción?', [('K', 'cap. 23', 671), ('K', 'cap. 22', 649), ('Y', '8.2', 217), ('G', '16.6', 423)], 0, 1),
   ('Modelos no lineales', 'Modelos|no lineales', '¿Y si la ciencia me da la fórmula de la curva?', [('C', '9.8', 259), ('G', 'cap. 19', 471)], 0, 1)]),
  ('Revisar y elegir el modelo', 'decir si un modelo sirve y por qué lo prefieres a otro',
   'ajustar tres regresiones a los mismos datos, revisar qué falla en cada una y elegir con dos criterios distintos', [
   ('Revisión predictiva', 'Revisión|predictiva', '¿El modelo produce datos como los reales?', [('G', 'cap. 6', 141), ('N', 'cap. 10', 341), ('S', '10.3', 288), ('R', 'cap. 11', 151)], 0, 0),
   ('DIC, WAIC y validación cruzada', 'WAIC y valid.|cruzada', '¿Cuál modelo predice mejor?', [('G', 'cap. 7', 165), ('S', 'cap. 10', 267), ('N', '11.11', 424)], 0, 0),
   ('Regresión robusta', 'Regresión|robusta', '¿Qué distribución evita que un dato raro mueva la recta?', [('K', 'cap. 17', 477), ('K', 'cap. 16', 449), ('G', 'cap. 17', 435)], 0, 1),
   ('Regularizar', 'Lasso|y ridge', '¿Qué priori evita que muchos coeficientes se disparen?', [('G', '14.6', 367), ('S', '11.8', 345), ('K', '18.3', 530)], 5, 1),
   ('Selección de variables', 'Selección de|variables', '¿Qué probabilidad tiene cada variable de estar en el modelo?', [('K', '18.4', 536), ('S', 'cap. 11', 319), ('N', '11.5', 405)], 0, 1),
   ('Calibración', 'Calibración', 'Si digo 80 %, ¿acierto 8 de cada 10 veces?', [('P', 'Dawid (1982)', 'https://doi.org/10.1080/01621459.1982.10477856'), ('P', 'Guo (2017)', 'https://arxiv.org/abs/1706.04599')], 'machine-learning-bayesiano.md#2-le-creo-al-modelo', 0)]),
  ('Datos difíciles y causas', 'usar mediciones imperfectas y decir qué no se puede concluir',
   '', [
   ('Estudios observacionales y causas', 'Causalidad', '¿Cuándo puedo decir que algo causa otra cosa?', [('G', '8.6', 220), ('G', '14.3', 358), ('B', '3.4', 53)], 0, 0),
   ('Error de medición', 'Error de|medición', '¿Y si la variable X también se midió mal?', [('S', 'cap. 13', 375)], 5, 1),
   ('Regresión de supervivencia', 'Regresión de|supervivencia', '¿Qué acelera o retrasa el evento?', [('C', 'cap. 13', 325)], 0, 1)]),
  ('Datos con grupos', 'darle una recta a cada grupo sin perder lo que comparten',
   '', [
   ('Rankings y habilidad', 'Rankings y|habilidad', '¿Quién juega mejor? ¿Qué pregunta es más difícil?', [('B', 'cap. 22', 459)], 0, 0),
   ('Regresión jerárquica', 'Regresión|jerárquica', '¿Y si cada grupo tiene su propia recta?', [('K', '17.3', 490), ('G', 'cap. 15', 381), ('Y', 'cap. 9', 231), ('M', 'cap. 8', 281), ('S', '9.5', 244)], 0, 1),
   ('Logística y Poisson con grupos', 'Logística|con grupos', '¿Y si además la respuesta es sí/no o un conteo?', [('G', '16.4', 420), ('N', '9.3', 320), ('C', '8.5', 213)], 0, 1),
   ('Medidas repetidas', 'Medidas|repetidas', '¿Cómo analizo a las mismas personas en varias fechas?', [('S', 'cap. 15', 407), ('C', 'cap. 10', 263)], 0, 1)])]),
 ('#22d3ee', '6. Simulación', 'Monte Carlo y muestreo de rechazo', [
  ('Simular cualquier posterior', 'obtener la posterior de casi cualquier modelo y saber si la simulación es de fiar',
   'programar Metropolis en R para un problema de la práctica, repetirlo en JAGS y comparar con la respuesta exacta', [
   ('Muestreo por importancia', 'Muestreo por|importancia', '¿Puedo simular de otra distribución y corregir con pesos?', [('G', '10.4', 265), ('L', '10.1', None), ('M', '5.6', 193), ('B', 'cap. 27', 557)], 6, 0),
   ('MCMC: Gibbs y Metropolis', 'MCMC: Gibbs|y Metropolis', '¿Cómo simulo si no conozco la forma de la posterior?', [('K', 'cap. 7', 143), ('G', 'cap. 11', 275), ('Y', 'cap. 4', 77), ('Y', 'cap. 5', 107), ('S', 'cap. 6', 139), ('N', 'cap. 2', 31), ('L', 'cap. 9', None), ('R', 'cap. 9', 103)], TEMA_MCMC, 1),
   ('Diagnosticar la convergencia', 'Diagnóstico de|convergencia', '¿La cadena ya llegó a la posterior?', [('S', 'cap. 7', 175), ('G', '11.4', 281), ('Y', 'cap. 6', 131), ('R', 'cap. 10', 129)], TEMA_MCMC, 1),
   ('JAGS y BUGS', 'JAGS|y BUGS', '¿Cómo escribo el modelo y dejo que el programa simule?', [('K', 'cap. 8', 193), ('N', 'cap. 3', 83), ('N', 'cap. 4', 125), ('S', 'cap. 8', 202)], TEMA_JAGS, 1),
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
   ('Naive Bayes', 'Naive|Bayes', '¿Cómo clasifico con el teorema del capítulo 1?', [('B', 'cap. 10', 241)], 'machine-learning-bayesiano.md#1-clasificar-correo-no-deseado', 0),
   ('Clasificación bayesiana', 'Clasificación|bayesiana', '¿Qué gana un clasificador si conoce su incertidumbre?', [('B', 'cap. 18', 381), ('B', 'cap. 13', 303), ('B', 'cap. 14', 317), ('B', 'cap. 16', 351), ('B', 'cap. 17', 359)], 'machine-learning-bayesiano.md#2-le-creo-al-modelo', 0),
   ('Vecinos más cercanos', 'Vecinos|cercanos', '¿A qué se parece este caso nuevo? La versión con priori: 9.9', [('B', 'cap. 14', 317)], 0, 0),
   ('Vectores de soporte y de relevancia', 'SVM|y RVM', '¿Qué gana la RVM, que pone una priori, frente a la SVM, que es clásica?', [('B', '18.1', 388), ('B', '17.5', 373)], 0, 0),
   ('Clasificar con procesos gaussianos', 'Clasificar|con curvas', '¿Y si no sé qué forma tiene la frontera?', [('B', '19.5', 410)], 0, 0),
   ('Mezcla de expertos', 'Mezcla de|expertos', '¿Qué modelo conviene en cada zona, y con qué probabilidad?', [('B', '20.4', 430)], 0, 0),
   ('Discriminante de Fisher', 'Discriminante|de Fisher', '¿Qué combinación separa mejor los grupos? La versión con priori: 7.2', [('B', '16.2', 351)], 0, 0),
   ('Aprender con pocas etiquetas', 'Pocas|etiquetas', '¿Y si casi nadie etiquetó los datos?', [('B', '13.1', 306), ('B', '20.3', 430)], 0, 0)]),
  ('No supervisado: nadie dio la respuesta', 'encontrar grupos y resumir variables que nadie etiquetó',
   'buscar cuántos grupos hay en una base de clientes simulada', [
   ('Factores y componentes', 'Factores y|componentes', '¿Puedo resumir muchas variables en pocas, si las pocas tienen priori?', [('B', 'cap. 21', 443), ('B', 'cap. 15', 323)], 0, 0),
   ('Mezclas', 'Mezclas', '¿Hay subgrupos que nadie registró?', [('G', 'cap. 22', 519), ('B', 'cap. 20', 417)], 'machine-learning-bayesiano.md#3-grupos-que-nadie-registró', 1),
   ('Temas en textos', 'Temas en|textos', '¿De qué hablan miles de documentos?', [('B', '20.6', 433)], 0, 1),
   ('Detectar casos raros', 'Casos|raros', '¿Qué tan probable es este caso según la predictiva?', [('B', '13.1', 305)], 0, 0),
   ('Separar señales mezcladas', 'Señales|mezcladas', '¿Qué priori sobre las señales permite separarlas?', [('B', '21.6', 454)], 0, 0),
   ('Descomponer tablas', 'Descomponer|tablas', '¿Qué patrones forman una tabla de conteos? La versión con priori: 7.11', [('B', '15.6', 336)], 0, 0),
   ('Comunidades en una red', 'Comunidades|en una red', '¿Qué grupos de personas se conectan más entre sí?', [('B', '20.6', 434)], 0, 0)]),
  ('Recomendar y aprender actuando', 'elegir la siguiente acción mientras todavía aprendes',
   '', [
   ('Sistemas de recomendación', 'Recomen-|daciones', '¿Qué le gustaría a esta persona, si vio pocas cosas? Con priori, los factores: 7.9', [('B', '15.5', 335)], 0, 0),
   ('Aprendizaje por refuerzo', 'Aprendizaje|por refuerzo', '¿Cómo decido mientras la posterior todavía cambia?', [('B', '7.9', 154), ('B', '7.5', 143)], 'machine-learning-bayesiano.md#4-aprender-mientras-vendes', 0),
   ('Aprender en línea', 'Aprender|en línea', '¿Puede la posterior de hoy ser la priori de mañana?', [('B', '13.1', 305)], 0, 0),
   ('Aprendizaje activo', 'Aprendizaje|activo', '¿Qué dato reduce más la duda de mi posterior?', [('B', '13.1', 305)], 0, 0)])]),
 ('#a3e635', 'Diseños experimentales', 'continúa el capítulo 4: diseñar es decidir', [
  ('Diseñar el experimento', 'diseñar un experimento y decir cuántos datos pedir',
   'planear un ensayo con bloques, simularlo y ver cuántas veces elige bien', [
   ('Cómo se recogieron los datos', 'Encuestas y|experimentos', '¿Cuándo debe entrar en el modelo la forma de recoger los datos?', [('G', 'cap. 8', 197)], 0, 0),
   ('Tamaño de muestra', 'Tamaño de|muestra', '¿Cuántos datos necesito para que la posterior sea tan precisa como quiero?', [('K', 'cap. 13', 359), ('C', '5.4', 136), ('J', '7.2', 435)], 'diseno-de-experimentos.md#1-cuántos-datos-pido', 0),
   ('Bloques y cuadrado latino', 'Bloques y|cuadr. latino', '¿Cómo separo la variación del terreno dentro de la posterior?', [('G', '8.4', 216)], 'diseno-de-experimentos.md#2-las-parcelas-no-son-iguales', 0),
   ('Diseños factoriales', 'Diseños|factoriales', '¿Qué probabilidad hay de que el efecto de un factor dependa del otro?', [('K', 'cap. 20', 583)], 'diseno-de-experimentos.md#3-dos-factores-a-la-vez', 1),
   ('Parcelas divididas', 'Parcelas|divididas', '¿Cómo pongo en el modelo un error para cada tamaño de parcela?', [('K', '20.5.2', 610), ('G', '15.7', 398)], 0, 1),
   ('Diseño cruzado', 'Diseño|cruzado', '¿Y si cada persona prueba los dos tratamientos y tiene su propio efecto?', [('N', '9.3.1', 321)], 0, 1),
   ('Elegir la siguiente medición', 'Elegir qué|medir después', '¿Dónde mido ahora para aprender más?', [('P', 'Lindley (1956)', 'https://doi.org/10.1214/aoms/1177728069'), ('P', 'Rainforth (2024)', 'https://doi.org/10.1214/23-sts915')], 'diseno-de-experimentos.md#4-medir-de-a-pocos-y-elegir-la-siguiente', 0)]),
  ('Pruebas A/B, y qué hacer si algo falla', 'comparar dos versiones, decidir cuándo parar y reconocer una prueba rota',
   'simular una prueba A/B que se detiene por precisión y medir cuántas veces se equivoca', [
   ('Experimento al azar y prueba A/B', 'Prueba A/B|al azar', '¿La versión B es mejor que la A, y por cuánto?', [('K', '16.3', 468), ('G', '8.4', 214)], 'bayes-experimentos-no-parametrica.md#ejemplo-b-es-mejor-que-a', 0),
   ('Pruebas secuenciales', 'Pruebas|secuenciales', '¿Puedo ir mirando los datos y parar antes?', [('K', '13.3', 383), ('J', 'cap. 7', 432)], 'bayes-experimentos-no-parametrica.md#puedo-mirar-antes-de-terminar', 0),
   ('Pocos datos: usar pruebas pasadas', 'Pocos datos y|pruebas pasadas', '¿Le creo a una mejora enorme con poca gente?', [('P', 'Mudd (2026)', 'https://arxiv.org/abs/2603.12867')], 'ab-cuando-algo-falla.md#2-pocos-datos-y-un-resultado-dudoso', 0),
   ('Reparto roto', 'Reparto|roto', '¿Qué probabilidad hay de que el reparto esté roto?', [('P', 'Fabijan (2019)', 'https://doi.org/10.1145/3292500.3330722')], 'ab-cuando-algo-falla.md#1-se-rompió-el-reparto', 0),
   ('Grupos que se afectan', 'Grupos que|se afectan', '¿Y si un grupo influye en el otro, o no usan lo asignado?', [('P', 'Ohnishi (2024)', 'https://doi.org/10.1214/22-ba1347')], 0, 1),
   ('Lanzar sin grupo de control', 'Lanzar sin|control', '¿Qué habría pasado sin el cambio?', [('P', 'Brodersen (2015)', 'https://doi.org/10.1214/14-aoas788')], 'ab-cuando-algo-falla.md#3-lanzaste-a-todos-sin-grupo-de-control', 1)])]),
 ('#2dd4bf', 'No paramétrica', 'continúa los capítulos 2, 4 y 5, y el curso de No Paramétrica', [
  ('Tus pruebas, en versión bayesiana', 'responder con una posterior lo que hoy respondes con un valor p',
   'resolver un problema de cada clase de No Paramétrica de las dos formas y comparar', [
   ('Tablas de conteos (χ²)', 'Tablas y|χ²', '¿Dos variables categóricas están relacionadas?', [('P', 'Gunel (1974)', 'https://doi.org/10.2307/2334738')], 0, 0),
   ('Bondad de ajuste', 'Bondad de|ajuste', '¿Los datos siguen la distribución que supongo?', [('P', 'Berger y Guglielmi (2001)', 'https://doi.org/10.1198/016214501750333045')], 0, 0),
   ('Wilcoxon bayesiano', 'Wilcoxon', '¿Cambió la mediana entre el antes y el después?', [('P', 'Benavoli (2014)', 'https://proceedings.mlr.press/v32/benavoli14.html')], 0, 0),
   ('Mann-Whitney bayesiano', 'Mann-|Whitney', '¿Un grupo tiende a tener valores mayores?', [('P', 'Van Doorn (2020)', 'https://doi.org/10.1080/02664763.2019.1709053')], 'bayes-experimentos-no-parametrica.md#ejemplo-la-misma-pregunta-de-las-dos-formas', 1),
   ('Comparar dos distribuciones', '¿Misma|distribución?', '¿Los dos grupos son iguales en todo, no solo en el centro?', [('P', 'Holmes (2015)', 'https://doi.org/10.1214/14-ba914')], 0, 0),
   ('Comparar varias muestras', 'Varias|muestras', '¿Y si son tres grupos o más, como en Kruskal-Wallis?', [('P', 'Chen y Hanson (2014)', 'https://doi.org/10.1016/j.csda.2012.11.003')], 0, 0),
   ('Bootstrap bayesiano', 'Bootstrap|bayesiano', '¿Cómo obtengo una posterior sin suponer una distribución?', [('P', 'Rubin (1981)', 'https://doi.org/10.1214/aos/1176345338')], 'bayes-experimentos-no-parametrica.md#ejemplo-la-misma-pregunta-de-las-dos-formas', 0)]),
  ('Sin suponer la forma', 'poner una priori sobre una distribución o una curva entera',
   '', [
   ('Procesos de Dirichlet', 'Procesos de|Dirichlet', '¿Y si no sé cuántos grupos hay?', [('C', 'cap. 15', 385), ('G', 'cap. 23', 545)], 0, 1),
   ('Procesos gaussianos', 'Procesos|gaussianos', '¿Puedo poner una priori sobre una función entera?', [('B', 'cap. 19', 399), ('G', 'cap. 21', 501)], 0, 0),
   ('Splines', 'Splines', '¿Qué priori hace que una curva sea suave?', [('G', 'cap. 20', 487), ('C', '15.2', 402)], 0, 0),
   ('Sumar árboles (BART)', 'Sumar árboles|(BART)', '¿Y si la relación tiene saltos y combinaciones raras?', [('P', 'Chipman (2010)', 'https://arxiv.org/abs/0806.3286')], 0, 1)])]),
 ('#818cf8', 'Series de tiempo', 'continúa los capítulos 5 y 6', [
  ('Modelar y pronosticar', 'seguir algo que cambia y pronosticarlo con su incertidumbre',
   'pronosticar una serie mensual pública y comprobar cuántas veces el intervalo acierta', [
   ('Modelos autorregresivos', 'Autorre-|gresivos', '¿Cuánto depende el valor de hoy del de ayer? Con priori: regresión, capítulo 5', [('B', '24.2', 499)], 'series-de-tiempo-bayesianas.md#4-qué-modelo-pronostica-mejor', 0),
   ('Modelos lineales dinámicos', 'Lineales|dinámicos', '¿Y si los coeficientes cambian con el tiempo?', [('M', '8.5', 302), ('B', 'cap. 24', 497)], 0, 0),
   ('Filtro de Kalman', 'Filtro de|Kalman', '¿Cómo actualizo la posterior de una posición con cada medida?', [('B', '24.4', 504)], 'series-de-tiempo-bayesianas.md#2-seguir-un-nivel-que-cambia', 0),
   ('Estacionalidad', 'Estaciona-|lidad', '¿Qué priori describe lo que se repite cada semana o cada año?', [('G', '21.2', 505)], 'series-de-tiempo-bayesianas.md#1-pronosticar-con-tendencia-y-estacionalidad', 0),
   ('Volatilidad (ARCH y GARCH)', 'Volatilidad|(GARCH)', '¿Y si lo que cambia es la variación?', [('B', '24.2', 502)], 0, 1),
   ('Backtesting', 'Probar con|el pasado', '¿Mi predictiva habría acertado antes?', [('P', 'Bürkner (2020)', 'https://doi.org/10.1080/00949655.2020.1783262'), ('P', 'Li (2011)', 'https://doi.org/10.1145/1935826.1935878')], 'ab-cuando-algo-falla.md#4-backtesting-probar-con-el-pasado', 0)]),
  ('Detectar cambios', 'reconocer cuándo una serie cambió de comportamiento',
   '', [
   ('Estados ocultos', 'Estados|ocultos', '¿Qué probabilidad tiene cada estado, si no lo veo?', [('B', 'cap. 23', 469)], 0, 0),
   ('Cambios de régimen', 'Cambios de|régimen', '¿Qué probabilidad hay de que el comportamiento haya cambiado?', [('B', 'cap. 25', 521)], 'series-de-tiempo-bayesianas.md#3-cuándo-cambió-la-serie', 0)])]),
 ('#a3acb7', 'Más lejos del curso', 'piden varios de los temas de arriba', [
  ('Especializados', 'leer modelos de mapas, imágenes, pacientes y secuencias',
   '', [
   ('Redes de neuronas', 'Redes de|neuronas', '¿Cómo aprende secuencias una red?', [('B', 'cap. 26', 539)], 'machine-learning-bayesiano.md#6-una-red-neuronal-que-duda', 0),
   ('Mapas de enfermedades', 'Mapas de|enfermedades', '¿Cómo digo en la priori que los distritos vecinos se parecen?', [('S', 'cap. 16', 430)], 0, 1),
   ('Análisis de imágenes', 'Análisis de|imágenes', '¿Qué priori ayuda a limpiar una imagen con ruido?', [('S', '16.3', 444)], 0, 1),
   ('Supervivencia con medidas repetidas', 'Modelos|conjuntos', '¿La evolución del paciente anuncia el evento?', [('S', '15.4', 424)], 0, 1)])])]


# lo que se vio con el profesor, según sus diapositivas: capítulo -> (carpeta, temas)
VISTO = {
    1: ('01-introduccion', ['Teorema|de Bayes', 'De la priori a|la posterior', 'Predictiva|posterior']),
    2: ('02-uniparametricos', ['Bernoulli', 'Normal: varianza|conocida', 'Normal: media|conocida', 'Poisson', 'Exponencial', 'Prioris de|Jeffreys', 'Mixturas|de prioris']),
    3: ('03-multiparametricos', ['Jeffreys, varios|parámetros', 'Normal no|informativa', 'Normal|conjugada', 'Multinomial']),
    4: ('04-inferencia', ['Pérdida|esperada', 'Riesgo|de Bayes', 'Estimación|puntual', 'Intervalos de|credibilidad', 'Pruebas de|hipótesis']),
    5: ('05-regresion', ['Regresión|lineal', 'Regresión|bayesiana', 'Validar|el modelo']),
    6: ('06-computacionales', ['Prioris no|conjugadas', 'Monte|Carlo', 'Muestreo|de rechazo'])}
# de qué temas del curso sale cada rama; el código es capítulo y letra: 2f = sexto tema visto del capítulo 2
SALE = {
    'Fundamentos': '1b', 'Diagnosticar': '1a', 'Muchas variables conectadas': '1a',
    'Elegir la priori': '2f 2g', 'Tiempos y censura': '2e',
    'Varios grupos a la vez': '3c', 'Datos incompletos': '1c',
    'Decidir mejor': '4a 4b', 'Hipótesis y modelos': '4e',
    'Otro tipo de respuesta': '5b', 'Revisar y elegir el modelo': '5c', 'Datos difíciles y causas': '5b', 'Datos con grupos': '5b 3c',
    'Simular cualquier posterior': '6b 6c', 'Aproximar sin simular tanto': '6a',
    'Supervisado: hay una respuesta conocida': '1a 5b', 'No supervisado: nadie dio la respuesta': '2g 3d', 'Recomendar y aprender actuando': '2a 4a',
    'Diseñar el experimento': '4a 1c', 'Pruebas A/B, y qué hacer si algo falla': '2a 4e',
    'Tus pruebas, en versión bayesiana': '4e 3d', 'Sin suponer la forma': '3d 5b',
    'Modelar y pronosticar': '2b 5b 1c', 'Detectar cambios': '1a 4e',
    'Especializados': '3c 5b'}


def codigo(c):
    """'2f' -> (2, 'Prioris de Jeffreys')."""
    k = int(c[0])
    return k, VISTO[k][1]['abcdefgh'.index(c[1])].replace('|', ' ')


TOTAL_VISTO = sum(len(v) for _, v in VISTO.values())

# el libro los presenta sin priori: están para comparar
CLASICOS = {'Vecinos más cercanos', 'Discriminante de Fisher', 'Descomponer tablas', 'Sistemas de recomendación', 'Modelos autorregresivos', 'Redes de neuronas'}


def cita(r, corto=False):
    l, d, p = r
    if l == 'P':
        return f'[{d}]({p})'
    return f'[{LIBROS[l][0]}]({enlace(l, p)}), {d}' + (f', p. {p}' if p else '')


def capitulo(d):
    return None if d.startswith('ap') else int(d.replace('cap. ', '').split('.')[0])


def ramas():
    return [(k, c, r) for k, c in enumerate(CAPITULOS, 1) for r in c[3]]


def sin_ubicar():
    """Capítulos de algún libro que no están en el curso ni en un tema."""
    usados = {(l, capitulo(d)) for _, _, r in ramas() for t in r[3] for l, d, _ in t[3] if l != 'P'}
    return [f'{n}, cap. {c}' for l, (n, k) in LIBROS.items() if k for c in range(1, k + 1) if (l, c) not in usados and c not in CURSO.get(l, [])]


TOTAL = sum(len(r[3]) for _, _, r in ramas())
assert {r[0] for _, _, r in ramas()} == set(SALE) and all(codigo(c) for v in SALE.values() for c in v.split())
if __name__ == '__main__':
    print(TOTAL, 'temas en', len(ramas()), 'ramas; sin ubicar:', sin_ubicar() or 'ninguno')
