#!/usr/bin/env python3
"""Folha de contato de páginas de PDF, com número da página impresso (pesquisa visual).
Uso: python3 -I visual_contact.py <arquivo.pdf> <out_prefix> <primeira> <ultima> [cols=5] [cell_w=180] [dpi=36]
Rasteriza com pdftoppm em baixa resolução num diretório temporário próprio e monta <out_prefix>-NN.jpg
(cada folha com cols x rows células; largura total <= ~900 px)."""
import sys, os, subprocess, tempfile, glob
from PIL import Image, ImageDraw

pdf, outp, p1, p2 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
cols = int(sys.argv[5]) if len(sys.argv) > 5 else 5
cw = int(sys.argv[6]) if len(sys.argv) > 6 else 170
dpi = int(sys.argv[7]) if len(sys.argv) > 7 else 36
rows = int(sys.argv[8]) if len(sys.argv) > 8 else 3
with tempfile.TemporaryDirectory() as td:
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", "-f", str(p1), "-l", str(p2), pdf, os.path.join(td, "p")],
                   check=False, stderr=subprocess.DEVNULL)
    files = sorted(glob.glob(os.path.join(td, "p-*.png")))
    per = cols * rows
    for si in range(0, len(files), per):
        chunk = files[si:si + per]
        ims = []
        for f in chunk:
            im = Image.open(f).convert("RGB"); r = cw / im.width
            ims.append(im.resize((cw, max(1, int(im.height * r)))))
        ch = max(i.height for i in ims)
        sheet = Image.new("RGB", (cols * cw + (cols + 1) * 6, rows * (ch + 14) + 6), (70, 70, 70))
        dr = ImageDraw.Draw(sheet)
        for k, (im, f) in enumerate(zip(ims, chunk)):
            pg = int(os.path.basename(f).split("-")[-1].split(".")[0])
            x = 6 + (k % cols) * (cw + 6); y = 6 + (k // cols) * (ch + 14)
            sheet.paste(im, (x, y + 12)); dr.text((x, y), f"p{pg}", fill=(255, 255, 0))
        out = f"{outp}-{si // per + 1:02d}.jpg"
        sheet.save(out, quality=80); print(out, sheet.size)
