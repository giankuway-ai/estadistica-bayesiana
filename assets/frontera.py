"""Bayes e inteligencia artificial, solo con papers: genera bayes-ia.svg y bayes-ia-celular.svg. Uso: python3 assets/frontera.py

Cada paper se verificó en arXiv o Crossref. Ficha: (año, quién, dos líneas).
"""
from pathlib import Path

TXT, GRIS, FONDO, CAJA = '#e6edf3', '#a3acb7', '#0d1117', '#161b22'
EPOCAS = ['Los inicios', '2016 a 2020', '2021 a 2024', '2025 y 2026', 'Lo que creen que viene']
LINEAS = [
    ('#c084fc', 'Redes neuronales bayesianas', 'los pesos de la red tienen priori y posterior', [
        [(1992, 'MacKay', 'Una red con priori', 'sobre sus pesos'), (2015, 'Blundell; Gal', 'Aproximar la posterior', 'al entrenar la red')],
        [(2016, 'Lakshminarayanan', 'Varias redes juntas', 'para medir la duda'), (2020, 'Wenzel', 'Crítica: esa posterior', 'predice peor')],
        [(2021, 'Izmailov ◆', 'La comprueban con HMC:', 'funciona, con límites'), (2024, 'Papamarkou', 'La IA a gran escala', 'necesita a Bayes')],
        [(2026, 'Sommer', 'Muestrear ya cuesta lo', 'mismo que optimizar')],
        [(2026, 'Sommer', 'Muestrear reemplazará', 'a optimizar')]]),
    ('#22d3ee', 'Generar datos y calcular posteriores', 'una red aprende a hacer la inferencia', [
        [(2013, 'Kingma ◆', 'Autocodificador', 'variacional (VAE)')],
        [(2019, 'Cranmer ◆', 'Inferir solo con un', 'simulador'), (2020, 'Radev ◆', 'BayesFlow: entrenar una', 'vez, inferir muchas')],
        [(2021, 'Müller ◆', 'Un transformer imita', 'la posterior (PFN)')],
        [(2025, 'Hollmann', 'TabPFN: tablas chicas', 'sin entrenar de nuevo'), (2026, 'Parnell ◆', 'De minutos de MCMC a', 'menos de un segundo')],
        [(2024, 'Papamarkou', 'Unir modelos gigantes', 'con inferencia bayesiana')]]),
    ('#4ade80', 'Modelos de lenguaje', '¿actualizan sus creencias como dice Bayes?', [
        [],
        [],
        [(2021, 'Xie', 'Aprender del ejemplo es', 'Bayes sin decirlo'), (2024, 'Falck', 'Lo ponen a prueba:', 'no es bayesiano')],
        [(2026, 'Qiu', 'Fallan, pero se les puede', 'enseñar a actualizar'), (2026, 'Zou', '¿Dan buenas prioris?', 'A veces')],
        [(2025, 'Bengio', 'Una IA que explica y', 'duda, en vez de actuar')]]),
    ('#fb923c', 'Decidir y actuar', 'elegir el siguiente paso con la posterior', [
        [(2001, 'Thrun', 'Un robot se ubica con', 'el teorema de Bayes'), (2012, 'Snoek', 'Optimización bayesiana:', 'qué probar después')],
        [(2017, 'Russo', 'Muestreo de Thompson', 'para bandits')],
        [],
        [(2026, 'Stenger', 'Diez años de optimización', 'bayesiana en robots'), (2026, 'Vazhentsev', 'Seguir la duda de un', 'agente paso a paso')],
        [(2026, 'Sansoni', 'Medir bien la duda debería', 'ser la meta, no el récord')]]),
    ('#facc15', 'Avances de la propia estadística bayesiana', 'calcular, revisar y comparar mejor', [
        [(1982, 'Dawid ◆', 'Calibración: si dice 80 %,', 'debe acertar 8 de 10'), (2010, 'Chipman ◆', 'BART: sumar árboles', 'con prioris'), (2011, 'Hoffman ◆', 'NUTS: el algoritmo', 'que usa Stan')],
        [(2017, 'Vehtari ◆', 'PSIS-LOO: comparar', 'modelos al predecir'), (2018, 'Talts ◆', 'Comprobar con datos', 'simulados el cálculo'), (2020, 'Gelman ◆', 'El flujo de trabajo', 'bayesiano completo')],
        [(2021, 'Vehtari ◆', 'R-hat corregido: ¿las', 'cadenas convergieron?'), (2023, 'Fong ◆', 'Una posterior sin priori,', 'desde la predictiva')],
        [(2026, 'Vehtari ◆', '¿Cuándo confiar en la', 'validación cruzada?'), (2026, 'Wang ◆', 'Sin priori: intervalos', 'cortos, y un arreglo')],
        [(2026, 'Riha ◆', 'Prioris bien pensadas, en', 'vez de elegir modelo')]]),
]


def t(x, y, s, c=TXT, f=13.5, b=False, a='start'):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"{" font-weight=\"700\"" if b else ""}>{s}</text>'


def ficha(x, y, w, col, p, futuro):
    r = f'fill="{FONDO}" stroke="{col}" stroke-width="1.6"' + (' stroke-dasharray="6 5"' if futuro else '')
    return f'<rect x="{x}" y="{y}" width="{w}" height="72" rx="10" {r}/>' + t(x + 12, y + 22, f"{p[1].removesuffix(' ◆')}, {p[0]}", col, 14, True) + (t(x + w - 12, y + 22, '◆', TXT, 14, a='end') if '◆' in p[1] else '') + t(x + 12, y + 43, p[2]) + t(x + 12, y + 60, p[3])


def guarda(archivo, w, h, s, css=''):
    Path(__file__).with_name(archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n<title>Estadística bayesiana e inteligencia artificial, de 1982 a 2026 y hacia adelante, en papers</title>\n<style>{css}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(s) + '\n</svg>\n', encoding='utf-8')


def escritorio():
    w, x0, cw, g, y = 1120, 28, 206, 8.5, 128
    s = [t(x0, 42, 'Bayes e inteligencia artificial, en papers', TXT, 24, True), t(x0, 70, '◆ mejora la propia estadística bayesiana. En punteado, lo que sus autores creen o proponen, no un resultado.', GRIS, 15)]
    s += [t(x0 + k * (cw + g) + cw / 2, 106, e, GRIS, 15, True, 'middle') for k, e in enumerate(EPOCAS)]
    css, mov = '.luz{opacity:0}', ''
    for i, (col, nom, que, ep) in enumerate(LINEAS):
        n = max(map(len, ep))
        h = 44 + 80 * n
        s += [f'<rect x="{x0-12}" y="{y}" width="{w-2*x0+24}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-opacity=".45"/>', t(x0, y + 24, nom, col, 17, True), t(w - x0, y + 24, que, GRIS, 14.5, a='end'),
              f'<path d="M{x0},{y+36}H{w-x0}" stroke="{col}" stroke-width="2" opacity=".5"/><circle class="luz z{i}" cx="{x0}" cy="{y+36}" r="4" fill="#fff"/>']
        css += f'@keyframes z{i}{{0%{{opacity:0;transform:none}}6%,85%{{opacity:1}}92%,100%{{opacity:0;transform:translateX({w-2*x0}px)}}}}'
        mov += f'.z{i}{{animation:z{i} 9s linear {i*1.2:.1f}s infinite}}'
        for k, ps in enumerate(ep):
            s += [ficha(x0 + k * (cw + g), y + 44 + 80 * j, cw, col, p, k == 4) for j, p in enumerate(ps)]
        y += h + 14
    guarda('bayes-ia.svg', w, y + 4, s, css + f'@media (prefers-reduced-motion:no-preference){{{mov}}}')


def celular():
    w, x0, y = 440, 20, 128
    s = [t(x0, 38, 'Bayes e inteligencia artificial', TXT, 22, True), t(x0, 64, '◆ mejora la propia estadística bayesiana.', GRIS, 15), t(x0, 86, 'En punteado, lo que sus autores creen', GRIS, 15), t(x0, 106, 'o proponen, no un resultado.', GRIS, 15)]
    for col, nom, que, ep in LINEAS:
        ps = [(p, k == 4) for k, e in enumerate(ep) for p in e]
        h = 58 + 80 * len(ps)
        s += [f'<rect x="8" y="{y}" width="{w-16}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-opacity=".45"/>', t(x0, y + 25, nom, col, 17, True), t(x0, y + 45, que, GRIS, 14)]
        s += [ficha(x0, y + 56 + 80 * j, w - 2 * x0, col, p, f) for j, (p, f) in enumerate(ps)]
        y += h + 14
    guarda('bayes-ia-celular.svg', w, y, s)


escritorio()
celular()
