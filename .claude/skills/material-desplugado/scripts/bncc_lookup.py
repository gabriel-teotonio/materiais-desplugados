#!/usr/bin/env python3
"""bncc_lookup.py — consulta os códigos OFICIAIS (data/*.json). Nunca digite código BNCC de memória: consulte aqui.

  bncc_lookup.py --codigo EF01CO01
  bncc_lookup.py --ano 1 [--eixo pensamento] [--buscar sequência]
  bncc_lookup.py --etapa anos-iniciais --buscar algoritmo
  bncc_lookup.py --pre [--buscar padrão]     (pré-escola: EI03CO..)
  bncc_lookup.py --ano 3 -v                  (-v mostra os exemplos oficiais; EF15 aparece para 1º–5º, EF69 para 6º–9º)
  bncc_lookup.py --listar-anos
Filtros combinam (E). --json devolve JSON. Fontes: data/bncc-computacao.json (+ data/bncc-outros.json se existir).
"""
import argparse, json, re, sys, unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def norm(s: str) -> str:
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()


def carregar() -> list:
    itens = []
    for f in sorted(DATA.glob("bncc-*.json")):
        for it in json.loads(f.read_text(encoding="utf-8")):
            it.setdefault("fonte", f.stem)
            itens.append(it)
    if not itens:
        sys.exit("Nenhum data/bncc-*.json encontrado — rode a fase de pesquisa BNCC primeiro.")
    return itens


def anos_do_item(cod: str):
    """Anos que o código cobre: EF15 -> 1..5; EF69 -> 6..9; EF0N -> N; EI03 -> 'pre'; EM -> 'medio'."""
    cod = cod.upper()
    m = re.match(r"EF(\d\d)", cod)
    if m:
        a = m.group(1)
        return set(range(int(a[0]), int(a[1]) + 1)) if a[0] != "0" and int(a[1]) > int(a[0]) else {int(a)}
    if cod.startswith("EI"): return {"pre"}
    if cod.startswith("EM"): return {"medio"}
    return set()


def filtrar(itens, a):
    out = []
    for it in itens:
        txt = norm(" ".join(str(it.get(k, "")) for k in ("codigo", "eixo", "objeto_conhecimento", "habilidade", "etapa", "ano_ou_faixa")))
        if a.codigo and it["codigo"].upper() != a.codigo.upper(): continue
        if a.eixo and norm(a.eixo) not in norm(it.get("eixo", "")): continue
        if a.etapa and norm(a.etapa) not in norm(it.get("etapa", "")): continue
        if a.ano is not None and a.ano not in anos_do_item(it["codigo"]): continue
        if a.pre and "pre" not in anos_do_item(it["codigo"]): continue
        if not a.etapa and not a.codigo and not a.medio and "medio" in anos_do_item(it["codigo"]): continue  # fora do escopo do produto
        if a.buscar and not all(norm(w) in txt for w in a.buscar.split()): continue
        out.append(it)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--codigo"); ap.add_argument("--ano", type=int); ap.add_argument("--eixo"); ap.add_argument("--etapa")
    ap.add_argument("--pre", action="store_true", help="Educação Infantil / pré-escola (EI03CO..)")
    ap.add_argument("--medio", action="store_true", help="inclui Ensino Médio (fora do escopo padrão)")
    ap.add_argument("-v", "--verbose", action="store_true", help="mostra exemplos oficiais")
    ap.add_argument("--buscar"); ap.add_argument("--json", action="store_true"); ap.add_argument("--listar-anos", action="store_true")
    a = ap.parse_args()
    itens = carregar()
    if a.listar_anos:
        from collections import Counter
        for k, v in sorted(Counter((i.get("etapa"), i.get("ano_ou_faixa")) for i in itens).items(), key=str): print(v, k)
        return
    r = filtrar(itens, a)
    if a.json: print(json.dumps(r, ensure_ascii=False, indent=1)); return
    for it in r:
        print(f"{it['codigo']}  [{it.get('etapa','')} · {it.get('ano_ou_faixa','')}] eixo: {it.get('eixo','')}")
        if it.get("objeto_conhecimento"): print(f"   objeto: {it['objeto_conhecimento']}")
        print(f"   {it['habilidade']}")
        if a.verbose and it.get("exemplos_oficiais"): print(f"   exemplos oficiais: {it['exemplos_oficiais']}")
        print()
    print(f"{len(r)} resultado(s)", file=sys.stderr)
    sys.exit(0 if r else 2)


if __name__ == "__main__":
    main()
