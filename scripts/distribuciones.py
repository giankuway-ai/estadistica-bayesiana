r"""Recordatorios de distribuciones (tabla de Gelman, con la notación del profesor).

En los .md se escribe un bloque así, y aquí se convierte en el recuadro:

    :::dist
    Fundamental @ P @ y\mid\lambda @ \lambda
    A priori @ G @ \lambda @ \alpha @ \beta
    :::
"""
import re

# clave: (nombre, notación, densidad, dominio, momentos, en_gelman)
# «v» es la variable; «a», «b», «c» los parámetros y «(a)» el parámetro como base de potencia
D = {
 'B':  ('Bernoulli (es la Binomial con n = 1)', r'\mathcal B(«a»)', r'«(a)»^{«v»}\,(1-«a»)^{1-«v»}', r'«v»\in\{0,1\}', r'E=«a»,\;\;Var=«a»(1-«a»)', True),
 'BI': ('Binomial', r'\mathcal{BI}(«a»,\,«b»)', r'\binom{«a»}{«v»}«(b)»^{«v»}(1-«b»)^{«a»-«v»}', r'«v»=0,1,\dots,«a»', r'E=«a»\,«b»,\;\;Var=«a»\,«b»(1-«b»)', True),
 'P':  ('Poisson', r'\mathcal P(«a»)', r'\frac{«(a)»^{«v»}\,e^{-«a»}}{«v»!}', r'«v»=0,1,2,\dots', r'E=«a»,\;\;Var=«a»', True),
 'E':  ('Exponencial', r'\mathcal E(«a»)', r'«a»\,e^{-«a»\,«v»}', r'«v»>0', r'E=\frac{1}{«a»},\;\;Var=\frac{1}{«(a)»^2},\;\;Moda=0', True),
 'G':  ('Gamma', r'\mathcal G(«a»,\,«b»)', r'\frac{«(b)»^{«a»}}{\Gamma(«a»)}\,«v»^{«a»-1}e^{-«b»\,«v»}', r'«v»>0', r'E=\frac{«a»}{«b»},\;\;Var=\frac{«a»}{«(b)»^2},\;\;Moda=\frac{«a»-1}{«b»}', True),
 'GI': ('Gamma inversa', r'\mathcal{GI}(«a»,\,«b»)', r'\frac{«(b)»^{«a»}}{\Gamma(«a»)}\,«v»^{-(«a»+1)}e^{-«b»/«v»}', r'«v»>0', r'E=\frac{«b»}{«a»-1},\;\;Var=\frac{«(b)»^2}{(«a»-1)^2(«a»-2)},\;\;Moda=\frac{«b»}{«a»+1}', True),
 'BE': ('Beta', r'\mathcal{BE}(«a»,\,«b»)', r'\frac{\Gamma(«a»+«b»)}{\Gamma(«a»)\Gamma(«b»)}\,«v»^{«a»-1}(1-«v»)^{«b»-1}', r'0\le «v»\le1', r'E=\frac{«a»}{«a»+«b»},\;\;Var=\frac{«a»\,«b»}{(«a»+«b»)^2(«a»+«b»+1)},\;\;Moda=\frac{«a»-1}{«a»+«b»-2}', True),
 'N':  ('Normal (el segundo parámetro es la varianza)', r'\mathcal N(«a»,\,«b»)', r'\frac{1}{\sqrt{2\pi\,«b»}}\exp\left\{-\frac{(«v»-«a»)^2}{2\,«b»}\right\}', r'«v»\in\mathbb R', r'E=Moda=«a»,\;\;Var=«b»', True),
 'T':  ('t de Student (el último parámetro es la escala al cuadrado)', r'\mathcal T_{«a»}(«b»,\,«c»^2)', r'\frac{\Gamma\left(\frac{«a»+1}{2}\right)}{\Gamma\left(\frac{«a»}{2}\right)\sqrt{«a»\pi}\;«c»}\left(1+\frac{1}{«a»}\left(\frac{«v»-«b»}{«c»}\right)^2\right)^{-(«a»+1)/2}', r'«v»\in\mathbb R', r'E=Moda=«b»,\;\;Var=\frac{«a»}{«a»-2}«(c)»^2', True),
 'U':  ('Uniforme', r'\mathcal U(«a»,\,«b»)', r'\frac{1}{«b»-«a»}', r'«a»\le «v»\le «b»', r'E=\frac{«a»+«b»}{2},\;\;Var=\frac{(«b»-«a»)^2}{12}', True),
 'BN': ('Binomial negativa', r'\mathcal{BN}(«a»,\,«b»)', r'\binom{«v»+«a»-1}{«a»-1}\left(\frac{«b»}{«b»+1}\right)^{«a»}\left(\frac{1}{«b»+1}\right)^{«v»}', r'«v»=0,1,2,\dots', r'E=\frac{«a»}{«b»},\;\;Var=\frac{«a»}{«(b)»^2}(«b»+1)', True),
 'BB': ('Beta-binomial', r'\mathcal{BB}(«a»,\,«b»,\,«c»)', r'\frac{\Gamma(«a»+1)}{\Gamma(«v»+1)\Gamma(«a»-«v»+1)}\cdot\frac{\Gamma(«b»+«v»)\Gamma(«a»+«c»-«v»)}{\Gamma(«b»+«c»+«a»)}\cdot\frac{\Gamma(«b»+«c»)}{\Gamma(«b»)\Gamma(«c»)}', r'«v»=0,1,\dots,«a»', r'E=«a»\frac{«b»}{«b»+«c»}', True),
 'La': ('Laplace (doble exponencial)', r'\text{Laplace}(«a»,\,«b»)', r'\frac{1}{2\,«b»}\exp\left\{-\frac{|«v»-«a»|}{«b»}\right\}', r'«v»\in\mathbb R', r'E=Moda=«a»,\;\;Var=2\,«(b)»^2', True),
 'Lo': ('Logística', r'\text{Logística}(«a»,\,«b»)', r'\frac{\exp\left\{-\frac{«v»-«a»}{«b»}\right\}}{«b»\left(1+\exp\left\{-\frac{«v»-«a»}{«b»}\right\}\right)^2}', r'«v»\in\mathbb R', r'E=Moda=«a»,\;\;Var=\tfrac13«(b)»^2\pi^2', True),
 'W':  ('Weibull (forma, escala)', r'\text{Weibull}(«a»,\,«b»)', r'\frac{«a»}{«(b)»^{«a»}}\,«v»^{«a»-1}\exp\left\{-\left(\frac{«v»}{«b»}\right)^{«a»}\right\}', r'«v»>0', r'E=«b»\,\Gamma\left(1+\frac{1}{«a»}\right)', True),
 'M':  ('Multinomial', r'M(«a»,\,\underline{\theta})', r'\frac{«a»!}{y_1!\cdots y_k!}\,\theta_1^{y_1}\cdots\theta_k^{y_k}', r'\sum_j y_j=«a»', r'E[y_j]=«a»\,\theta_j', True),
 'D':  ('Dirichlet', r'D(«a»)', r'\frac{\Gamma\left(\sum_j «a»\right)}{\prod_j\Gamma(«a»)}\prod_{j=1}^k\theta_j^{«a»-1}', r'\theta_j>0,\;\sum_j\theta_j=1', r'E[\theta_j]=\alpha_j/\alpha_0', True),
 'NX': ('Normal chi-cuadrado inversa de escala', r'N\chi^2\left(\mu_{«a»},\,\sigma^2/k_{«a»},\,\nu_{«a»},\,\sigma_{«a»}^2\right)', r'\mathcal N\left(\mu\,\Big|\,\mu_{«a»},\frac{\sigma^2}{k_{«a»}}\right)\times\chi^2\text{-inv}\left(\sigma^2\,\Big|\,\nu_{«a»},\sigma_{«a»}^2\right)', r'\mu\in\mathbb R,\;\sigma^2>0', r'', False),
 'CI': ('Chi-cuadrado inversa escalada (grados de libertad, escala)', r'\chi^2\text{-inv}(«a»,\,«b»)', r'\frac{(«a»/2)^{«a»/2}}{\Gamma(«a»/2)}\,(«b»)^{«a»/2}\,«v»^{-(«a»/2+1)}\,e^{-«a»\,«b»/(2\,«v»)}', r'«v»>0', r'E=\frac{«a»}{«a»-2}«b»', True),
 'PA': ('Pareto', r'\text{Pareto}(«a»,\,«b»)', r'\frac{«a»\,«(b)»^{«a»}}{«v»^{«a»+1}}', r'«v»>«b»', r'E=\frac{«a»\,«b»}{«a»-1}\;(«a»>1),\;\;Moda=«b»', False),
 'F':  ('Fisher', r'F(«a»,\,«b»)', r'\frac{\Gamma\left(\frac{«a»+«b»}{2}\right)}{\Gamma\left(\frac{«a»}{2}\right)\Gamma\left(\frac{«b»}{2}\right)}\left(\frac{«a»}{«b»}\right)^{«a»/2}«v»^{«a»/2-1}\left(1+\frac{«a»}{«b»}«v»\right)^{-(«a»+«b»)/2}', r'«v»>0', r'E=\frac{«b»}{«b»-2}\;(«b»>2)', False),
}

def _compuesto(x):
    """True si hay una suma o resta fuera de llaves: al meterla en una fórmula va entre paréntesis."""
    while re.search(r'\{[^{}]*\}', x):
        x = re.sub(r'\{[^{}]*\}', '', x)
    return bool(re.search(r'[+]|(?<=.)-', x))

def _poner(plantilla, v, ps, agrupa=False):
    for letra, x in zip('abc', ps):
        if agrupa:  # donde ya hay llaves o paréntesis no hace falta agrupar
            plantilla = plantilla.replace(f'^{{«{letra}»}}', f'^{{{x}}}').replace(f'\\Gamma(«{letra}»)', f'\\Gamma({x})')
        base = rf'\left({x}\right)' if re.search(r'[+\-/ ]', x) else x
        plantilla = plantilla.replace(f'«({letra})»', base).replace(f'«{letra}»', rf'\left({x}\right)' if agrupa and _compuesto(x) else x)
    if '^' in v:  # p. ej. sigma al cuadrado: al elevarla va entre paréntesis
        plantilla = plantilla.replace('«v»^', rf'\left({v}\right)^')
    plantilla = plantilla.replace('«v»', v)
    # el cuadrado de una raíz se escribe sin raíz
    plantilla = re.sub(r'\\left\(\\sqrt\{([^{}]+)\}\\right\)\^2|\\sqrt\{([^{}]+)\}\^2', lambda m: m[1] or m[2], plantilla)
    return plantilla

def _bloque(cuerpo):
    cuerpo, cerca, codigo = cuerpo.partition('```')
    lineas = [l for l in cuerpo.strip().split('\n') if l]
    titulo = 'lo que se usa' if any(l.startswith(('= ', '~ ')) for l in lineas) else 'distribuciones que se usan'
    out = [f'**📌 Recordatorio: {titulo}**'] if lineas else []
    for linea in lineas:
        if linea.startswith('~ '):  # aviso sobre el código
            out.append('**💻 Código:** ' + linea[2:])
            continue
        if linea.startswith('= '):  # fórmula o definición: «= título @ latex»
            nom, formula = linea[2:].split(' @ ', 1)
            out += [f'**{nom}**', f'$${formula}$$']
            continue
        rol, clave, izq, *ps = [c.strip() for c in linea.split(' @ ')]
        momentos = rol.endswith('+E')  # esperanza, varianza y moda solo si el profesor las pide
        rol = rol.removesuffix('+E').strip()
        nombre, nota, dens, dom, mom, gelman = D[clave]
        v = izq.split(r'\mid')[0].strip()
        fuera = '' if gelman else ' · *no está en la lista de Gelman*'
        texto = _poner(dens, v, ps, agrupa=True)
        if clave == 'BN' and _compuesto(ps[0]):  # con parámetros largos no entra en el celular
            texto = texto.replace(r'\left(\frac{1}{', r'\\\times\left(\frac{1}{')
            texto = texto.replace(r'\left(\frac{', r'\\\times\left(\frac{', 1)
        if clave == 'BB':  # un cociente por línea
            texto = texto.replace(r'\cdot', r'\\\times ')
        out.append(f'**{rol}:** ${izq}\\sim {_poner(nota, v, ps)}$ · {nombre}{fuera}')
        # el dominio va debajo: en el celular no entran en una línea
        out.append(f'$$\\begin{{gathered}}f({izq})={texto}\\\\{_poner(dom, v, ps)}\\end{{gathered}}$$')
        if momentos:
            out.append(f'${_poner(mom, v, ps)}$')
    if cerca:
        out += ['**💻 Código: el del profesor, para adaptarlo**', cerca + codigo.strip()]
    return '\n'.join(('> ' + p).rstrip() for p in '\n\n'.join(out).split('\n'))

def _paso(m):
    """:::paso <color> <título>, con líneas «? qué queremos» y «+ renglón»."""
    color, titulo, cuerpo = m[1], m[2], m[3]
    out, k, codigo = [f'**§{color} {titulo}**'], 0, None
    for linea in cuerpo.strip().split('\n'):
        if linea.startswith('```') or codigo is not None:
            codigo = [linea] if codigo is None else codigo + [linea]
            if len(codigo) > 1 and linea.startswith('```'):
                out.append('\n'.join(codigo)); codigo = None
        elif linea.startswith('? '):
            out.append('**Qué queremos:** ' + linea[2:])
        elif linea.startswith('+ '):
            out.append(f'{"①②③④⑤⑥⑦⑧⑨⑩⑪⑫"[k]} {linea[2:]}')
            k += 1
        elif linea:
            out.append(linea)
    return '\n'.join(('> ' + p).rstrip() for p in '\n\n'.join(out).split('\n'))

def expandir(texto):
    texto = re.sub(r'(?ms)^:::paso (\w) ([^\n]+)\n(.*?)\n:::$', _paso, texto)
    return re.sub(r'(?ms)^:::dist\n(.*?)\n:::$', lambda m: _bloque(m[1]), texto)
