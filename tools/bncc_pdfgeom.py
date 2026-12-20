"""Utilitarios de geometria de tabela para o Anexo BNCC Computacao.

Le (a) palavras com coordenadas via `pdftotext -bbox` e (b) as linhas de
grade da tabela via `pdftocairo -svg`, e devolve celulas (coluna, faixa
vertical) com o texto contido. Nao interpreta conteudo pedagogico.
"""
import re
import subprocess
import tempfile
import os
import html

WORD_RE = re.compile(
    r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')
MATRIX_RE = re.compile(r'transform="matrix\(([^)]*)\)"')


def run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


def page_words(pdf, page):
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, 'p.html')
        run(['pdftotext', '-bbox', '-f', str(page), '-l', str(page), pdf, out])
        txt = open(out, encoding='utf-8').read()
    words = []
    for m in WORD_RE.finditer(txt):
        x0, y0, x1, y1 = map(float, m.group(1, 2, 3, 4))
        words.append({'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1,
                      'text': html.unescape(m.group(5))})
    return words


def page_grid(pdf, page):
    """Devolve (verticais, horizontais) das linhas cinza da tabela, em pontos,
    y para baixo. verticais: lista de (x, ytop, ybot); horizontais: (x0, x1, y)."""
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, 'p.svg')
        run(['pdftocairo', '-svg', '-f', str(page), '-l', str(page), pdf, out])
        svg = open(out, encoding='utf-8').read()
    body = svg.split('</defs>')[-1]
    vert, hor = [], []
    for m in re.finditer(r'<path([^>]*)/>', body):
        a = m.group(1)
        if 'stroke=' not in a or 'stroke="rgb(100%, 100%, 100%)"' in a:
            continue
        dm = re.search(r' d="([^"]*)"', a)
        tm = MATRIX_RE.search(a)
        if not dm:
            continue
        if tm:
            ma, mb, mc, md, me, mf = [float(v) for v in tm.group(1).split(',')]
        else:
            ma, mb, mc, md, me, mf = 1, 0, 0, 1, 0, 0
        nums = re.findall(r'([ML])\s+(-?[\d.]+)\s+(-?[\d.]+)', dm.group(1))
        pts = []
        cur = None
        segs = []
        for cmd, x, y in nums:
            x, y = float(x), float(y)
            X, Y = ma * x + mc * y + me, mb * x + md * y + mf
            if cmd == 'M':
                cur = (X, Y)
            else:
                if cur is not None:
                    segs.append((cur, (X, Y)))
                cur = (X, Y)
        for (x0, y0), (x1, y1) in segs:
            if abs(x0 - x1) < 0.01:
                vert.append((x0, min(y0, y1), max(y0, y1)))
            elif abs(y0 - y1) < 0.01:
                hor.append((min(x0, x1), max(x0, x1), y0))
    return vert, hor


def build_cells(vert, hor, tol=1.0):
    """Monta as colunas e, para cada coluna, as faixas verticais (linhas)."""
    # So consideramos linhas verticais longas (divisorias de coluna)
    if not vert:
        return [], {}
    ytop = min(v[1] for v in vert)
    ybot = max(v[2] for v in vert)
    xs = sorted({round(v[0], 1) for v in vert if v[2] - v[1] > 50})
    left = min(h[0] for h in hor) if hor else (xs[0] - 40 if xs else 0)
    bounds = [left] + xs + [10000.0]
    # remove colunas de largura ~0
    cols = []
    for i in range(len(bounds) - 1):
        if bounds[i + 1] - bounds[i] > 3:
            cols.append((bounds[i], bounds[i + 1]))
    rows = {}
    for ci, (a, b) in enumerate(cols):
        cx = (a + min(b, a + 300)) / 2.0
        ys = {round(ytop, 2), round(ybot, 2)}
        for (hx0, hx1, hy) in hor:
            if hx0 - 0.5 <= cx <= hx1 + 0.5 and ytop - 0.5 <= hy <= ybot + 0.5:
                ys.add(round(hy, 2))
        ys = sorted(ys)
        # fundir bordas quase iguais
        merged = [ys[0]]
        for y in ys[1:]:
            if y - merged[-1] > tol:
                merged.append(y)
        rows[ci] = [(merged[i], merged[i + 1]) for i in range(len(merged) - 1)]
    return cols, rows


def cell_of(cols, rows, x, y):
    for ci, (a, b) in enumerate(cols):
        if a <= x < b:
            for ri, (y0, y1) in enumerate(rows[ci]):
                if y0 <= y < y1:
                    return ci, ri
    return None


def cell_text(words):
    """Junta as palavras de uma celula em ordem de leitura (trata texto vertical)."""
    if not words:
        return ''
    vertical = sum(1 for w in words if (w['y1'] - w['y0']) > 2.5 * (w['x1'] - w['x0']) + 1) > len(words) / 2
    if vertical:
        ws = sorted(words, key=lambda w: (-(w['y0'] + w['y1']) / 2))
        return ' '.join(w['text'] for w in ws)
    ws = sorted(words, key=lambda w: ((w['y0'] + w['y1']) / 2, w['x0']))
    lines, cur, cy = [], [], None
    for w in ws:
        c = (w['y0'] + w['y1']) / 2
        if cy is None or abs(c - cy) <= 3.0:
            cur.append(w)
            cy = c if cy is None else (cy + c) / 2
        else:
            lines.append(cur)
            cur, cy = [w], c
    if cur:
        lines.append(cur)
    out = []
    for ln in lines:
        out.append(' '.join(w['text'] for w in sorted(ln, key=lambda w: w['x0'])))
    # junta linhas sem inserir espaco quando a linha termina em hifen colado a uma
    # palavra (ex.: "precisa-" / "se" => "precisa-se"); o PDF nao usa hifenizacao
    # automatica, entao esse hifen e do proprio texto.
    res = out[0]
    for ln in out[1:]:
        if re.search(r'\w-$', res) and re.match(r'[a-zà-ú]', ln):
            res += ln
        else:
            res += ' ' + ln
    return res


def page_cells(pdf, page):
    words = page_words(pdf, page)
    vert, hor = page_grid(pdf, page)
    cols, rows = build_cells(vert, hor)
    cells = {}
    orphans = []
    for w in words:
        xc, yc = (w['x0'] + w['x1']) / 2, (w['y0'] + w['y1']) / 2
        k = cell_of(cols, rows, xc, yc)
        if k is None:
            orphans.append(w)
        else:
            cells.setdefault(k, []).append(w)
    return cols, rows, cells, orphans
