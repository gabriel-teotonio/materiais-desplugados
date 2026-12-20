#!/usr/bin/env python3
"""Gera research/fontes-pdf/intl/INDEX.md a partir do manifest.tsv + pdfinfo + sha256 (nao executa nada baixado)."""
import csv, hashlib, os, subprocess, re
ROOT = "/home/gabdev/meus-projetos/materiais-desplugados/research/fontes-pdf/intl"
EV = {  # evidencia de licenca por prefixo de slug
 "csunplugged-new-printable": ("CC BY-SA 4.0", "Rodape de csunplugged.org: 'this website's content is shared under a Creative Commons Attribution-ShareAlike 4.0 International license' + LICENCE-CONTENT no GitHub (uccser/cs-unplugged). Icones: icons8 (terceiros)", "A (SA)"),
 "csunplugged-classic-book-en": ("CC BY-NC-SA 3.0", "Texto no proprio PDF (p. ii): 'you do not use this book for commercial purposes'", "B"),
 "csunplugged-classic-teachers-pt-br": ("CC BY-NC-ND (versao antiga)", "Texto no proprio PDF: 'Creative Commons Attribution-NonCommercial-NoDerivs ... nao pode alterar, transformar ou adaptar'", "C"),
 "devtech-kibo": ("CC BY-NC-SA 3.0", "Texto no proprio PDF: 'You may not use or adapt this work for commercial purposes'", "B"),
 "kidsakoder-my-robotic-friends": ("Thinkersmith: 'Creative Commons' + clausula anti-comercializacao", "Texto no PDF: 'No part of this can be re-sold or commercialized without the written permission of Thinkersmith'", "C (documento) / mecanica livre"),
 "scigirls-my-robot-friend": ("Sem texto de licenca no PDF (derivado de Thinkersmith; busca indica CC BY-NC-SA 4.0 - nao confirmado)", "Nenhuma licenca encontrada no texto extraido", "B"),
 "bebras-amt": ("Sem licenca explicita no texto extraido", "Nenhuma licenca encontrada; tarefas Bebras recentes usam CC BY-SA 4.0 (template 2025), antigas podem ser NC", "B (ate confirmar)"),
 "google-bia-curriculum-en": ("CC BY 4.0", "Pagina https://beinternetawesome.withgoogle.com/en_us/educators: 'This work is licensed under a Creative Commons Attribution 4.0 International License.' (PDF nao repete a licenca)", "A"),
 "google-seja-incrivel": ("CC BY 4.0 na versao EN; PT-BR NAO VERIFICADA", "Pagina pt-br nao traz texto de licenca legivel; PDF PT-BR sem licenca no texto", "B (ate confirmar)"),
}
def ev(slug):
    for k, v in EV.items():
        if slug.startswith(k): return v
    return ("?", "?", "?")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()[:12]
def pages(p):
    r = subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout
    m = re.search(r"Pages:\s+(\d+)", r); return m.group(1) if m else "?"
rows = []; fails = []
seen_ok = set()
for l in csv.reader(open(ROOT + "/manifest.tsv"), delimiter="\t"):
    slug, st, url, fn, sz, lic = (l + [""] * 6)[:6]
    d = os.path.join(ROOT, slug, fn)
    if st == "OK" and os.path.exists(d): rows.append((slug, url, fn, os.path.getsize(d), pages(d), sha(d)))
    elif st != "OK" and not os.path.exists(os.path.join(ROOT, slug)): fails.append((slug, url))
ok_slugs = {r[0] for r in rows}
fails = [f for f in fails if f[0] not in ok_slugs]
out = ["# Indice de downloads - fontes internacionais (fase 1)", "",
 "Gerado por `tools/make_index.py` a partir de `manifest.tsv`. Cada arquivo esta em diretorio proprio (`<slug>/`). Conteudo baixado e NAO confiavel (nao executar; abrir so com pdftotext/pdftoppm). Limite: 40 MB por PDF.",
 "", "Classe: A = reutilizavel com atribuicao (cuidado com share-alike), B = so inspiracao de conceito, C = evitar. Detalhes e licencas em `research/referencias/fontes-internacionais.md`.", "",
 "## Baixados (%d arquivos, %.1f MB)" % (len(rows), sum(r[3] for r in rows) / 1e6), "",
 "| slug | arquivo | pag. | MB | sha256(12) | licenca | evidencia | classe | URL |", "|---|---|---|---|---|---|---|---|---|"]
for s, u, fn, sz, pg, h in sorted(rows):
    L, E, C = ev(s)
    out.append("| %s | %s | %s | %.2f | %s | %s | %s | %s | %s |" % (s, fn, pg, sz / 1e6, h, L, E, C, u))
out += ["", "## Tentados e que falharam (diretorio removido)", "", "| slug | URL | motivo provavel |", "|---|---|---|"]
why = {"codeorg": "404: PDFs antigos do Code.org foram retirados; planos de aula hoje so em studio.code.org (HTML)",
       "ncce": "404/URL assinada expirada; downloads do Teach Computing exigem conta STEM Learning (nao criada)",
       "cas-community": "arquivos do CAS Community exigem login/JS; nao baixavel sem cadastro",
       "devtech-cal": "URL devolve HTML (pagina), nao PDF",
       "helloruby": "404", "google-seja-incrivel-na-internet-curriculo": "403 na 1a tentativa (URL sem extensao necessaria); depois baixado OK"}
for s, u in sorted(set(fails)):
    m = next((v for k, v in why.items() if s.startswith(k)), "falha HTTP / nao-PDF")
    out.append("| %s | %s | %s |" % (s, u, m))
out += ["", "## Fontes avaliadas mas NAO baixadas (motivo)", "",
 "- Barefoot Computing: download exige login/cadastro (nao realizado). Licenca OGL verificada nos Termos.",
 "- Teach Computing Curriculum (NCCE): exige conta STEM Learning (nao realizada). Licenca OGL v3.0 verificada nos Termos.",
 "- Code.org CSF A-F: planos de aula so em HTML (studio.code.org); PDFs 404. Licenca CC BY-NC-SA 4.0 verificada nos Termos.",
 "- Hello Ruby: atividades em paginas web (helloruby.com/play), sem arquivo PDF direto; licenca CC BY-NC-SA 4.0 verificada.",
 "- Google ECT / CS First, Kodable, Bee-Bot/TTS, Lightbot, TPT, Etsy, Twinkl: material proprietario ou pago; nao baixado (so descricao/preco).",
 "- Digital Technologies Hub (AU), CS4FN, Bebras oficial, Computer Science Field Guide: bloqueio anti-bot/403 ou fora de escopo de idade; ver fontes-internacionais.md.",
 ]
open(ROOT + "/INDEX.md", "w").write("\n".join(out) + "\n")
print("ok", len(rows), "fails", len(fails))
