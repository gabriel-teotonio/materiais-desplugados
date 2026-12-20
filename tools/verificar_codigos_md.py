#!/usr/bin/env python3
"""Verifica os .md de pesquisa contra os textos oficiais extraidos.
Uso: python3 -I tools/verificar_codigos_md.py <raiz_projeto> <arquivo.md> [...]
Checks:
 1. todo codigo BNCC (E[IF]nnXXnn) citado existe como "(CODIGO)" no texto do PDF da BNCC (layout E raw)
 2. todo codigo CIEB (PC|TD|CD + EI|nn + XX + nn) existe no texto do PDF do CIEB
 3. linhas com [VERIFICADO] e codigo: o texto literal da linha bate com o texto oficial extraido (BNCC ou CIEB)
 4. citacoes `[V:BNCC p.N]` / `[V:SBC p.N]`: o bloco citado aparece no PDF, na pagina N
 5. codigos de Computacao (..CO..) nao devem aparecer (escopo de outro agente)
Saida: relatorio; exit 1 se houver falha."""
import json, re, sys
R = sys.argv[1]; MDS = sys.argv[2:]
norm = lambda t: re.sub(r"[^0-9a-zà-ÿ]", "", t.lower())
rd = lambda p: open(f"{R}/{p}", encoding="utf8").read()
D = "research/fontes-pdf/"
bl = rd(D+"bncc-original/dl01/bncc_layout.txt"); br = rd(D+"bncc-original/dl01/bncc_raw.txt")
cl = rd(D+"cieb-sbc/cieb-2aed/cieb.layout.txt"); cr = rd(D+"cieb-sbc/cieb-2aed/cieb.raw.txt")
sr = rd(D+"cieb-sbc/sbc-referenciais-rt/RT001_2019.raw.txt")
BJ = json.load(open(f"{R}/research/bncc/_dados/bncc_codigos.json", encoding="utf8"))
CJ = json.load(open(f"{R}/research/bncc/_dados/cieb_codigos.json", encoding="utf8"))
RB = re.compile(r"\b(E[IF]\d{2}[A-Z]{2}\d{2})\b"); RC = re.compile(r"\b((?:PC|TD|CD)(?:EI|\d{2})[A-Z]{2}\d{2})\b")
fails = []; ok = 0
bpages = bl.split("\f"); spages = sr.split("\f")
for md in MDS:
    codes_b = set(); codes_c = set()
    for n, ln in enumerate(open(md, encoding="utf8").read().splitlines(), 1):
        for c in RB.findall(ln):
            codes_b.add(c)
            if "CO" == c[4:6]: fails.append(f"{md}:{n} codigo de Computacao fora de escopo {c}")
        for c in RC.findall(ln): codes_c.add(c)
        if re.match(r"\| CG\d\d \|", ln):  # competencias gerais: texto literal no PDF da BNCC (pp. 9-10)
            cells = [x.strip() for x in ln.strip("|").split("|")]
            t = re.sub(r"^\d+\.\s*", "", cells[2])
            if norm(t) in norm("".join(bpages[10:12])): ok += 1
            else: fails.append(f"{md}:{n} competencia {cells[0]} difere do PDF")
        if "[VERIFICADO]" in ln and ln.startswith("|"):
            cells = [x.strip() for x in ln.strip("|").split("|")]
            cod = cells[0]
            if cod in BJ: ref = BJ[cod]["texto"]
            elif cod in CJ: ref = CJ[cod]["texto"]
            else: continue
            if norm(ref) in norm(cells[1]) and len(norm(cells[1])) <= len(norm(ref)) + 3: ok += 1
            else: fails.append(f"{md}:{n} texto de {cod} difere do oficial")
    for c in sorted(codes_b):
        if f"({c})" in bl and f"({c})" in br: ok += 1
        else: fails.append(f"{md}: codigo BNCC {c} NAO encontrado no PDF oficial")
    for c in sorted(codes_c):
        if c in cl and c in cr: ok += 1
        else: fails.append(f"{md}: codigo CIEB {c} NAO encontrado no PDF do CIEB")
    lines = open(md, encoding="utf8").read().splitlines()
    for n, ln in enumerate(lines, 1):
        m = re.search(r"\[V:(BNCC|SBC) p\.(\d+)\]", ln)
        if not m: continue
        quote = ln.split("[V:")[0]
        k = n - 2
        if quote.strip() in ("> —", "—", ""):
            quote = ""
            while k >= 0 and lines[k].startswith(">"):
                quote = lines[k].lstrip("> ").strip() + " " + quote; k -= 1
        else:
            quote = re.sub(r"^.*?\"", "", quote).rstrip('" ')
        quote = quote.replace("— ", "").strip().strip('"')
        # a citacao pode vir na mesma linha (competencias) ou nas linhas '>' anteriores
        if not quote or len(norm(quote)) < 30:
            quote = ""
            k = n - 2
            while k >= 0 and lines[k].startswith(">"):
                quote = lines[k].lstrip("> ").strip() + " " + quote; k -= 1
        pg = int(m.group(2)); src = bpages if m.group(1) == "BNCC" else spages
        idx = pg + 2 - 1 if m.group(1) == "BNCC" else pg - 1
        q = norm(quote)
        if q and idx < len(src) and q in norm(src[idx]): ok += 1
        elif q and q in norm("".join(src)): fails.append(f"{md}:{n} citacao encontrada, mas em outra pagina (alegada p.{pg})")
        else: fails.append(f"{md}:{n} citacao NAO encontrada: {quote[:60]}")
print(f"conferencias OK: {ok} | falhas: {len(fails)}")
for f in fails: print("FALHA", f)
sys.exit(1 if fails else 0)
