"""kitlib — primitivas SVG/HTML (unidades em mm) para materiais impressos desplugados.

Princípios (ver references/06-anti-slop.md):
  * tudo vetorial e geométrico: nitidez na impressão e nenhuma "ilustração aleatória";
  * cor NUNCA é a única informação: todo comando tem forma/ícone próprios;
  * cores via var(--c-*) para o modo econômico (body.pb) funcionar sem retrabalho.
Uso: as funções são expostas ao Jinja pelo build_pdf.py, ex.: {{ grade(4,4,cel=18,robo=(3,0,'N'),meta=(0,3)) }}
"""
from __future__ import annotations
import html as _html
import math
from markupsafe import Markup

STROKE = "var(--tinta)"
DIRS = {"N": 0, "E": 90, "S": 180, "W": 270}
COR = {k: (f"var(--c-{k})", f"var(--c-{k}-t)") for k in ("teal", "coral", "ambar", "azul", "roxo", "verde")}


def _f(x: float) -> str:
    return f"{x:.3f}".rstrip("0").rstrip(".")


def svg(w_mm: float, h_mm: float, body: str, vb: tuple | None = None, cls: str = "", style: str = "") -> Markup:
    vb = vb or (0, 0, w_mm, h_mm)
    return Markup(
        f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" width="{_f(w_mm)}mm" height="{_f(h_mm)}mm" '
        f'viewBox="{" ".join(_f(v) for v in vb)}" style="{style}" role="img">{body}</svg>'
    )


# ---------------------------------------------------------------- ícones (caixa unitária 0..1)
def _st(fill: str, sw: float = 0.045) -> str:
    return f'style="fill:{fill};stroke:{STROKE};stroke-width:{sw};stroke-linejoin:round;stroke-linecap:round"'


def _ic_seta(cor: str) -> str:  # aponta para cima
    return f'<path d="M.5 .08 L.88 .50 L.67 .50 L.67 .90 L.33 .90 L.33 .50 L.12 .50 Z" {_st(cor)}/>'


def _ic_girar(cor: str, esq: bool) -> str:
    g = (f'<path d="M.70 .90 L.70 .48 Q.70 .28 .50 .28 L.34 .28" style="fill:none;stroke:{STROKE};stroke-width:.20;stroke-linecap:butt"/>'
         f'<path d="M.70 .90 L.70 .48 Q.70 .28 .50 .28 L.34 .28" style="fill:none;stroke:{cor};stroke-width:.12;stroke-linecap:butt"/>'
         f'<path d="M.07 .28 L.36 .06 L.36 .50 Z" {_st(cor)}/>')
    return g if esq else f'<g transform="translate(1 0) scale(-1 1)">{g}</g>'


def _ic_repetir(cor: str, n: str = "") -> str:
    t = f'<text x=".5" y=".585" text-anchor="middle" style="font:700 .22px Fredoka,sans-serif;fill:{STROKE}">{_html.escape(str(n))}</text>' if n != "" else ""
    return (f'<path d="M.82 .50 A.32 .32 0 1 1 .66 .22" style="fill:none;stroke:{STROKE};stroke-width:.20;stroke-linecap:butt"/>'
            f'<path d="M.82 .50 A.32 .32 0 1 1 .66 .22" style="fill:none;stroke:{cor};stroke-width:.12;stroke-linecap:butt"/>'
            f'<path d="M.54 .02 L.84 .20 L.56 .42 Z" {_st(cor)}/>{t}')


def _ic_inicio(cor: str) -> str:
    return f'<path d="M.24 .12 L.88 .50 L.24 .88 Z" {_st(cor)}/>'


def _ic_fim(cor: str) -> str:
    return f'<rect x=".18" y=".18" width=".64" height=".64" rx=".1" {_st(cor)}/>'


def _ic_estrela(cor: str = "var(--c-ambar)") -> str:
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = .46 if i % 2 == 0 else .20
        pts.append(f"{_f(.5 + r * math.cos(ang))},{_f(.52 + r * math.sin(ang))}")
    return f'<polygon points="{" ".join(pts)}" {_st(cor)}/>'


def _ic_casa(cor: str = "var(--c-coral)") -> str:
    return (f'<rect x=".18" y=".42" width=".64" height=".44" {_st("#fff")}/>'
            f'<path d="M.08 .46 L.5 .10 L.92 .46 Z" {_st(cor)}/>'
            f'<rect x=".42" y=".60" width=".16" height=".26" {_st("var(--c-ambar)")}/>')


def _ic_escola(cor: str = "var(--c-azul)") -> str:
    return (f'<rect x=".10" y=".38" width=".80" height=".48" {_st("var(--c-ambar-t)")}/>'
            f'<path d="M.04 .40 L.5 .12 L.96 .40 Z" {_st(cor)}/>'
            f'<rect x=".42" y=".58" width=".16" height=".28" {_st(cor)}/>'
            f'<rect x=".18" y=".50" width=".14" height=".14" {_st("#fff")}/><rect x=".68" y=".50" width=".14" height=".14" {_st("#fff")}/>'
            f'<circle cx=".5" cy=".3" r=".05" {_st("#fff", .03)}/>')


def _ic_flor(cor: str = "var(--c-coral)") -> str:
    petalas = "".join(
        f'<circle cx="{_f(.5 + .2 * math.cos(a))}" cy="{_f(.4 + .2 * math.sin(a))}" r=".15" {_st(cor)}/>'
        for a in [i * math.pi * 2 / 5 - math.pi / 2 for i in range(5)])
    return (f'<path d="M.5 .60 L.5 .95" style="stroke:{STROKE};stroke-width:.07;stroke-linecap:round"/>'
            f'<path d="M.5 .90 Q.68 .88 .76 .78 Q.58 .76 .5 .90 Z" {_st("var(--c-verde)", .03)}/>{petalas}'
            f'<circle cx=".5" cy=".4" r=".11" {_st("var(--c-ambar)")}/>')


def _ic_arvore(cor: str = "var(--c-verde)") -> str:
    return (f'<rect x=".43" y=".62" width=".14" height=".30" {_st("#B07A45")}/>'
            f'<circle cx=".5" cy=".36" r=".28" {_st(cor)}/><circle cx=".32" cy=".5" r=".18" {_st(cor)}/>'
            f'<circle cx=".68" cy=".5" r=".18" {_st(cor)}/>')


def _ic_bateria(cor: str = "var(--c-verde)") -> str:
    return (f'<rect x=".34" y=".06" width=".32" height=".10" rx=".03" {_st("#fff")}/>'
            f'<rect x=".24" y=".14" width=".52" height=".78" rx=".08" {_st("#fff")}/>'
            f'<rect x=".30" y=".42" width=".40" height=".44" rx=".04" {_st(cor, .03)}/>'
            f'<path d="M.54 .20 L.42 .38 L.51 .38 L.46 .50 L.60 .30 L.51 .30 Z" {_st("var(--c-ambar)", .02)}/>')


def _ic_pedra(cor: str = "#B9BFCC") -> str:
    return (f'<path d="M.12 .78 L.18 .46 L.38 .24 L.62 .22 L.84 .42 L.90 .78 Q.5 .90 .12 .78 Z" {_st(cor)}/>'
            f'<path d="M.34 .44 L.5 .34 M.62 .56 L.74 .50 M.26 .66 L.42 .62" style="fill:none;stroke:{STROKE};stroke-width:.03;stroke-linecap:round"/>')


def _ic_onibus(cor: str = "var(--c-ambar)") -> str:  # visto de lado, aponta para a direita
    jan = "".join(f'<rect x="{_f(.14 + i * .17)}" y=".30" width=".13" height=".17" rx=".02" {_st("#fff", .025)}/>' for i in range(4))
    return (f'<rect x=".06" y=".24" width=".88" height=".50" rx=".08" {_st(cor)}/>{jan}'
            f'<rect x=".06" y=".56" width=".88" height=".06" style="fill:{STROKE}"/>'
            f'<circle cx=".28" cy=".78" r=".09" {_st("#fff", .04)}/><circle cx=".74" cy=".78" r=".09" {_st("#fff", .04)}/>')


ICONES = {
    "estrela": _ic_estrela, "casa": _ic_casa, "escola": _ic_escola, "flor": _ic_flor, "arvore": _ic_arvore,
    "bateria": _ic_bateria, "pedra": _ic_pedra, "onibus": _ic_onibus,
}


def _copo(estado: int) -> str:
    """Plantio do feijão: 1 copo+algodão, 2 +feijões, 3 +gotas (regar), 4 broto."""
    copo = (f'<path d="M.22 .50 L.78 .50 L.70 .93 Q.5 .97 .30 .93 Z" {_st("#fff")}/>')
    algodao = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" {_st("#EEF1F6", .03)}/>' for x, y, r in
                      [(.34, .53, .10), (.50, .48, .12), (.66, .53, .10)])
    feijoes = "".join(f'<ellipse cx="{x}" cy="{y}" rx=".065" ry=".04" transform="rotate({a} {x} {y})" {_st("#9C5B2E", .025)}/>'
                      for x, y, a in [(.40, .45, -20), (.52, .41, 15), (.63, .45, -10)])
    gota = lambda x, y: f'<path d="M{x} {y} Q{x+.06} {y+.09} {x} {y+.12} Q{x-.06} {y+.09} {x} {y} Z" {_st("var(--c-azul)", .025)}/>'
    gotas = gota(.34, .12) + gota(.50, .06) + gota(.66, .12)
    broto = (f'<path d="M.5 .50 L.5 .22" style="fill:none;stroke:var(--c-verde);stroke-width:.06;stroke-linecap:round"/>'
             f'<path d="M.5 .34 Q.30 .30 .26 .16 Q.46 .16 .5 .34 Z" {_st("var(--c-verde)", .03)}/>'
             f'<path d="M.5 .28 Q.70 .24 .74 .10 Q.54 .10 .5 .28 Z" {_st("var(--c-verde)", .03)}/>')
    return {1: copo + algodao, 2: copo + algodao + feijoes, 3: copo + algodao + feijoes + gotas, 4: broto + copo + algodao}[estado]


def _semaforo(verde: bool) -> str:
    luz_v = (f'<circle cx=".5" cy=".28" r=".15" {_st("#fff", .03)}/>' if verde else
             f'<circle cx=".5" cy=".28" r=".15" {_st("var(--c-coral)", .03)}/>'
             f'<rect x=".42" y=".26" width=".16" height=".05" rx=".02" style="fill:#fff"/>')
    luz_g = (f'<circle cx=".5" cy=".70" r=".15" {_st("var(--c-verde)", .03)}/>'
             f'<path d="M.43 .70 L.49 .76 L.59 .64" style="fill:none;stroke:#fff;stroke-width:.045;stroke-linecap:round;stroke-linejoin:round"/>' if verde else
             f'<circle cx=".5" cy=".70" r=".15" {_st("#fff", .03)}/>')
    return (f'<rect x=".30" y=".03" width=".40" height=".94" rx=".10" {_st("#E4E8F1", .035)}/>' + luz_v + luz_g)


ICONES.update({
    "copo1": lambda: _copo(1), "copo2": lambda: _copo(2), "copo3": lambda: _copo(3), "copo4": lambda: _copo(4),
    "semaforo_verde": lambda: _semaforo(True), "semaforo_vermelho": lambda: _semaforo(False),
})


def icone(nome: str, tam: float = 14, **kw) -> Markup:
    """Ícone de objeto da lista ICONES (caixa tam x tam mm)."""
    if nome not in ICONES:
        raise KeyError(f"ícone '{nome}' não existe; opções: {sorted(ICONES)}")
    return svg(tam, tam, ICONES[nome](**kw), vb=(0, 0, 1, 1))


def _comando_inner(nome: str, cor: str, n: str = "") -> str:
    m = {
        "cima": lambda: _ic_seta(cor),
        "direita": lambda: f'<g transform="rotate(90 .5 .5)">{_ic_seta(cor)}</g>',
        "baixo": lambda: f'<g transform="rotate(180 .5 .5)">{_ic_seta(cor)}</g>',
        "esquerda": lambda: f'<g transform="rotate(270 .5 .5)">{_ic_seta(cor)}</g>',
        "frente": lambda: _ic_seta(cor),
        "girar_esq": lambda: _ic_girar(cor, True),
        "girar_dir": lambda: _ic_girar(cor, False),
        "repetir": lambda: _ic_repetir(cor, n),
        "inicio": lambda: _ic_inicio(cor),
        "fim": lambda: _ic_fim(cor),
    }
    if nome not in m:
        raise KeyError(f"comando '{nome}' não existe; opções: {sorted(m)}")
    return m[nome]()


COMANDOS_COR = {"cima": "azul", "direita": "verde", "baixo": "roxo", "esquerda": "ambar", "frente": "azul",
                "girar_esq": "ambar", "girar_dir": "verde", "repetir": "coral", "inicio": "azul", "fim": "coral"}


def comando(nome: str, tam: float = 16, cor: str | None = None, n: str = "") -> Markup:
    c = COR[cor or COMANDOS_COR[nome]][0]
    return svg(tam, tam, _comando_inner(nome, c, n), vb=(0, 0, 1, 1))


# ---------------------------------------------------------------- robô (vista de cima; nariz mostra a frente)
def _robo_inner(cor: str = "var(--c-robo)") -> str:
    return (f'<rect x=".13" y=".24" width=".13" height=".58" rx=".05" {_st("#6B7280", .035)}/>'
            f'<rect x=".74" y=".24" width=".13" height=".58" rx=".05" {_st("#6B7280", .035)}/>'
            f'<rect x=".20" y=".16" width=".60" height=".70" rx=".14" {_st(cor, .04)}/>'
            f'<rect x=".29" y=".24" width=".42" height=".30" rx=".08" {_st("#fff", .03)}/>'
            f'<circle cx=".41" cy=".39" r=".055" style="fill:{STROKE}"/><circle cx=".59" cy=".39" r=".055" style="fill:{STROKE}"/>'
            f'<circle cx=".5" cy=".70" r=".07" {_st("var(--c-ambar)", .03)}/>'
            f'<path d="M.5 .015 L.36 .17 L.64 .17 Z" {_st("var(--c-ambar)", .04)}/>')


def robo(tam: float = 16, dir: str = "N", cor: str = "var(--c-robo)") -> Markup:
    return svg(tam, tam, f'<g transform="rotate({DIRS[dir]} .5 .5)">{_robo_inner(cor)}</g>', vb=(0, 0, 1, 1))


# ---------------------------------------------------------------- grade / tabuleiro
def grade(linhas: int, colunas: int, cel: float = 18, robo: tuple | None = None, meta: tuple | None = None,
          meta_icone: str = "estrela", obstaculos=(), itens: dict | None = None, lacunas=(), rotulos: bool = False,
          caminho: list | None = None, paredes=(), destaque=(), vazio_fundo: str = "#fff") -> Markup:
    """Grade programável. Posições são (linha, coluna) com (0,0) no canto superior esquerdo.
    robo=(r,c,'N|E|S|W'); obstaculos=[(r,c)]; itens={(r,c):'nome_icone'}; lacunas=[(r,c)] = células a preencher
    com peças recortadas; caminho=[(r,c),...] desenha o gabarito (use só na folha do professor);
    paredes=[((r,c),'E'|'S')] = parede na aresta direita/inferior da célula; destaque=[(r,c)] = fundo suave."""
    m = 6.5 if rotulos else 1.0
    W, H = colunas * cel + 2 * m, linhas * cel + 2 * m
    b = []
    for r in range(linhas):
        for c in range(colunas):
            x, y = m + c * cel, m + r * cel
            fill = "var(--c-ambar-t)" if (r, c) in destaque else vazio_fundo
            b.append(f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(cel)}" height="{_f(cel)}" style="fill:{fill};stroke:var(--grade);stroke-width:.35"/>')
    for (r, c) in lacunas:
        x, y = m + c * cel + .9, m + r * cel + .9
        b.append(f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(cel - 1.8)}" height="{_f(cel - 1.8)}" rx="1.6" '
                 f'style="fill:var(--c-coral-t);stroke:var(--c-coral);stroke-width:.45;stroke-dasharray:1.6 1.2"/>')
    b.append(f'<rect x="{_f(m)}" y="{_f(m)}" width="{_f(colunas * cel)}" height="{_f(linhas * cel)}" style="fill:none;stroke:{STROKE};stroke-width:.8"/>')
    if rotulos:
        for c in range(colunas):
            b.append(f'<text x="{_f(m + c * cel + cel / 2)}" y="{_f(m - 1.8)}" text-anchor="middle" style="font:700 3.6px Nunito,sans-serif;fill:var(--suave)">{chr(65 + c)}</text>')
        for r in range(linhas):
            b.append(f'<text x="{_f(m - 2.4)}" y="{_f(m + r * cel + cel / 2 + 1.3)}" text-anchor="middle" style="font:700 3.6px Nunito,sans-serif;fill:var(--suave)">{r + 1}</text>')
    for (cell, lado) in paredes:
        r, c = cell
        x, y = m + c * cel, m + r * cel
        if lado == "E":
            b.append(f'<line x1="{_f(x + cel)}" y1="{_f(y)}" x2="{_f(x + cel)}" y2="{_f(y + cel)}" style="stroke:{STROKE};stroke-width:1.6;stroke-linecap:round"/>')
        else:
            b.append(f'<line x1="{_f(x)}" y1="{_f(y + cel)}" x2="{_f(x + cel)}" y2="{_f(y + cel)}" style="stroke:{STROKE};stroke-width:1.6;stroke-linecap:round"/>')

    def put(r, c, inner, pad=.12):
        s = cel * (1 - 2 * pad)
        return f'<g transform="translate({_f(m + c * cel + cel * pad)} {_f(m + r * cel + cel * pad)}) scale({_f(s)})">{inner}</g>'

    for (r, c) in obstaculos:
        b.append(put(r, c, _ic_pedra()))
    for (r, c), nome in (itens or {}).items():
        b.append(put(r, c, ICONES[nome]()))
    if meta:
        b.append(put(meta[0], meta[1], ICONES[meta_icone]()))
    if caminho:
        pts = " ".join(f"{_f(m + c * cel + cel / 2)},{_f(m + r * cel + cel / 2)}" for r, c in caminho)
        b.append(f'<polyline points="{pts}" style="fill:none;stroke:var(--c-roxo);stroke-width:1.5;stroke-dasharray:.1 2.6;stroke-linecap:round;stroke-linejoin:round"/>')
    if robo:
        r, c, d = robo
        b.append(put(r, c, f'<g transform="rotate({DIRS[d]} .5 .5)">{_robo_inner()}</g>', pad=.06))
    return svg(W, H, "".join(b), cls="grade")


# ---------------------------------------------------------------- peças de trilha (recortar e colar)
def trilha_peca(tipo: str, cel: float = 16) -> Markup:
    """Peça de estrada/trilha. tipo: h, v, ne, nw, se, sw (curvas ligam dois lados: n/e/s/w), cruz."""
    base = f'<rect x="0" y="0" width="1" height="1" style="fill:#fff"/>'
    w = .46
    a, bb = (1 - w) / 2, (1 + w) / 2
    estrada = "#4B5565"
    sh = {
        "h": f'<rect x="0" y="{a}" width="1" height="{w}" style="fill:{estrada}"/><line x1="0" y1=".5" x2="1" y2=".5" style="stroke:#fff;stroke-width:.04;stroke-dasharray:.1 .08"/>',
        "v": f'<rect x="{a}" y="0" width="{w}" height="1" style="fill:{estrada}"/><line x1=".5" y1="0" x2=".5" y2="1" style="stroke:#fff;stroke-width:.04;stroke-dasharray:.1 .08"/>',
    }
    def curva(cx, cy, sx, sy):
        r1, r2 = (1 - w) / 2, (1 + w) / 2  # raios interno/externo em torno do canto (cx,cy)
        # arco entre os dois lados que tocam o canto (cx,cy)
        p0 = (cx + sx * 0, cy + sy * r1); p1 = (cx + sx * 0, cy + sy * r2)
        q0 = (cx + sx * r1, cy + sy * 0); q1 = (cx + sx * r2, cy + sy * 0)
        d = f'M{_f(p0[0])} {_f(p0[1])} L{_f(p1[0])} {_f(p1[1])} A{r2} {r2} 0 0 {1 if sx * sy < 0 else 0} {_f(q1[0])} {_f(q1[1])} L{_f(q0[0])} {_f(q0[1])} A{r1} {r1} 0 0 {0 if sx * sy < 0 else 1} {_f(p0[0])} {_f(p0[1])} Z'
        mid = (r1 + r2) / 2
        pm = (cx, cy + sy * mid); qm = (cx + sx * mid, cy)
        dd = f'M{_f(pm[0])} {_f(pm[1])} A{mid} {mid} 0 0 {1 if sx * sy < 0 else 0} {_f(qm[0])} {_f(qm[1])}'
        return f'<path d="{d}" style="fill:{estrada}"/><path d="{dd}" style="fill:none;stroke:#fff;stroke-width:.04;stroke-dasharray:.1 .08"/>'
    # cantos: (cx,cy) é o canto da célula que fica "dentro" da curva
    sh["ne"] = curva(1, 0, -1, 1)   # liga N e E
    sh["nw"] = curva(0, 0, 1, 1)    # liga N e W
    sh["se"] = curva(1, 1, -1, -1)  # liga S e E
    sh["sw"] = curva(0, 1, 1, -1)   # liga S e W
    if tipo == "cruz":
        sh["cruz"] = sh["h"] + sh["v"]
    return svg(cel, cel, base + sh[tipo], vb=(0, 0, 1, 1))


# ---------------------------------------------------------------- recorte
def tesoura(tam: float = 5) -> Markup:
    corpo = (f'<circle cx=".24" cy=".78" r=".14" style="fill:none;stroke:{STROKE};stroke-width:.07"/>'
             f'<circle cx=".24" cy=".22" r=".14" style="fill:none;stroke:{STROKE};stroke-width:.07"/>'
             f'<path d="M.36 .70 L.94 .30 M.36 .30 L.94 .70" style="stroke:{STROKE};stroke-width:.08;stroke-linecap:round"/>')
    return svg(tam, tam, corpo, vb=(0, 0, 1, 1))


def carta(conteudo, larg: float, alt: float, rotulo: str = "", canto: str = "", cor: str = "teal", solida: bool = False) -> Markup:
    cls = "carta solida" if solida else "carta"
    estilo = f"width:{_f(larg)}mm;height:{_f(alt)}mm;"
    if solida:
        estilo += f"border-color:{COR[cor][0]};background:{COR[cor][1]};"
    rot = f'<div class="rot">{_html.escape(rotulo)}</div>' if rotulo else ""
    can = f'<div class="canto">{_html.escape(canto)}</div>' if canto else ""
    return Markup(f'<div class="{cls}" style="{estilo}">{can}{conteudo}{rot}</div>')


def carta_comando(nome: str, larg: float = 32, alt: float | None = None, rotulo: str | None = None, canto: str = "",
                  n: str = "", solida: bool = True) -> Markup:
    alt = alt or larg
    cor = COMANDOS_COR[nome]
    ic = comando(nome, tam=min(larg, alt) * (0.58 if rotulo else 0.68), n=n)
    return carta(ic, larg, alt, rotulo=rotulo or "", canto=canto, cor=cor, solida=solida)


def folha_cartas(cartas, colunas: int, larg: float, gutter: float = 5) -> Markup:
    """Grade de cartas recortáveis. 'cartas' = lista de Markup (use carta()/carta_comando())."""
    return Markup(f'<div class="cartas" style="grid-template-columns:repeat({colunas},{_f(larg)}mm);--gutter:{_f(gutter)}mm">'
                  + "".join(str(c) for c in cartas) + "</div>")


def cartas_comandos(itens, larg: float = 30, alt: float | None = None, solida: bool = True) -> list:
    """Lista de cartas de comando. itens: 'cima' | ('frente','Frente') | ('repetir','Repetir', '3')."""
    out = []
    for it in itens:
        if isinstance(it, str):
            it = (it,)
        nome, rot, n = (list(it) + [None, ""])[:3] if len(it) < 3 else it
        out.append(carta_comando(nome, larg=larg, alt=alt, rotulo=rot, n=n or "", solida=solida))
    return out


def cartas_icones(nomes, larg: float = 36, alt: float | None = None, tam_icone: float | None = None) -> list:
    """Lista de cartas recortáveis com ícones de objeto (flor, copo1...). Útil para ordenar/classificar/padrões."""
    alt = alt or larg
    return [carta(icone(n, tam_icone or min(larg, alt) * 0.78), larg, alt) for n in nomes]


def faixa_recorte(texto: str = "Recorte nas linhas tracejadas") -> Markup:
    return Markup(f'<div class="recorte-faixa">{tesoura(4.2)} {_html.escape(texto)}</div>')


FUNCOES = {
    "svg": svg, "icone": icone, "comando": comando, "robo": robo, "grade": grade, "trilha_peca": trilha_peca,
    "tesoura": tesoura, "carta": carta, "carta_comando": carta_comando, "folha_cartas": folha_cartas,
    "faixa_recorte": faixa_recorte, "cartas_comandos": cartas_comandos, "cartas_icones": cartas_icones,
}
