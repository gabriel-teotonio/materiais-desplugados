#!/usr/bin/env python3
"""Extrai codigo -> texto das habilidades/objetivos da BNCC (EI + EF) a partir do
texto do PDF oficial (BNCC_EI_EF_110518_versaofinal_site.pdf).

Uso:
  python3 -I tools/extrair_bncc_original.py <layout.txt> <raw.txt> <saida.json>

  layout.txt = pdftotext -layout   (usado para EXTRAIR, preserva colunas)
  raw.txt    = pdftotext -raw      (usado para CONFERIR de forma independente)

Saida JSON: {codigo: {"texto":..., "pagina_pdf":N, "pagina_impressa":N-2, "conferido_raw":bool, "aviso":str}}
O texto do PDF e conteudo nao confiavel: so lemos como dado, nunca executamos nada dele.
"""
import json
import re
import sys

OFFSET_PAGINA = 2  # pagina impressa = pagina do PDF - 2 (conferido em EI03ET05: pdf 53 / impressa 51)

RE_EI = re.compile(r"\((EI0[123](?:CG|TS|EO|EF|ET)\d{2})\)")
RE_EF = re.compile(r"\((EF\d{2}[A-Z]{2}\d{2})\)")


def juntar(linhas):
    """Junta linhas de uma celula. Trata hifenizacao de quebra de linha.
    'adulto-' + '-leitor'  -> 'adulto-leitor'   (hifen duplicado = hifen real)
    'aprendi-' + 'zagens'  -> 'aprendizagens'   (hifen de quebra)
    """
    out = ""
    for ln in linhas:
        ln = ln.strip()
        if not ln:
            continue
        if not out:
            out = ln
            continue
        if out.endswith("-") and ln.startswith("-"):
            out = out + ln[1:]
        elif out.endswith("-") and ln[:1].islower() and len(out) > 1 and out[-2].isalpha():
            out = out[:-1] + ln
        else:
            out = out + " " + ln
    return re.sub(r"\s+", " ", out).strip()


def norm(t):
    return re.sub(r"[^0-9a-zà-ÿ]", "", t.lower())


def extrair_ei(linhas):
    """Retorna lista (codigo, texto). Colunas por posicao do codigo na linha de codigos."""
    res = []
    i = 0
    n = len(linhas)
    while i < n:
        ln = linhas[i]
        ms = list(RE_EI.finditer(ln))
        # linha de codigos: so codigos e espacos
        resto = RE_EI.sub("", ln).strip()
        if ms and not resto:
            cols = [(m.start(), m.group(1)) for m in ms]
            blocos = {c: [] for _, c in cols}
            j = i + 1
            while j < n and linhas[j].strip():
                if RE_EI.search(linhas[j]) and not RE_EI.sub("", linhas[j]).strip():
                    break
                for k, (pos, cod) in enumerate(cols):
                    fim = cols[k + 1][0] if k + 1 < len(cols) else None
                    seg = linhas[j][pos:fim] if fim else linhas[j][pos:]
                    blocos[cod].append(seg)
                j += 1
            for _, cod in cols:
                res.append((cod, juntar(blocos[cod])))
            i = j
        else:
            i += 1
    return res


def extrair_ef(linhas):
    res = []
    n = len(linhas)
    for i, ln in enumerate(linhas):
        ms = list(RE_EF.finditer(ln))
        if not ms:
            continue
        # so aceita se os codigos estao no inicio de coluna (inicio da linha ou apos >=3 espacos)
        validos = []
        for m in ms:
            if m.start() == 0 or ln[max(0, m.start() - 3):m.start()].strip() == "":
                validos.append(m)
        if not validos:
            continue
        cols = [(m.start(), m.group(1), m.end()) for m in validos]
        multi = len(cols) > 1
        for k, (pos, cod, fimcod) in enumerate(cols):
            fim = cols[k + 1][0] if k + 1 < len(cols) else None
            primeira = ln[fimcod:fim] if fim else ln[fimcod:]
            partes = [primeira]
            j = i + 1
            while j < n and linhas[j].strip():
                lj = linhas[j]
                if multi:
                    seg = lj[pos:fim] if fim else lj[pos:]
                else:
                    seg = lj
                if not seg.strip():
                    break
                if RE_EF.match(seg.strip()) and (seg.strip().startswith("(EF")):
                    break
                partes.append(seg)
                j += 1
            res.append((cod, juntar(partes)))
    return res


def mapa_raw(raw_text):
    """codigo -> texto normalizado (inicio) conforme o modo -raw (independente)."""
    linhas = raw_text.splitlines()
    out = {}
    cur = None
    buf = []

    def fecha():
        if cur is not None:
            t = norm(" ".join(buf))
            # guarda a maior ocorrencia (as primeiras ocorrencias podem ser citacoes curtas)
            if cur not in out or len(t) > len(out[cur]):
                out[cur] = t

    pat = re.compile(r"^\((E[IF]\d{2}[A-Z]{2}\d{2})\)\s*(.*)$")
    for ln in linhas:
        m = pat.match(ln.strip())
        if m:
            fecha()
            cur = m.group(1)
            buf = [m.group(2)]
        elif cur is not None:
            buf.append(ln)
    fecha()
    return out


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(2)
    layout = open(sys.argv[1], encoding="utf8").read()
    raw = open(sys.argv[2], encoding="utf8").read()
    paginas = layout.split("\f")
    candidatos = {}
    for idx, pg in enumerate(paginas):
        linhas = pg.splitlines()
        itens = extrair_ei(linhas) + extrair_ef(linhas)
        for cod, texto in itens:
            if len(texto) < 15:
                continue
            reg = {"texto": texto, "pagina_pdf": idx + 1, "pagina_impressa": idx + 1 - OFFSET_PAGINA}
            candidatos.setdefault(cod, []).append(reg)
    rawmap = mapa_raw(raw)

    def avaliar(cod, reg):
        """Confere um candidato contra o modo raw. Retorna (texto_final, aviso)."""
        e = norm(reg["texto"])
        r = rawmap.get(cod, "")
        if not r:
            return reg["texto"], "codigo nao encontrado no modo raw"
        if not r.startswith(e):
            # tenta o maior prefixo terminado em ponto final que bata com o raw
            t = reg["texto"]
            pos = len(t)
            while True:
                pos = t.rfind(". ", 0, pos)
                if pos < 0:
                    return reg["texto"], "texto do layout difere do raw"
                cand = t[: pos + 1]
                if r.startswith(norm(cand)):
                    return cand, ""
        if not reg["texto"].rstrip().endswith((".", ")", "\u201d", "!", "?")):
            return reg["texto"], "texto nao termina em pontuacao final (verificar truncamento)"
        return reg["texto"], ""

    todos = {}
    nok = naok = 0
    for cod, regs in candidatos.items():
        escolhido = None
        for reg in reversed(regs):  # prefere a ultima ocorrencia (secao propria; a primeira pode ser exemplo da introducao)
            t, aviso = avaliar(cod, reg)
            if not aviso:
                escolhido = dict(reg, texto=t, aviso="", conferido_raw=True)
                break
        if escolhido is None:
            reg = max(regs, key=lambda x: len(x["texto"]))
            t, aviso = avaliar(cod, reg)
            escolhido = dict(reg, texto=t, aviso=aviso, conferido_raw=False)
        todos[cod] = escolhido
        if escolhido["aviso"]:
            naok += 1
        else:
            nok += 1
    with open(sys.argv[3], "w", encoding="utf8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"codigos extraidos: {len(todos)} | conferidos no raw: {nok} | com aviso: {naok}")
    for cod, reg in sorted(todos.items()):
        if reg["aviso"]:
            print("AVISO", cod, reg["aviso"], "|", reg["texto"][:90])


if __name__ == "__main__":
    main()
