#!/usr/bin/env python3
"""Extrai codigo -> texto das habilidades do Curriculo de Referencia CIEB (EI e EF, 2a ed.)
a partir de `pdftotext -bbox-layout`. Uso: python3 -I tools/extrair_cieb.py <bbox.html> <saida.json>"""
import json, re, sys
RE = re.compile(r'((?:PC|TD|CD)(?:EI|\d{2})[A-Z]{2}\d{2}):\s*(.*)', re.S)
def main():
    s = open(sys.argv[1], encoding='utf8').read()
    out = {}
    for pn, pg in enumerate(re.split(r'<page ', s)[1:], 1):
        for b in re.findall(r'<block [^>]*>.*?</block>', pg, flags=re.S):
            t = ' '.join(re.findall(r'<word [^>]*>([^<]*)</word>', b))
            t = t.replace('&amp;', '&')
            m = RE.search(t)
            if not m: continue
            txt = re.sub(r'(?<=\w)- (?=[a-zà-ú])', '', m.group(2)).strip()
            txt = re.sub(r'\s+', ' ', txt)
            out[m.group(1)] = {'texto': txt, 'pagina_pdf': pn}
    json.dump(out, open(sys.argv[2], 'w', encoding='utf8'), ensure_ascii=False, indent=1, sort_keys=True)
    print('habilidades CIEB:', len(out))
if __name__ == '__main__': main()
