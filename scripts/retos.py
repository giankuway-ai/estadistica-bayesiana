r"""Preguntas para resolver uno mismo. La clave es el comienzo del título del apartado.

Cada paso: (color, nombre, consigna, correcta, [(incorrecta, por qué), ...])
"""
RETOS = {
 'Pregunta 8:': [
  ('f', 'Dist. fundamental', '¿Cómo se genera una observación?',
   r'$f(y\mid\theta)=\dfrac1\theta e^{-y/\theta}$',
   [(r'$f(y\mid\theta)=\theta e^{-\theta y}$', 'Esa es la exponencial con θ como tasa. Aquí θ es la media.'),
    (r'$f(y\mid\theta)=\dfrac1\theta e^{-\theta y}$', 'En el exponente va y dividido entre θ.')]),
  ('v', 'Verosimilitud', 'Junta las n observaciones.',
   r'$L(\theta\mid\y)=\theta^{-n}e^{-\sum y_i/\theta}$',
   [(r'$L(\theta\mid\y)=\theta^{-1}e^{-\sum y_i/\theta}$', 'El 1/θ aparece n veces, no una.'),
    (r'$L(\theta\mid\y)=\theta^{-n}e^{-\prod y_i/\theta}$', 'Al multiplicar exponenciales, los exponentes se suman.')]),
  ('a', 'Dist. a priori', '¿Cuál es el núcleo de la priori?',
   r'$f(\theta)\propto\theta^{-(\alpha+1)}e^{-\beta/\theta}$',
   [(r'$f(\theta)\propto\theta^{\alpha-1}e^{-\beta\theta}$', 'Ese es el núcleo de la Gamma, y la priori es gamma inversa.'),
    (r'$f(\theta)\propto\theta^{-(\alpha-1)}e^{-\beta/\theta}$', 'En la gamma inversa el exponente es −(α+1).')]),
  ('p', 'Dist. posterior', 'Multiplica verosimilitud por priori. ¿Qué queda?',
   r'$\theta\mid\y\sim\mathcal{GI}(\alpha+n,\;\beta+\sum y_i)$',
   [(r'$\theta\mid\y\sim\mathcal{GI}(\alpha+n+1,\;\beta+\sum y_i)$', 'El +1 ya forma parte de la forma −(a+1): no va dentro de a.'),
    (r'$\theta\mid\y\sim\mathcal{G}(\alpha+n,\;\beta+\sum y_i)$', 'El núcleo tiene θ en el denominador del exponente: es gamma inversa.')]),
  ('r', 'Predictiva', 'Integra la fundamental de ỹ contra la posterior.',
   r'$f(\tilde y\mid\y)=\dfrac{\alpha_n\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}}$',
   [(r'$f(\tilde y\mid\y)=\dfrac{\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n+1}}$', 'Falta el αₙ que sale de Γ(αₙ+1)/Γ(αₙ).'),
    (r'$f(\tilde y\mid\y)=\dfrac{\alpha_n\beta_n^{\alpha_n}}{(\tilde y+\beta_n)^{\alpha_n}}$', 'La integral tiene a = αₙ+1, así que el exponente es αₙ+1.')]),
  ('r', 'Cambio de variable', 'Con w̃ = ỹ + βₙ, ¿qué distribución tiene w̃?',
   r'$\text{Pareto}(\alpha_n,\beta_n),\;\tilde w>\beta_n$',
   [(r'$\text{Pareto}(\alpha_n+1,\beta_n),\;\tilde w>\beta_n$', 'La Pareto(a,b) tiene w^(a+1) en el denominador: a es αₙ.'),
    (r'$\text{Pareto}(\alpha_n,\beta_n),\;\tilde w>0$', 'Como ỹ > 0, w̃ empieza en βₙ.')]),
 ],
}
