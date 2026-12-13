r"""Preguntas para resolver uno mismo. La clave es el comienzo del título del apartado.

Cada paso: (color, nombre, consigna, correcta, [(incorrecta, por qué), ...])
"""
RETOS = {
 'Pregunta 1:': [
  ('a', 'Dist. a priori', 'Antes de mirar a los hijos, ¿qué probabilidad tiene Dolores de ser portadora?', '$\\Pr(\\theta=1)=\\tfrac12$', [('$\\Pr(\\theta=1)=\\tfrac14$', 'Su madre es portadora con seguridad; le pasa el gen a Dolores con probabilidad ½.'), ('$\\Pr(\\theta=1)=1$', 'Dolores pudo recibir el cromosoma sano de su madre.')]),
  ('f', 'Dist. fundamental', 'Probabilidad de que un hijo salga sano.', '$\\Pr(y=0\\mid\\theta=1)=\\tfrac12,\\;\\;\\Pr(y=0\\mid\\theta=0)=1$', [('$\\Pr(y=0\\mid\\theta=1)=0,\\;\\;\\Pr(y=0\\mid\\theta=0)=1$', 'Una portadora puede pasar su cromosoma sano.'), ('$\\Pr(y=0\\mid\\theta=1)=\\tfrac12,\\;\\;\\Pr(y=0\\mid\\theta=0)=\\tfrac12$', 'Si no es portadora, el hijo no puede enfermar.')]),
  ('p', 'Posterior con un hijo sano', 'Aplica Bayes.', '$\\tfrac13$', [('$\\tfrac12$', 'Esa es la priori: el dato tiene que actualizarla.'), ('$\\tfrac14$', 'Falta dividir entre la suma de los dos casos.')]),
  ('p', 'Posterior con dos hijos sanos', 'Añade el segundo hijo.', '$\\tfrac15$', [('$\\tfrac16$', 'El denominador es la suma ¼ + 1, con las prioris ya canceladas.'), ('$\\tfrac19$', 'No se eleva al cuadrado la posterior anterior; se vuelve a aplicar Bayes.')]),
 ],
 'Pregunta 2:': [
  ('v', 'Bernoulli', 'Verosimilitud de n observaciones.', '$\\theta^{\\sum y_i}(1-\\theta)^{n-\\sum y_i}$', [('$\\theta^{\\sum y_i}(1-\\theta)^{1-\\sum y_i}$', 'Los n unos del exponente también se suman.'), ('$\\theta^{y}(1-\\theta)^{1-y}$', 'Esa es la fundamental de una sola observación.')]),
  ('v', 'Poisson', 'Verosimilitud (sin constantes).', '$e^{-n\\lambda}\\lambda^{\\sum y_i}$', [('$e^{-\\lambda}\\lambda^{\\sum y_i}$', 'La exponencial se multiplica n veces.'), ('$e^{-n\\lambda}\\lambda^{\\prod y_i}$', 'Al multiplicar potencias, los exponentes se suman.')]),
  ('v', 'Exponencial', 'Verosimilitud.', '$\\lambda^{n}e^{-\\lambda\\sum y_i}$', [('$\\lambda e^{-\\lambda\\sum y_i}$', 'El λ aparece n veces.'), ('$\\lambda^{n}e^{-n\\lambda\\sum y_i}$', 'La suma ya recoge las n observaciones.')]),
  ('v', 'Normal', 'En términos de la media y la varianza muestral.', '$(\\sigma^2)^{-n/2}\\exp\\left\\{-\\dfrac{(n-1)s^2+n(\\bar y-\\mu)^2}{2\\sigma^2}\\right\\}$', [('$(\\sigma^2)^{-n/2}\\exp\\left\\{-\\dfrac{(n-1)s^2+(\\bar y-\\mu)^2}{2\\sigma^2}\\right\\}$', 'El término de la media aparece n veces.'), ('$(\\sigma^2)^{-n}\\exp\\left\\{-\\dfrac{ns^2+n(\\bar y-\\mu)^2}{2\\sigma^2}\\right\\}$', 'Cada observación aporta σ² elevado a −½, y s² se define con n−1.')]),
 ],
 'Pregunta 3:': [
  ('n', 'Marginal', '¿Cómo se obtiene f(y)?', '$f(y)=\\sum_\\theta f(y\\mid\\theta)f(\\theta)$', [('$f(y)=\\sum_\\theta f(y\\mid\\theta)$', 'Falta ponderar cada caso por su priori.'), ('$f(y)=\\prod_\\theta f(y\\mid\\theta)f(\\theta)$', 'Los casos de θ son excluyentes: se suman.')]),
  ('p', 'Posterior en y = 1', 'Con σ = 2.', '$\\Pr(\\theta=1\\mid y=1)=0.531$', [('$\\Pr(\\theta=1\\mid y=1)=0.5$', 'Esa es la priori; el dato favorece un poco a θ = 1.'), ('$\\Pr(\\theta=1\\mid y=1)=0.469$', 'Ese es el valor de θ = 2.')]),
  ('p', 'Efecto de σ', '¿Qué pasa cuando σ crece mucho?', 'La posterior vuelve a la priori (0.5)', [('La posterior tiende a 1', 'Eso ocurre cuando σ tiende a cero.'), ('La posterior tiende a 0', 'El dato deja de informar, no contradice a θ = 1.')]),
 ],
 'Pregunta 4:': [
  ('n', 'Marginal', 'Fundamental × priori, sumando.', '$f(y)=0.2e^{-y}+0.6e^{-2y}+1.5e^{-3y}$', [('$f(y)=0.2e^{-y}+0.3e^{-2y}+0.5e^{-3y}$', 'Falta el θ que va delante de cada exponencial.'), ('$f(y)=e^{-y}+2e^{-2y}+3e^{-3y}$', 'Faltan las probabilidades a priori.')]),
  ('p', 'Posterior', 'Pr(θ > 1 | y = 2).', '$0.3521$', [('$0.8$', 'Esa es la probabilidad a priori.'), ('$0.6479$', 'Ese es el complemento: Pr(θ = 1).')]),
  ('r', 'Predictiva de una observación', '¿Cuál es la fórmula?', '$\\sum_\\theta f(\\tilde y\\mid\\theta)\\,f(\\theta\\mid y)$', [('$\\sum_\\theta f(\\tilde y\\mid\\theta)\\,f(\\theta)$', 'Usa la posterior, no la priori: ya viste un dato.'), ('$\\sum_{\\tilde y} f(\\tilde y\\mid\\theta)\\,f(\\theta\\mid y)$', 'Se suma sobre θ, que es lo que se quiere eliminar.')]),
  ('f', 'La suma de m observaciones', '¿Qué distribución tiene la suma dado θ?', '$\\mathcal G(m,\\theta)$', [('$\\mathcal E(m\\theta)$', 'La suma de exponenciales ya no es exponencial.'), ('$\\mathcal G(m,m\\theta)$', 'Esa es la del promedio.')]),
 ],
 'Pregunta 5:': [
  ('n', 'Marginal', 'Fundamental × priori.', '$0.4f(y\\mid2)+0.5f(y\\mid3)+0.1f(y\\mid4)$', [('$f(y\\mid2)+f(y\\mid3)+f(y\\mid4)$', 'Faltan las probabilidades a priori.'), ('$f(y\\mid 2.7)$', 'No se reemplaza θ por su promedio: se suma sobre sus valores.')]),
  ('p', 'Sentido del resultado', 'Con y = 1, ¿cómo cambia Pr(θ ≥ 3) respecto de la priori (0.6)?', 'Baja', [('Sube', 'y = 1 está más cerca de θ = 2 que de 3 o 4.'), ('No cambia', 'El dato sí informa sobre la locación.')]),
  ('p', 'Posterior', 'Pr(θ ≥ 3 | y = 1).', '$0.5464$', [('$0.6$', 'Esa es la priori.'), ('$0.4536$', 'Ese es Pr(θ = 2).')]),
  ('r', 'Predictiva', 'Para una observación nueva.', '$\\sum_\\theta f(\\tilde y\\mid\\theta)\\,f(\\theta\\mid y)$', [('$\\sum_\\theta f(\\tilde y\\mid\\theta)\\,f(\\theta)$', 'Usa la posterior, no la priori.'), ('$\\int f(\\tilde y\\mid\\theta)\\,f(\\theta\\mid y)\\,d\\theta$', 'θ solo toma tres valores: se suma.')]),
 ],
 'Pregunta 6:': [
  ('f', 'Dist. fundamental', 'Laplace con σ = 2.', '$\\tfrac14 e^{-|y-\\mu|/2}$', [('$\\tfrac12 e^{-|y-\\mu|/2}$', 'La constante es 1/(2σ).'), ('$\\tfrac14 e^{-(y-\\mu)^2/2}$', 'La Laplace lleva valor absoluto, no cuadrado.')]),
  ('p', 'Posterior', 'Pr(μ ≥ 2 | y = 3).', '$0.6961$', [('$0.5$', 'Esa es la priori Pr(μ ≥ 2).'), ('$0.4957$', 'Ese es solo Pr(μ = 3): falta μ = 2.')]),
  ('r', 'Predictiva', 'Para una observación nueva.', '$\\sum_\\mu \\tfrac14 e^{-|\\tilde y-\\mu|/2}f(\\mu\\mid y)$', [('$\\tfrac14 e^{-|\\tilde y-y|/2}$', 'La predictiva promedia sobre μ, no usa y como locación.'), ('$\\sum_\\mu \\tfrac14 e^{-|\\tilde y-\\mu|/2}f(\\mu)$', 'Usa la posterior.')]),
 ],
 'Pregunta 7:': [
  ('f', 'Dist. fundamental', 'Weibull con forma α y escala 2.', '$\\dfrac{\\alpha}{2^\\alpha}y^{\\alpha-1}e^{-(y/2)^\\alpha}$', [('$\\dfrac{\\alpha}{2}y^{\\alpha-1}e^{-(y/2)^\\alpha}$', 'La escala va elevada a α.'), ('$\\dfrac{\\alpha}{2^\\alpha}y^{\\alpha-1}e^{-y^\\alpha/2}$', 'Se eleva y/2 completo.')]),
  ('p', 'Posterior', '¿Qué operación da la posterior de cada α?', 'Fundamental × priori, entre la suma de los tres productos', [('Fundamental entre la suma de las fundamentales', 'Falta la priori.'), ('Priori entre la suma de las prioris', 'Falta el dato.')]),
  ('p', 'Probabilidad pedida', 'Pr(3 ≤ α ≤ 6 | y = 1).', '$0.7754$', [('$0.5$', 'Esa es la priori.'), ('$0.5015$', 'Ese es solo α = 5: α = 3 también entra.')]),
 ],
 'Pregunta 8:': [
  ('f', 'Dist. fundamental', '¿Cómo se genera una observación?', '$f(y\\mid\\theta)=\\dfrac1\\theta e^{-y/\\theta}$', [('$f(y\\mid\\theta)=\\theta e^{-\\theta y}$', 'Esa es la exponencial con θ como tasa. Aquí θ es la media.'), ('$f(y\\mid\\theta)=\\dfrac1\\theta e^{-\\theta y}$', 'En el exponente va y dividido entre θ.')]),
  ('v', 'Verosimilitud', 'Junta las n observaciones.', '$L(\\theta\\mid\\y)=\\theta^{-n}e^{-\\sum y_i/\\theta}$', [('$L(\\theta\\mid\\y)=\\theta^{-1}e^{-\\sum y_i/\\theta}$', 'El 1/θ aparece n veces, no una.'), ('$L(\\theta\\mid\\y)=\\theta^{-n}e^{-\\prod y_i/\\theta}$', 'Al multiplicar exponenciales, los exponentes se suman.')]),
  ('a', 'Dist. a priori', '¿Cuál es el núcleo de la priori?', '$f(\\theta)\\propto\\theta^{-(\\alpha+1)}e^{-\\beta/\\theta}$', [('$f(\\theta)\\propto\\theta^{\\alpha-1}e^{-\\beta\\theta}$', 'Ese es el núcleo de la Gamma, y la priori es gamma inversa.'), ('$f(\\theta)\\propto\\theta^{-(\\alpha-1)}e^{-\\beta/\\theta}$', 'En la gamma inversa el exponente es −(α+1).')]),
  ('p', 'Dist. posterior', 'Multiplica verosimilitud por priori. ¿Qué queda?', '$\\theta\\mid\\y\\sim\\mathcal{GI}(\\alpha+n,\\;\\beta+\\sum y_i)$', [('$\\theta\\mid\\y\\sim\\mathcal{GI}(\\alpha+n+1,\\;\\beta+\\sum y_i)$', 'El +1 ya forma parte de la forma −(a+1): no va dentro de a.'), ('$\\theta\\mid\\y\\sim\\mathcal{G}(\\alpha+n,\\;\\beta+\\sum y_i)$', 'El núcleo tiene θ en el denominador del exponente: es gamma inversa.')]),
  ('r', 'Predictiva', 'Integra la fundamental de ỹ contra la posterior.', '$f(\\tilde y\\mid\\y)=\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}}{(\\tilde y+\\beta_n)^{\\alpha_n+1}}$', [('$f(\\tilde y\\mid\\y)=\\dfrac{\\beta_n^{\\alpha_n}}{(\\tilde y+\\beta_n)^{\\alpha_n+1}}$', 'Falta el αₙ que sale de Γ(αₙ+1)/Γ(αₙ).'), ('$f(\\tilde y\\mid\\y)=\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}}{(\\tilde y+\\beta_n)^{\\alpha_n}}$', 'La integral tiene a = αₙ+1, así que el exponente es αₙ+1.')]),
  ('r', 'Cambio de variable', 'Con w̃ = ỹ + βₙ, ¿qué distribución tiene w̃?', '$\\text{Pareto}(\\alpha_n,\\beta_n),\\;\\tilde w>\\beta_n$', [('$\\text{Pareto}(\\alpha_n+1,\\beta_n),\\;\\tilde w>\\beta_n$', 'La Pareto(a,b) tiene w^(a+1) en el denominador: a es αₙ.'), ('$\\text{Pareto}(\\alpha_n,\\beta_n),\\;\\tilde w>0$', 'Como ỹ > 0, w̃ empieza en βₙ.')]),
 ],
 'Pregunta 9:': [
  ('v', 'Verosimilitud', 'Sin constantes.', '$\\theta^{nk}e^{-\\theta\\sum y_i}$', [('$\\theta^{n}e^{-\\theta\\sum y_i}$', 'Cada observación aporta θ elevado a k.'), ('$\\theta^{k}e^{-n\\theta\\sum y_i}$', 'Son n observaciones, y la suma ya las recoge.')]),
  ('p', 'Dist. posterior', 'Con priori Gamma(α, β).', '$\\mathcal G(\\alpha+nk,\\;\\beta+\\sum y_i)$', [('$\\mathcal G(\\alpha+n,\\;\\beta+\\sum y_i)$', 'Falta la k.'), ('$\\mathcal G(\\alpha+nk,\\;\\beta+n)$', 'Junto a θ quedó la suma de los datos.')]),
  ('r', 'Predictiva', 'Después de integrar.', '$\\dfrac{\\Gamma(\\alpha_n+k)}{\\Gamma(k)\\Gamma(\\alpha_n)}\\dfrac{\\beta_n^{\\alpha_n}\\tilde y^{k-1}}{(\\tilde y+\\beta_n)^{\\alpha_n+k}}$', [('$\\dfrac{\\Gamma(\\alpha_n+k)}{\\Gamma(\\alpha_n)}\\dfrac{\\beta_n^{\\alpha_n}}{(\\tilde y+\\beta_n)^{\\alpha_n+k}}$', 'Lo que no tenía θ sale de la integral: no se pierde.'), ('$\\dfrac{\\Gamma(\\alpha_n+k)}{\\Gamma(k)\\Gamma(\\alpha_n)}\\dfrac{\\beta_n^{\\alpha_n}\\tilde y^{k-1}}{(\\tilde y+\\beta_n)^{\\alpha_n}}$', 'La integral tiene a = αₙ + k.')]),
  ('r', 'Cambio de variable', 'Distribución de w̃.', '$F(2k,\\,2\\alpha_n)$', [('$F(k,\\,\\alpha_n)$', 'Los grados de libertad van duplicados.'), ('$F(2\\alpha_n,\\,2k)$', 'El orden es (numerador, denominador): primero 2k.')]),
 ],
 'Pregunta 10:': [
  ('v', 'Verosimilitud', 'Sin constantes.', '$\\theta^{3n/2}e^{-\\theta\\sum y_i^2/2}$', [('$\\theta^{3/2}e^{-\\theta\\sum y_i^2/2}$', 'Cada observación aporta θ elevado a 3/2.'), ('$\\theta^{3n/2}e^{-\\theta(\\sum y_i)^2/2}$', 'Se suman los cuadrados, no se eleva la suma.')]),
  ('p', 'Dist. posterior', 'Con priori Gamma(α, β).', '$\\mathcal G\\left(\\alpha+\\tfrac{3n}2,\\;\\beta+\\tfrac12\\sum y_i^2\\right)$', [('$\\mathcal{GI}\\left(\\alpha+\\tfrac{3n}2,\\;\\beta+\\tfrac12\\sum y_i^2\\right)$', 'θ multiplica en el exponente: es Gamma.'), ('$\\mathcal G\\left(\\alpha+\\tfrac{3n}2,\\;\\beta+\\sum y_i^2\\right)$', 'Falta el ½.')]),
  ('r', 'Predictiva', '¿Qué exponente queda en el denominador (βₙ + ỹ²/2)?', '$\\alpha_n+\\tfrac32$', [('$\\alpha_n+1$', 'La fundamental aporta θ elevado a 3/2.'), ('$\\alpha_n$', 'La integral suma lo que aporta la fundamental.')]),
  ('r', 'Cambio de variable', 'Distribución de w̃.', '$F(3,\\,2\\alpha_n)$', [('$F(2,\\,2\\alpha_n)$', 'El primer grado de libertad viene del 3/2: es 3.'), ('$F(3,\\,\\alpha_n)$', 'El segundo es 2αₙ.')]),
 ],
 'Pregunta 11:': [
  ('v', 'Verosimilitud', 'Sin constantes.', '$\\theta^{-n}e^{-\\sum|y_i|/\\theta}$', [('$\\theta^{-n}e^{-|\\sum y_i|/\\theta}$', 'Se suman los valores absolutos.'), ('$\\theta^{-1}e^{-\\sum|y_i|/\\theta}$', 'Son n factores 1/θ.')]),
  ('p', 'Dist. posterior', 'Con priori gamma inversa.', '$\\mathcal{GI}(\\alpha+n,\\;\\beta+\\sum|y_i|)$', [('$\\mathcal{GI}(\\alpha+n,\\;\\beta+\\sum y_i)$', 'Falta el valor absoluto.'), ('$\\mathcal{GI}(\\alpha+2n,\\;\\beta+\\sum|y_i|)$', 'El 2 es constante; solo importa la potencia de θ.')]),
  ('r', 'Predictiva', 'Para una observación.', '$\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}}{2(|\\tilde y|+\\beta_n)^{\\alpha_n+1}}$', [('$\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}}{(|\\tilde y|+\\beta_n)^{\\alpha_n+1}}$', 'Falta el ½ de la fundamental.'), ('$\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}}{2(\\tilde y+\\beta_n)^{\\alpha_n+1}}$', 'Con ỹ negativo necesitas el valor absoluto.')]),
  ('r', 'Cambio de variable', '¿Por qué desaparece el ½?', 'Porque ỹ y −ỹ dan el mismo w̃ y se suman las dos ramas', [('Porque el jacobiano vale 2', 'El jacobiano de cada rama vale 1.'), ('Porque el ½ no depende de θ', 'Ya es la predictiva: aquí no se puede descartar ninguna constante.')]),
 ],
 'Pregunta 12:': [
  ('v', 'Verosimilitud', 'Sin constantes.', '$\\sigma^{-n}e^{-\\sum y_i^2/(2\\sigma)}$', [('$\\sigma^{-2n}e^{-\\sum y_i^2/(2\\sigma)}$', 'Aquí σ va sin cuadrado: cada dato aporta σ a la −1.'), ('$\\sigma^{-n}e^{-\\sum y_i/(2\\sigma)}$', 'En el exponente van los cuadrados.')]),
  ('p', 'Dist. posterior', 'Con priori gamma inversa.', '$\\mathcal{GI}\\left(\\alpha+n,\\;\\beta+\\tfrac12\\sum y_i^2\\right)$', [('$\\mathcal{GI}\\left(\\alpha+n,\\;\\beta+\\sum y_i^2\\right)$', 'Falta el ½.'), ('$\\mathcal{G}\\left(\\alpha+n,\\;\\beta+\\tfrac12\\sum y_i^2\\right)$', 'σ está en el denominador del exponente.')]),
  ('r', 'Predictiva', 'Para una observación.', '$\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}\\,\\tilde y}{(\\tilde y^2/2+\\beta_n)^{\\alpha_n+1}}$', [('$\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}}{(\\tilde y^2/2+\\beta_n)^{\\alpha_n+1}}$', 'Falta la ỹ que salió de la integral.'), ('$\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}\\,\\tilde y}{(\\tilde y^2+\\beta_n)^{\\alpha_n+1}}$', 'El exponente de la fundamental es y²/(2σ).')]),
  ('r', 'Primer cambio de variable', 'Distribución de w̃ = ỹ²/2 + βₙ.', '$\\text{Pareto}(\\alpha_n,\\beta_n)$', [('$\\mathcal{GI}(\\alpha_n,\\beta_n)$', 'No hay exponencial: es una potencia de w̃.'), ('$\\text{Pareto}(\\alpha_n+1,\\beta_n)$', 'El denominador es w̃^(a+1), así que a = αₙ.')]),
  ('r', 'Segundo cambio de variable', 'Distribución de z̃.', '$F(2,\\,2\\alpha_n)$', [('$F(1,\\,\\alpha_n)$', 'Los grados de libertad van duplicados.'), ('$F(2\\alpha_n,\\,2)$', 'El orden está invertido.')]),
 ],
 'Pregunta 13:': [
  ('v', 'Verosimilitud', 'Sin constantes.', '$\\theta^{-nm}e^{-m\\sum y_i^2/\\theta}$', [('$\\theta^{-m}e^{-m\\sum y_i^2/\\theta}$', 'Cada observación aporta θ a la −m.'), ('$\\theta^{-nm}e^{-\\sum y_i^2/\\theta}$', 'La m también está en el exponente.')]),
  ('p', 'Dist. posterior', 'Con priori gamma inversa.', '$\\mathcal{GI}(\\alpha+nm,\\;\\beta+m\\sum y_i^2)$', [('$\\mathcal{GI}(\\alpha+n,\\;\\beta+m\\sum y_i^2)$', 'Falta la m en el primer parámetro.'), ('$\\mathcal{GI}(\\alpha+nm,\\;\\beta+\\sum y_i^2)$', 'Falta la m en el segundo.')]),
  ('r', 'Predictiva', '¿Qué denominador queda?', '$(m\\tilde y^2+\\beta_n)^{\\alpha_n+m}$', [('$(m\\tilde y^2+\\beta_n)^{\\alpha_n+1}$', 'La fundamental aporta θ a la −m, no a la −1.'), ('$(\\tilde y^2+\\beta_n)^{\\alpha_n+m}$', 'La m acompaña a ỹ².')]),
  ('r', 'Cambio de variable', 'Distribución de w̃.', '$F(2m,\\,2\\alpha_n)$', [('$F(m,\\,\\alpha_n)$', 'Los grados de libertad van duplicados.'), ('$F(2\\alpha_n,\\,2m)$', 'El orden está invertido.')]),
 ],
 'Pregunta 14:': [
  ('f', 'Dist. fundamental', 'La unidad i tiene exposición tᵢ.', '$y_i\\mid\\theta\\sim\\mathcal P(t_i\\theta)$', [('$y_i\\mid\\theta\\sim\\mathcal P(\\theta)$', 'Falta la exposición en la media.'), ('$y_i\\mid\\theta\\sim\\mathcal P(\\theta/t_i)$', 'A más exposición, más eventos esperados.')]),
  ('v', 'Verosimilitud', 'Sin constantes.', '$\\theta^{\\sum y_i}e^{-\\theta\\sum t_i}$', [('$\\theta^{\\sum y_i}e^{-n\\theta}$', 'Las medias son distintas: se suman las tᵢ.'), ('$\\theta^{\\sum t_i}e^{-\\theta\\sum y_i}$', 'Están intercambiados.')]),
  ('p', 'Dist. posterior', 'Con priori Gamma(α, β).', '$\\mathcal G(\\alpha+\\sum y_i,\\;\\beta+\\sum t_i)$', [('$\\mathcal G(\\alpha+\\sum y_i,\\;\\beta+n)$', 'Eso vale si todas las tᵢ fueran 1.'), ('$\\mathcal G(\\alpha+\\sum t_i,\\;\\beta+\\sum y_i)$', 'Los datos van con la forma.')]),
 ],
 'Pregunta 15:': [
  ('v', 'Verosimilitud', 'Sin constantes.', '$\\theta^{\\sum y_i}(1-\\theta)^{\\sum(N_i-y_i)}$', [('$\\theta^{\\sum y_i}(1-\\theta)^{n-\\sum y_i}$', 'Cada observación tiene Nᵢ ensayos, no uno.'), ('$\\theta^{\\sum y_i}(1-\\theta)^{\\sum N_i}$', 'En el segundo exponente van los fracasos.')]),
  ('a', 'Dist. a priori', 'Núcleo de la Beta.', '$\\theta^{\\alpha-1}(1-\\theta)^{\\beta-1}$', [('$\\theta^{\\alpha}(1-\\theta)^{\\beta}$', 'Los exponentes llevan −1.'), ('$\\theta^{\\alpha-1}e^{-\\beta\\theta}$', 'Ese es el núcleo de la Gamma.')]),
  ('p', 'Dist. posterior', 'Junta los dos núcleos.', '$\\mathcal{BE}\\left(\\alpha+\\sum y_i,\\;\\beta+\\sum(N_i-y_i)\\right)$', [('$\\mathcal{BE}\\left(\\alpha+\\sum y_i,\\;\\beta+\\sum N_i\\right)$', 'El segundo parámetro suma fracasos.'), ('$\\mathcal{BE}\\left(\\alpha+\\sum y_i-1,\\;\\beta+\\sum(N_i-y_i)-1\\right)$', 'El −1 es parte de la forma del núcleo, no del parámetro.')]),
 ],
 'Pregunta 16:': [
  ('v', 'Verosimilitud', 'Sin constantes.', '$(\\sigma^2)^{-n/2}e^{-\\sum(y_i-\\theta)^2/(2\\sigma^2)}$', [('$(\\sigma^2)^{-n}e^{-\\sum(y_i-\\theta)^2/(2\\sigma^2)}$', 'Cada dato aporta σ² a la −½.'), ('$(\\sigma^2)^{-n/2}e^{-(\\sum y_i-\\theta)^2/(2\\sigma^2)}$', 'Se suman los cuadrados de cada diferencia.')]),
  ('p', 'Dist. posterior', 'Con priori gamma inversa.', '$\\mathcal{GI}\\left(\\alpha+\\tfrac n2,\\;\\beta+\\tfrac12\\sum(y_i-\\theta)^2\\right)$', [('$\\mathcal{GI}\\left(\\alpha+n,\\;\\beta+\\tfrac12\\sum(y_i-\\theta)^2\\right)$', 'El primer parámetro suma n/2.'), ('$\\mathcal{GI}\\left(\\alpha+\\tfrac n2,\\;\\beta+\\sum(y_i-\\theta)^2\\right)$', 'Falta el ½.')]),
  ('r', 'Predictiva de una observación', '¿Qué distribución queda?', '$\\mathcal T_{2\\alpha_n}\\left(\\theta,\\;\\beta_n/\\alpha_n\\right)$', [('$\\mathcal N\\left(\\theta,\\;\\beta_n/\\alpha_n\\right)$', 'Al integrar la varianza las colas se hacen más pesadas.'), ('$\\mathcal T_{\\alpha_n}\\left(\\theta,\\;\\beta_n\\right)$', 'Los grados de libertad son 2αₙ y la escala βₙ/αₙ.')]),
  ('r', 'Predictiva de la suma', 'Para m observaciones.', '$\\mathcal T_{2\\alpha_n}\\left(m\\theta,\\;m\\beta_n/\\alpha_n\\right)$', [('$\\mathcal T_{2\\alpha_n}\\left(m\\theta,\\;m^2\\beta_n/\\alpha_n\\right)$', 'Las varianzas de datos independientes se suman: m, no m².'), ('$\\mathcal T_{2m\\alpha_n}\\left(m\\theta,\\;\\beta_n/\\alpha_n\\right)$', 'Los grados de libertad dependen de la posterior, que no cambia.')]),
 ],
 'Pregunta 17:': [
  ('v', 'Verosimilitud', 'Cuida el soporte.', '$\\theta^{-n}I(\\theta>\\omega_n)$', [('$\\theta^{-n}$', 'Falta el indicador: θ debe superar a todos los datos.'), ('$\\theta^{-n}I(\\theta>\\min y_i)$', 'Todos los datos deben ser menores que θ: manda el máximo.')]),
  ('p', 'Dist. posterior', 'Con priori Pareto(α, β).', '$\\text{Pareto}(\\alpha+n,\\;\\max\\{\\beta,\\omega_n\\})$', [('$\\text{Pareto}(\\alpha+n,\\;\\beta+\\omega_n)$', 'Los dos indicadores se cumplen a la vez: es un máximo, no una suma.'), ('$\\text{Pareto}(\\alpha+n,\\;\\min\\{\\beta,\\omega_n\\})$', 'θ debe superar a ambos.')]),
  ('r', 'Predictiva si ỹ < βₙ', '¿Cuánto vale?', '$\\dfrac{\\alpha_n}{(\\alpha_n+1)\\beta_n}$', [('$\\dfrac{1}{\\beta_n}$', 'Falta promediar sobre θ.'), ('$\\dfrac{\\alpha_n\\beta_n^{\\alpha_n}}{(\\alpha_n+1)\\tilde y^{\\alpha_n+1}}$', 'Esa es la de ỹ > βₙ.')]),
  ('n', 'Marginal', '¿Cómo se obtiene f(y)?', 'Con la misma integral, usando la priori en vez de la posterior', [('Con la misma integral, usando la posterior', 'Eso es la predictiva posterior.'), ('Integrando la fundamental respecto de y', 'Hay que integrar sobre θ, contra la priori.')]),
 ],
}
