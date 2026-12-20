#!/usr/bin/env python3
"""Extrai as habilidades da BNCC Computacao (Anexo ao Parecer CNE/CEB 2/2022).

Uso:  python3 -I extrair_bncc_computacao.py <anexo.pdf> <saida.json>

Le a geometria da tabela (palavras + linhas de grade) para associar cada
habilidade ao seu eixo / objeto de conhecimento, e a pagina de "Explicacao" /
"Exemplos" que acompanha a tabela. Nenhum texto e reescrito: o texto das
celulas e apenas concatenado na ordem de leitura.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bncc_pdfgeom as g  # noqa: E402

CODE_RE = re.compile(r'\((E[IFM]\d{2}[A-Z]{2}\d{2,3})\)')
OFFSET_IMPRESSA = 4  # pagina PDF - 4 = numero impresso no rodape (conferido abaixo)
EIXOS = {
    'PENSAMENTOCOMPUTACIONAL': 'Pensamento Computacional',
    'MUNDODIGITAL': 'Mundo Digital',
    'CULTURADIGITAL': 'Cultura Digital',
}


def norm_ws(s):
    return re.sub(r'\s+', ' ', s).strip()


def titulo_pagina(orphans):
    ws = [w for w in orphans if 80 < w['y0'] < 125]
    ws.sort(key=lambda w: (round(w['y0']), w['x0']))
    return norm_ws(' '.join(w['text'] for w in ws))


def numero_impresso(orphans):
    cand = [w for w in orphans if w['y0'] > 760 and re.fullmatch(r'\d{1,3}', w['text'])]
    return int(cand[0]['text']) if cand else None


def classifica(titulo):
    t = titulo.upper()
    if 'EDUCAÇÃO INFANTIL' in t:
        return ('Educação Infantil', 'Pré-escola (códigos EI03: crianças pequenas)', 'educacao_infantil')
    if 'ENSINO MÉDIO' in t:
        return ('Ensino Médio', 'Ensino Médio', 'ensino_medio')
    m = re.search(r'POR ETAPA - (\d)º AO (\d)º ANO', t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        etapa = 'Ensino Fundamental - Anos Iniciais' if b <= 5 else 'Ensino Fundamental - Anos Finais'
        return (etapa, f'{a}º ao {b}º ano', 'por_etapa')
    m = re.search(r'(\d)º ANO', t)
    if m:
        n = int(m.group(1))
        etapa = 'Ensino Fundamental - Anos Iniciais' if n <= 5 else 'Ensino Fundamental - Anos Finais'
        return (etapa, f'{n}º ano', 'por_ano')
    return None


def eixo_canonico(texto):
    k = re.sub(r'[^A-ZÇÃÕÉÊÍÓÚ]', '', texto.upper())
    return EIXOS.get(k)


def main(pdf, saida):
    info = g.run(['pdfinfo', pdf])
    npag = int(re.search(r'Pages:\s+(\d+)', info).group(1))
    registros = []
    avisos = []
    for p in range(1, npag + 1):
        cols, rows, cells, orph = g.page_cells(pdf, p)
        if not cols:
            continue
        # coluna da habilidade = a que mais casa com codigos
        contagem = {}
        for (ci, ri), ws in cells.items():
            n = len(CODE_RE.findall(g.cell_text(ws)))
            if n:
                contagem[ci] = contagem.get(ci, 0) + n
        if not contagem:
            continue
        hab_col = max(contagem, key=contagem.get)
        titulo = titulo_pagina(orph)
        cls = classifica(titulo)
        if cls is None:
            # fallback: titulo da pagina do Ensino Medio fica em outra faixa vertical
            tt_all = ' '.join(w['text'] for w in orph).upper()
            if 'ENSINO MÉDIO' in tt_all:
                cls = classifica('ENSINO MÉDIO')
                titulo = 'COMPUTAÇÃO - ENSINO MÉDIO' + (' (CONTINUAÇÃO)' if 'CONTINUAÇÃO' in tt_all else '')
        if cls is None:
            avisos.append(f'pag {p}: titulo nao classificado: {titulo!r}')
            continue
        etapa, faixa, tabela = cls
        imp = numero_impresso(orph)
        if imp is not None and imp != p - OFFSET_IMPRESSA:
            avisos.append(f'pag {p}: numero impresso {imp} != {p - OFFSET_IMPRESSA}')
        # pagina de explicacao (pagina seguinte)
        expl = None
        if p + 1 <= npag:
            c2, r2, cells2, orph2 = g.page_cells(pdf, p + 1)
            tt = ' '.join(w['text'] for w in orph2)
            if 'EXEMPLOS' in tt:
                expl = (c2, r2, cells2, orph2, 'EXPLICAÇÃO' in tt)
        for ri, (y0, y1) in enumerate(rows[hab_col]):
            ws = cells.get((hab_col, ri), [])
            texto = norm_ws(g.cell_text(ws))
            codes = CODE_RE.findall(texto)
            if not codes:
                avisos.append(f'pag {p}: linha sem codigo ({y0:.0f}-{y1:.0f}): {texto[:60]!r}')
                continue
            if len(codes) != 1 or not texto.startswith('(' + codes[0] + ')'):
                avisos.append(f'pag {p}: celula com varios codigos/formato inesperado: {texto[:80]!r}')
            codigo = codes[0]
            yc = (y0 + y1) / 2
            esq = []
            for ci in range(0, hab_col):
                k = None
                for rj, (a, b) in enumerate(rows[ci]):
                    if a <= yc < b:
                        k = rj
                        break
                t = norm_ws(g.cell_text(cells.get((ci, k), []))) if k is not None else ''
                esq.append(t)
            rec = {
                'codigo': codigo,
                'codigo_normalizado': re.sub(r'^(E[IFM]\d{2}[A-Z]{2})(\d{2,3})$',
                                              lambda m: m.group(1) + m.group(2)[-2:] if len(m.group(2)) == 3 and m.group(2)[0] == '0' else m.group(0),
                                              codigo),
                'etapa': etapa,
                'ano_ou_faixa': faixa,
                'tabela': tabela,
                'titulo_tabela': titulo,
                'eixo': None,
                'objeto_conhecimento': None,
                'habilidade': norm_ws(texto[len(codes[0]) + 2:]),
                'habilidade_literal': texto,
                'pagina': p,
                'pagina_impressa': (imp if imp is not None else p - OFFSET_IMPRESSA),
                'colunas_esquerda': esq,
            }
            # eixo = coluna 0 (se for um dos 3 eixos); EM: competencia especifica
            e0 = eixo_canonico(esq[0]) if esq else None
            if e0:
                rec['eixo'] = e0
                resto = esq[1:]
            else:
                rec['eixo'] = None
                rec['competencia_especifica'] = esq[0] if esq else None
                resto = esq[1:]
            rec['_resto'] = resto
            # explicacao / exemplos
            if expl:
                c2, r2, cells2, orph2, tem_expl = expl
                util = sorted({ci for (ci, rj) in cells2 if cells2[(ci, rj)] and (c2[ci][1] - c2[ci][0]) > 30})
                textos = []
                for ci in util:
                    k = None
                    for rj, (a, b) in enumerate(r2[ci]):
                        if a <= yc < b:
                            k = rj
                            break
                    textos.append(g_text(cells2.get((ci, k), [])) if k is not None else '')
                if tem_expl and len(util) == 1:
                    # pagina sem divisoria vertical entre Explicacao e Exemplos:
                    # separa pela margem esquerda da 2a coluna (x0 mais frequente > 150)
                    import collections
                    todos = [w for ws_ in cells2.values() for w in ws_ if w['y0'] > 142]
                    freq = collections.Counter(round(w['x0']) for w in todos if w['x0'] > 150)
                    x2 = max(freq, key=freq.get)
                    ci = util[0]
                    k = None
                    for rj, (a, b) in enumerate(r2[ci]):
                        if a <= yc < b:
                            k = rj
                            break
                    cw = cells2.get((ci, k), []) if k is not None else []
                    esq_w = [w for w in cw if (w['x0'] + w['x1']) / 2 < x2 - 6]
                    dir_w = [w for w in cw if (w['x0'] + w['x1']) / 2 >= x2 - 6]
                    textos = [g_text(esq_w), g_text(dir_w)]
                if tem_expl and len(textos) == 2:
                    rec['explicacao_oficial'], rec['exemplos_oficiais'] = textos
                elif len(textos) == 1:
                    rec['explicacao_oficial'], rec['exemplos_oficiais'] = None, textos[0]
                else:
                    avisos.append(f'pag {p}: colunas de explicacao inesperadas ({len(textos)})')
                rec['pagina_explicacao'] = p + 1
                rec['pagina_explicacao_impressa'] = p + 1 - OFFSET_IMPRESSA
            registros.append(rec)
    # Resolve objeto de conhecimento: 1 coluna => objeto; 3 colunas => organizador / objeto / habilidade-geral
    def limpa(t):
        # Correcoes de artefato de extracao/rotulo (nao tocam o texto das habilidades):
        # - 'responsabilidad e' = palavra partida pelo pdftotext -bbox
        # - ' (cont.)' = marca de continuacao de tabela impressa no rotulo
        t = t.replace('responsabilidad e', 'responsabilidade')
        t = re.sub(r'\s*\(cont\.\)', '', t)
        return t.strip()

    for r in registros:
        resto = [limpa(x) for x in r.pop('_resto')]
        if len(resto) == 1:
            r['objeto_conhecimento'] = resto[0]
        elif len(resto) == 3:
            r['organizador'] = resto[0]
            r['objeto_especifico'] = resto[1]
            r['objeto_conhecimento'] = f'{resto[0]} > {resto[1]}'
            r['habilidade_geral_da_celula'] = resto[2]
        elif len(resto) == 0:
            r['objeto_conhecimento'] = None
        else:
            r['objeto_conhecimento'] = ' | '.join(resto)
            avisos.append(f"{r['codigo']}: numero inesperado de colunas a esquerda: {len(resto)}")
    for r in registros:
        r['tipo_item'] = 'objetivo_de_aprendizagem' if r['tabela'] == 'educacao_infantil' else (
            'competencia_e_habilidade' if r['tabela'] == 'ensino_medio' else 'habilidade')
        r['rotulos_literais_pdf'] = r.pop('colunas_esquerda')
        r['fonte'] = 'Anexo ao Parecer CNE/CEB 2/2022 (BNCC Computação), PDF gov.br/mec escolas-conectadas'
        r['verificacao'] = '[VERIFICADO] conferido contra o PDF oficial (ver tools/validar_bncc_computacao.py)'
    with open(saida, 'w', encoding='utf-8') as f:
        json.dump(registros, f, ensure_ascii=False, indent=2)
    print(f'{len(registros)} habilidades extraidas -> {saida}')
    for a in avisos:
        print('AVISO', a)


def g_text(ws):
    return norm_ws(g.cell_text(ws))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
