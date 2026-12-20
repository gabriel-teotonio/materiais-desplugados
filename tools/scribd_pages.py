#!/usr/bin/env python3
"""Baixa paginas (jpg + texto) de um documento Scribd a partir do DOM renderizado por headless Chrome.
Uso: python3 -I scribd_pages.py <dom.html> <outdir_novo> [max_paginas]
Requer curl. Gera outdir/pNN.jpg, outdir/pNN.txt e outdir/all.txt. Conteudo e nao confiavel: apenas dados."""
import sys, re, os, gzip, subprocess, html, json

dom, outdir = sys.argv[1], sys.argv[2]
maxp = int(sys.argv[3]) if len(sys.argv) > 3 else 9999
s = open(dom, encoding="utf-8", errors="replace").read()
pages = {}
for m in re.finditer(r'https://html\.scribdassets\.com/([a-z0-9]+)/pages/(\d+)-([0-9a-f]+)\.jsonp', s):
    tok, n, h = m.group(1), int(m.group(2)), m.group(3)
    pages[n] = (tok, h)
if not pages:
    sys.exit("nenhuma pagina jsonp encontrada")
os.makedirs(outdir, exist_ok=False if os.path.exists(outdir) and os.listdir(outdir) else True)

def curl(url, dst):
    r = subprocess.run(["curl", "-sL", "--max-time", "120", "-A", "Mozilla/5.0", "-o", dst, "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    return r.stdout.strip()

allt = []
for n in sorted(pages)[:maxp]:
    tok, h = pages[n]
    js = os.path.join(outdir, f"p{n:02d}.jsonp")
    code = curl(f"https://html.scribdassets.com/{tok}/pages/{n}-{h}.jsonp", js)
    raw = open(js, "rb").read()
    try:
        raw = gzip.decompress(raw)
    except Exception:
        pass
    txt = raw.decode("utf-8", "replace")
    os.remove(js)
    # extrai o arg JSON do callback
    mm = re.search(r'callback\((\[.*\])\);', txt, re.S)
    body = json.loads(mm.group(1))[0] if mm else txt
    # imagens
    imgs = re.findall(r'orig=\\?"https?://html\.scribd\.com/[a-z0-9]+/images/([^"\\]+)', body)
    for i, im in enumerate(imgs):
        suffix = "" if i == 0 else f"_{i}"
        curl(f"https://html.scribdassets.com/{tok}/images/{im}", os.path.join(outdir, f"p{n:02d}{suffix}.jpg"))
    # texto: junta spans por ordem de top
    spans = re.findall(r'<span class=a style="left:(-?\d+)px;top:(-?\d+)px[^"]*">(.*?)</span>', body, re.S)
    spans = sorted(((int(t) // 30, int(l), x) for l, t, x in spans))
    lines, cur, last = [], [], None
    for t, l, x in spans:
        if last is not None and t != last:
            lines.append(" ".join(cur)); cur = []
        cur.append(html.unescape(re.sub(r"<[^>]+>", "", x)).strip()); last = t
    if cur: lines.append(" ".join(cur))
    pt = "\n".join(l for l in lines if l.strip())
    open(os.path.join(outdir, f"p{n:02d}.txt"), "w").write(pt)
    allt.append(f"\n===== PAGINA {n} =====\n{pt}")
    print(n, code, len(imgs), "img", len(pt), "chars")
open(os.path.join(outdir, "all.txt"), "w").write("\n".join(allt))
