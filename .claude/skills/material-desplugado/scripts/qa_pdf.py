#!/usr/bin/env python3
"""qa_pdf.py — testes automáticos de PDF imprimível. Sai com código 1 se houver ERRO (avisos não reprovam).

Checa: A4; nº de páginas; fontes 100% embutidas; texto proibido (lorem, TODO, {{, None...); margem segura
(texto E tinta a >= --margem mm da borda); páginas vazias/lotadas; consumo de tinta por página (raster 50 dpi);
tamanho mínimo de letra por palavra (aviso).
"""
import argparse, re, subprocess, sys, tempfile, xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image

PT_MM = 25.4 / 72
PROIBIDO = re.compile(r"lorem|ipsum|TODO|FIXME|XXX|\{\{|\}\}|\{%|undefined|\bNaN\b|\bNone\b|\bnull\b", re.I)


def sh(*c):
    return subprocess.run(c, capture_output=True, text=True, check=True).stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf"); ap.add_argument("--paginas", type=int); ap.add_argument("--margem", type=float, default=6.0)
    ap.add_argument("--min-pt", type=float, default=9.0, help="aviso para texto abaixo disto (exceto rodapé)")
    ap.add_argument("--modo", choices=["cor", "pb"], default="cor"); ap.add_argument("--tinta-max", type=float, default=None)
    a = ap.parse_args()
    pdf = Path(a.pdf); erros, avisos = [], []

    info = sh("pdfinfo", str(pdf))
    npag = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", info)
    w, h = float(m.group(1)) * PT_MM, float(m.group(2)) * PT_MM
    if not ((abs(w - 210) < 1.5 and abs(h - 297) < 1.5) or (abs(w - 297) < 1.5 and abs(h - 210) < 1.5)):
        erros.append(f"tamanho da página {w:.0f}x{h:.0f} mm não é A4")
    if a.paginas and npag != a.paginas:
        erros.append(f"esperava {a.paginas} páginas, saíram {npag} (conteúdo estourou ou sobrou página?)")

    fonts = sh("pdffonts", str(pdf)).splitlines()[2:]
    for l in fonts:
        cols = l.split()
        if len(cols) >= 5 and cols[-5] != "yes":  # coluna emb
            erros.append(f"fonte não embutida: {cols[0]}")

    txt = sh("pdftotext", "-layout", str(pdf), "-")
    for mm in PROIBIDO.finditer(txt):
        erros.append(f"texto proibido no PDF: '{mm.group(0)}'")
    if not txt.strip():
        avisos.append("PDF sem texto extraível (tudo vetor/imagem?)")

    # palavras: margem e tamanho
    bbox = sh("pdftotext", "-bbox", str(pdf), "-")
    bbox = re.sub(r'xmlns="[^"]+"', "", bbox, count=1)
    root = ET.fromstring(bbox)
    pequenos = {}
    for pi, page in enumerate(root.iter("page"), 1):
        W, H = float(page.get("width")) * PT_MM, float(page.get("height")) * PT_MM
        for wd in page.iter("word"):
            x0, y0, x1, y1 = (float(wd.get(k)) * PT_MM for k in ("xMin", "yMin", "xMax", "yMax"))
            if x0 < a.margem or y0 < a.margem or W - x1 < a.margem or H - y1 < a.margem:
                erros.append(f"p{pi}: texto '{wd.text}' a <{a.margem:.0f} mm da borda (impressora corta)")
            pt = (y1 - y0) / PT_MM / 1.2
            if pt < a.min_pt and y1 < H - 20:
                pequenos.setdefault(pi, []).append((wd.text, round(pt, 1)))
    for pi, ws in pequenos.items():
        avisos.append(f"p{pi}: {len(ws)} palavras < {a.min_pt:.0f} pt (ex.: {ws[0][0]!r} ~{ws[0][1]} pt)")

    # raster: tinta e margens
    with tempfile.TemporaryDirectory() as t:
        dpi = 50
        subprocess.run(["pdftoppm", "-r", str(dpi), "-gray", str(pdf), f"{t}/q"], check=True)
        pxmm = dpi / 25.4
        for pi, f in enumerate(sorted(Path(t).glob("q-*.pgm")), 1):
            im = Image.open(f)
            hist = im.histogram()
            tot = im.width * im.height
            tinta = sum((255 - i) * n for i, n in enumerate(hist)) / (255 * tot) * 100
            if tinta < 0.4:
                avisos.append(f"p{pi}: página praticamente vazia ({tinta:.1f}% de tinta)")
            lim = a.tinta_max or (14 if a.modo == "pb" else 30)
            if tinta > lim:
                avisos.append(f"p{pi}: muita tinta ({tinta:.0f}% > {lim}%) — considere vazar fundos/usar traço")
            bw = im.point(lambda v: 255 if v < 235 else 0)
            bb = bw.getbbox()
            if bb:
                mm_ = [bb[0] / pxmm, bb[1] / pxmm, (im.width - bb[2]) / pxmm, (im.height - bb[3]) / pxmm]
                if min(mm_) < a.margem - 1:
                    erros.append(f"p{pi}: conteúdo/tinta a {min(mm_):.1f} mm da borda (esq/topo/dir/base = "
                                 f"{'/'.join(f'{v:.0f}' for v in mm_)} mm); margem segura é {a.margem:.0f} mm")
            print(f"  p{pi}: tinta {tinta:4.1f}%")
    print(f"{pdf.name}: {npag} páginas, A4 ok" if not any('A4' in e for e in erros) else f"{pdf.name}: {npag} páginas")
    for v in avisos: print("  AVISO:", v)
    for e in sorted(set(erros))[:40]: print("  ERRO :", e)
    print("QA:", "REPROVADO" if erros else "APROVADO", f"({len(erros)} erros, {len(avisos)} avisos)")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
