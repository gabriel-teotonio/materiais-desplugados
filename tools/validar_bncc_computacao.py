#!/usr/bin/env python3
"""Valida research/bncc/computacao-codigos.json contra o PDF oficial do Anexo.

Uso:  python3 -I validar_bncc_computacao.py <anexo.pdf> <computacao-codigos.json> [relatorio.txt]

Verificacoes (todas independentes do extrator geometrico: usam `pdftotext -raw`):
 (a) contagem de codigos por ano/prefixo no texto do PDF == contagem no JSON
 (b) todo codigo do JSON aparece no texto do PDF
 (c) todo codigo que aparece no texto do PDF esta no JSON
 (d) texto literal de cada habilidade aparece (normalizando espacos) na pagina indicada
 (e) rotulos de eixo/objeto aparecem na pagina indicada (comparacao sem espacos)
 (f) sem codigos duplicados; numeracao sequencial por prefixo (anomalias listadas)
 (g) textos de explicacao/exemplos oficiais reencontrados na pagina indicada
"""
import collections
import json
import re
import subprocess
import sys

CODE_ANY = re.compile(r'E[IFM]\d{2}CO\d{2,3}')
CODE_PAR = re.compile(r'\((E[IFM]\d{2}CO\d{2,3})\)')


def norm(s):
    s = re.sub(r'\s+', ' ', s).strip()
    return re.sub(r'(?<=\S)-\s+(?=[a-zà-ú])', '-', s)  # hifen de quebra de linha


def nospace(s):
    return re.sub(r'\s+', '', s)


def main(pdf, js, rel=None):
    out = []

    def P(msg=''):
        out.append(msg)
        print(msg)

    raw = subprocess.run(['pdftotext', '-raw', pdf, '-'], capture_output=True, text=True, check=True).stdout
    pages = raw.split('\f')
    dados = json.load(open(js, encoding='utf-8'))
    ok = True

    # (a) contagens por prefixo ano (EF01, EF02, ..., EF15, EF69, EI03, EM13)
    pdf_par = CODE_PAR.findall(raw)
    cont_pdf = collections.Counter(c[:4] for c in pdf_par)
    cont_json = collections.Counter(r['codigo'][:4] for r in dados)
    P('(a) Contagem de codigos por prefixo (PDF entre parenteses | JSON):')
    for k in sorted(set(cont_pdf) | set(cont_json)):
        flag = 'OK' if cont_pdf[k] == cont_json[k] else 'DIVERGE'
        if flag != 'OK':
            ok = False
        P(f'    {k}: PDF={cont_pdf[k]:3d} JSON={cont_json[k]:3d}  {flag}')
    P(f'    total PDF={len(pdf_par)} JSON={len(dados)}')

    # (b) JSON -> PDF
    todos_pdf = set(CODE_ANY.findall(raw))
    json_codes = [r['codigo'] for r in dados]
    falta_b = [c for c in json_codes if c not in todos_pdf]
    P(f'(b) codigos do JSON ausentes no texto do PDF: {falta_b or "nenhum"}')
    ok &= not falta_b

    # (c) PDF -> JSON
    falta_c = sorted(todos_pdf - set(json_codes))
    P(f'(c) codigos do PDF ausentes no JSON: {falta_c or "nenhum"}')
    ok &= not falta_c
    nao_par = sorted(set(CODE_ANY.findall(CODE_PAR.sub('', raw))))
    P(f'    ocorrencias de codigos fora de parenteses no PDF (referencias cruzadas): {nao_par or "nenhuma"}')

    # (d) texto literal por pagina
    ruins = []
    for r in dados:
        pg = norm(pages[r['pagina'] - 1])
        if norm(r['habilidade_literal']) not in pg:
            ruins.append(r['codigo'])
    P(f'(d) habilidades cujo texto literal NAO foi achado na pagina indicada: {ruins or "nenhuma"} ({len(dados) - len(ruins)}/{len(dados)} conferidas)')
    ok &= not ruins

    # (e) rotulos
    ruins_e = []
    for r in dados:
        pg = nospace(pages[r['pagina'] - 1])
        for rot in r['rotulos_literais_pdf']:
            alvo = nospace(re.sub(r'\s*\(cont\.\)', '', rot)).replace('responsabilidade', 'responsabilidade')
            alvo2 = nospace(rot)
            if alvo not in pg and alvo2 not in pg and nospace(rot.replace('responsabilidad e', 'responsabilidade')) not in pg:
                # texto vertical (eixo) sai invertido/quebrado no -raw: aceita comparar palavras
                palavras = [w for w in re.split(r'\s+', rot) if len(w) > 3]
                if not all(nospace(w) in pg for w in palavras):
                    ruins_e.append((r['codigo'], rot[:50]))
    P(f'(e) rotulos de eixo/objeto nao achados na pagina: {ruins_e or "nenhum"}')
    ok &= not ruins_e

    # (f) duplicatas e sequencia
    dup = [c for c, n in collections.Counter(json_codes).items() if n > 1]
    P(f'(f) codigos duplicados no JSON: {dup or "nenhum"}')
    ok &= not dup
    anom = []
    por_prefixo = collections.defaultdict(list)
    for c in json_codes:
        por_prefixo[c[:4]].append(c)
    for k, cs in por_prefixo.items():
        nums = [int(c[6:]) for c in cs]
        esperado = list(range(1, len(cs) + 1))
        if nums != esperado:
            anom.append((k, [c for c in cs if len(c) != 8 or int(c[6:]) != cs.index(c) + 1]))
    P(f'    anomalias de numeracao/formato (codigo impresso != padrao de 8 caracteres): {anom or "nenhuma"}')
    for r in dados:
        if r['codigo'] != r['codigo_normalizado']:
            P(f'    NOTA: {r["codigo"]} (como impresso no PDF, p.{r["pagina"]}) normalizado -> {r["codigo_normalizado"]}')

    # (g) explicacao / exemplos oficiais por pagina
    ruins_g, tot_g = [], 0
    for r in dados:
        if not r.get('pagina_explicacao'):
            continue
        pg = norm(pages[r['pagina_explicacao'] - 1])
        for k in ('explicacao_oficial', 'exemplos_oficiais'):
            v = r.get(k)
            if not v:
                continue
            tot_g += 1
            if norm(v) not in pg:
                ruins_g.append((r['codigo'], k))
    P(f'(g) textos de explicacao/exemplos nao achados na pagina indicada: {ruins_g or "nenhum"} ({tot_g - len(ruins_g)}/{tot_g} conferidos)')
    ok &= not ruins_g

    P('RESULTADO GERAL: ' + ('PASSOU em todas as verificacoes' if ok else 'FALHOU - ver divergencias acima'))
    if rel:
        open(rel, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    return 0 if ok else 1


if __name__ == '__main__':
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
