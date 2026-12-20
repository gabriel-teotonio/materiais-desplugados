#!/usr/bin/env python3
"""Monta folhas de contato. Uso: python3 -I contact_sheet.py <dir_imagens> <out_prefix> [cols=3] [rows=2] [cell_w=560]
Aceita png/jpg ordenados por nome. Gera <out_prefix>-01.jpg, ..."""
import sys, os, glob
from PIL import Image, ImageDraw
d, outp = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 3
rows = int(sys.argv[4]) if len(sys.argv) > 4 else 2
cw = int(sys.argv[5]) if len(sys.argv) > 5 else 560
files = sorted(f for f in glob.glob(os.path.join(d, "*")) if f.lower().endswith((".png", ".jpg", ".jpeg")))
per = cols * rows
for si in range(0, len(files), per):
    chunk = files[si:si + per]
    ims = []
    for f in chunk:
        im = Image.open(f).convert("RGB"); r = cw / im.width
        ims.append(im.resize((cw, int(im.height * r))))
    ch = max(i.height for i in ims)
    sheet = Image.new("RGB", (cols * cw + (cols + 1) * 8, rows * (ch + 22) + 8), (60, 60, 60))
    dr = ImageDraw.Draw(sheet)
    for k, (im, f) in enumerate(zip(ims, chunk)):
        x = 8 + (k % cols) * (cw + 8); y = 8 + (k // cols) * (ch + 22)
        sheet.paste(im, (x, y + 14)); dr.text((x, y), os.path.basename(f), fill=(255, 255, 255))
    out = f"{outp}-{si // per + 1:02d}.jpg"
    sheet.save(out, quality=82); print(out, sheet.size)
