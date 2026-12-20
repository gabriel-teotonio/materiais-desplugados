#!/usr/bin/env python3
"""Extrai texto visivel de um HTML (dump-dom) e lista URLs de imagens. Uso: python3 -I html_to_text.py in.html out.txt [imgs.txt]"""
import sys, re
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.out = []
        self.imgs = []
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip += 1
        if tag in ("p", "div", "br", "li", "h1", "h2", "h3", "h4", "tr", "section", "article"):
            self.out.append("\n")
        if tag == "img":
            d = dict(attrs)
            for k in ("src", "data-src", "orig_src"):
                if d.get(k):
                    self.imgs.append(d[k])
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self.skip:
            self.skip -= 1
    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)

src, dst = sys.argv[1], sys.argv[2]
p = P()
p.feed(open(src, encoding="utf-8", errors="replace").read())
txt = re.sub(r"\n\s*\n+", "\n\n", "".join(p.out))
open(dst, "w", encoding="utf-8").write(txt)
if len(sys.argv) > 3:
    open(sys.argv[3], "w").write("\n".join(dict.fromkeys(p.imgs)))
print(len(txt), "chars;", len(p.imgs), "imgs")
