#!/usr/bin/env python3
"""Gera research/bncc/computacao-oficial.md a partir do JSON validado e dos PDFs oficiais.

Uso: python3 -I gerar_md_bncc_computacao.py <dir_fontes_bncc_computacao> <computacao-codigos.json> <computacao-validacao.txt> <saida.md>

Todo texto oficial (habilidades, premissas, competencias, definicoes, artigos) e
copiado dos PDFs por marcadores de inicio/fim: se um marcador nao for achado o
script falha (nao ha texto digitado a mao). Comentarios do autor ficam em
blocos "Nota:".
"""
import collections
import json
import os
import re
import subprocess
import sys

NOISE = [
    re.compile(r'^\d{1,3}$'),
    re.compile(r'^PROCESSO Nº:'),
    re.compile(r'^Ivan Siqueira – 1050'),
    re.compile(r'^Associação Brasileira de Mantenedoras'),
    re.compile(r'^SHN Quadra'),
    re.compile(r'^Telefone: \(61\)'),
    re.compile(r'^DIÁRIO OFICIAL DA UNIÃO$'),
]


def pages_of(pdf):
    raw = subprocess.run(['pdftotext', '-raw', pdf, '-'], capture_output=True, text=True, check=True).stdout
    out = []
    for p in raw.split('\f'):
        lines = [l for l in p.split('\n') if l.strip() and not any(n.match(l.strip()) for n in NOISE)]
        out.append(re.sub(r'\s+', ' ', ' '.join(lines)).strip())
    return out


class Fontes:
    def __init__(self, base):
        self.base = base
        self.cache = {}

    def pdf(self, rel):
        return os.path.join(self.base, rel)

    def pages(self, rel):
        if rel not in self.cache:
            self.cache[rel] = pages_of(self.pdf(rel))
        return self.cache[rel]

    def quote(self, rel, start, end, offset=0):
        """Devolve (texto, pag_ini, pag_fim) copiado literalmente entre marcadores."""
        pgs = self.pages(rel)
        joined, starts = '', []
        for t in pgs:
            starts.append(len(joined))
            joined += t + ' '
        i = joined.find(start)
        if i < 0:
            raise SystemExit(f'marcador inicial nao encontrado em {rel}: {start!r}')
        j = joined.find(end, i)
        if j < 0:
            raise SystemExit(f'marcador final nao encontrado em {rel}: {end!r}')
        j += len(end)
        pi = max(k for k, s in enumerate(starts) if s <= i) + 1
        pj = max(k for k, s in enumerate(starts) if s <= j - 1) + 1
        return joined[i:j].strip(), pi, pj


def pag_txt(pi, pj, imp_offset=None):
    if pi == pj:
        return f'PDF p.{pi}'
    return f'PDF pp.{pi}-{pj}'


def bq(texto, itens=None):
    if itens:
        partes = re.split(r'\s+(?=\d+[.)]\s)', texto)
        return '\n'.join('> ' + p for p in partes)
    return '> ' + texto


def main(base, js, val, saida):
    F = Fontes(base)
    dados = json.load(open(js, encoding='utf-8'))
    validacao = open(val, encoding='utf-8').read()
    L = []
    A = L.append

    ANEXO = '05-anexo-gov-escolas-conectadas/anexo.pdf'
    PARECER = '04-parecer-gov/parecer.pdf'
    RES22 = '02-resolucao-abmes/resolucao.pdf'
    PAR25 = '06-parecer-2025-gov/pceb004_25.pdf'
    RES25 = '07-resolucao-2025-gov/rceb002_25.pdf'
    BNCC = '09-bncc-ei-ef-mec-retry/BNCC_EI_EF.pdf'

    cont = collections.Counter()
    for r in dados:
        cont[(r['etapa'], r['ano_ou_faixa'], r['tabela'])] += 1

    A('# BNCC Computação — extração oficial (texto literal)')
    A('')
    A('> Arquivo gerado por `tools/gerar_md_bncc_computacao.py` a partir de `research/bncc/computacao-codigos.json` e dos PDFs oficiais em `research/fontes-pdf/bncc-computacao/`. Não editar à mão: regenerar. Todo texto oficial é copiado do PDF por marcadores; comentários do autor aparecem apenas em blocos marcados "Nota:".')
    A('')
    A('## 0. Resultado da validação (topo, conforme exigido)')
    A('')
    A('Script: `python3 -I tools/validar_bncc_computacao.py <anexo.pdf> research/bncc/computacao-codigos.json research/bncc/computacao-validacao.txt` (saída completa em `research/bncc/computacao-validacao.txt`).')
    A('')
    A('```text')
    A(validacao.rstrip())
    A('```')
    A('')
    A('Resumo: (a) contagem por ano confere com o texto do PDF; (b) todo código do JSON aparece no texto do PDF; (c) nenhum código do PDF ficou fora do JSON; (d) o texto literal de cada uma das 141 habilidades (e (g) dos 271 textos de explicação/exemplos) foi reencontrado na página indicada, lido por um segundo método (`pdftotext -raw`) independente da leitura geométrica usada para extrair.')
    A('')
    A('Legenda: **[VERIFICADO]** = conferido contra o PDF oficial baixado. **[SECUNDÁRIO]** = só vem de site/documento não oficial (com URL). Numeração de página: "PDF p.N" é a página do arquivo; "impressa N" é o número no rodapé do Anexo (PDF p. − 4).')
    A('')

    # ---------------- 1 FONTES
    A('## 1. Fontes utilizadas')
    A('')
    A('| # | Documento | Status | Onde está no repositório | URL |')
    A('|---|---|---|---|---|')
    A('| 1 | **Anexo ao Parecer CNE/CEB nº 2/2022** — "Computação na Educação Básica – Complemento à BNCC" (75 pp.; tabelas de competências e habilidades) | [VERIFICADO] fonte principal | `research/fontes-pdf/bncc-computacao/05-anexo-gov-escolas-conectadas/anexo.pdf` | https://www.gov.br/mec/pt-br/escolas-conectadas/AnexoaoParecerCNECEBn22022BNCCComputao.pdf |')
    A('| 2 | **Parecer CNE/CEB nº 2/2022** (aprovado 17/2/2022; homologado, DOU 3/10/2022, Seção 1, p. 55) — 34 pp. | [VERIFICADO] | `.../04-parecer-gov/parecer.pdf` | https://www.gov.br/mec/pt-br/cne/pdf/bncc-ensino-medio/parecer-cne-ceb-no-2-2022-aprovado-em-17-de-fevereiro-de-2022 |')
    A('| 3 | **Resolução CNE/CEB nº 1, de 4/10/2022** (DOU 6/10/2022, Seção 1, p. 33) | [VERIFICADO] texto do DOU (cópia hospedada pela ABMES) | `.../02-resolucao-abmes/resolucao.pdf` | https://abmes.org.br/public/arquivos/legislacoes/Resolucao-CNE-CEB-001-2022-10-04.pdf |')
    A('| 4 | **Resolução CNE/CEB nº 2/2025** (21/3/2025; DOU 24/3/2025, p. 34) — Educação Digital e Midiática | [VERIFICADO] | `.../07-resolucao-2025-gov/rceb002_25.pdf` | https://www.gov.br/mec/pt-br/cne/2025/marco/rceb002_25.pdf |')
    A('| 5 | Parecer CNE/CEB nº 4/2025 (base da Resolução 2/2025), 63 pp. | baixado; não detalhado aqui | `.../06-parecer-2025-gov/pceb004_25.pdf` | https://www.gov.br/mec/pt-br/cne/2025/Fevereiro%202025/pceb004_25.pdf |')
    A('| 6 | BNCC Educação Infantil e Ensino Fundamental (MEC) — só para conferir a faixa etária do código EI03 | [VERIFICADO] | `.../09-bncc-ei-ef-mec-retry/BNCC_EI_EF.pdf` (PDF com xref danificado; lido via Ghostscript) | http://basenacionalcomum.mec.gov.br/images/BNCC_EI_EF_110518_versaofinal_site.pdf |')
    A('| 7 | Referencial Curricular de Canoas/RS — Computação (cópia adaptada das habilidades) | [SECUNDÁRIO] usado só como checagem cruzada, **não** como fonte | `.../10-secundario-canoas/RCC-COMPUTACAO.pdf` | https://www.canoas.rs.gov.br/wp-content/uploads/2024/12/RCC-COMPUTACAO.pdf |')
    A('| 8 | Diretrizes complementares para a implementação da educação digital e computação (SME São Paulo, 6 pp.) | [SECUNDÁRIO] baixado, não usado como fonte | `.../11-secundario-sp-diretrizes/diretrizes-sp.pdf` | https://acervodigital.sme.prefeitura.sp.gov.br/wp-content/uploads/2025/11/Diretrizes-complementares-para-a-implementacao-da-educacao-digital-e-computacao.pdf |')
    A('')
    A('Hashes SHA-256 dos arquivos principais (para rastreabilidade): ver seção 9.')
    A('')
    A('> Nota: o link antigo do portal do MEC (`portal.mec.gov.br/docman/fevereiro-2022-pdf/236791-anexo-ao-parecer-cneceb-n-2-2022-bncc-computacao/file`) não respondeu a `curl` (sem resposta/timeout) e a URL gov.br retorna 404 para `curl` simples, mas foi obtida via WebFetch (mesmo arquivo, metadados: título "Computação na Educação Básica - Complemento à BNCC", Affinity Publisher, criado em 13/04/2022). Não foi possível comparar byte a byte com a cópia do portal.mec.gov.br; ver Lacunas (seção 8).')
    A('')

    # ---------------- 2 ESTRUTURA
    A('## 2. Estrutura do documento oficial')
    A('')
    A('### 2.1 Os atos normativos')
    A('')
    t, pi, pj = F.quote(RES22, 'Art. 1º A presente Resolução', 'entra em vigor em 1º de novembro de 2022.')
    A(f'**Resolução CNE/CEB nº 1/2022 — texto integral dos artigos** ({pag_txt(pi, pj)} da cópia do DOU) [VERIFICADO]:')
    A('')
    A(bq(re.sub(r'\s+(?=(§|Art\.) )', '\n> \n> ', t)))
    A('')
    A('> Nota: o art. 1º, § 2º diz que "o desenvolvimento e formulação dos currículos deve considerar as tabelas de competências e habilidades anexas" — ou seja, as tabelas do Anexo (extraídas aqui) são o conteúdo normativo para currículos e materiais.')
    A('')
    A('### 2.2 Organização do Anexo (sumário real do PDF)')
    A('')
    A('| Seção do Anexo | Páginas impressas | Páginas PDF | Códigos |')
    A('|---|---|---|---|')
    A('| A etapa da Educação Infantil (premissas + tabelas) | 1 e 2–10 | 5–14 | EI03CO01–EI03CO11 (11) |')
    A('| A etapa do Ensino Fundamental (competências) | 11 | 15 | — |')
    A('| 1º ano | 12–15 | 16–19 | EF01CO01–07 (7) |')
    A('| 2º ano | 16–17 | 20–21 | EF02CO01–06 (6) |')
    A('| 3º ano | 18–23 | 22–27 | EF03CO01–09 (9) |')
    A('| 4º ano | 24–27 | 28–31 | EF04CO01–08 (8) |')
    A('| 5º ano | 28–33 | 32–37 | EF05CO01–10 e "EF05CO011" (11) |')
    A('| **Por etapa — 1º ao 5º ano** | 34–37 | 38–41 | EF15CO01–09 (9) |')
    A('| 6º ano | 38–41 | 42–45 | EF06CO01–10 (10) |')
    A('| 7º ano | 42–47 | 46–51 | EF07CO01–11 (11) |')
    A('| 8º ano | 48–51 | 52–55 | EF08CO01–11 (11) |')
    A('| 9º ano | 52–55 | 56–59 | EF09CO01–10 (10) |')
    A('| **Por etapa — 6º ao 9º ano** | 56–59 | 60–63 | EF69CO01–12 (12) |')
    A('| A etapa do Ensino Médio (competências + tabelas) | 61–… | 65–75 | EM13CO01–26 (26) — fora do escopo do produto |')
    A('')
    A('> Nota: o Anexo traz **duas tabelas paralelas** para o Ensino Fundamental: (i) habilidades **ano a ano** (EF01…EF09) e (ii) habilidades **por etapa** (EF15CO.. para 1º–5º e EF69CO.. para 6º–9º), que são versões agregadas/sintéticas das mesmas ideias. Não somar as duas tabelas ao contar "quantas habilidades existem". Contagem por tabela: Anos Iniciais por ano = 41 (7+6+9+8+11), por etapa (EF15) = 9; Anos Finais por ano = 42 (10+11+11+10), por etapa (EF69) = 12; Educação Infantil = 11; Ensino Médio = 26; total de códigos no Anexo = 141.')
    A('')
    A('Colunas de cada tabela, como impressas: Educação Infantil = **EIXO | OBJETIVO DE APRENDIZAGEM**; 1º–5º ano e "por etapa" 1º–5º = **EIXO | OBJETO DE CONHECIMENTO | HABILIDADE**; 6º–9º e "por etapa" 6º–9º = **EIXO | OBJETO DE CONHECIMENTO (dois níveis: organizador e objeto) | HABILIDADE (uma coluna de habilidade geral + a habilidade com código)**. Cada tabela é seguida de uma página **EXPLICAÇÃO DA HABILIDADE | EXEMPLOS** (EI: só EXEMPLOS), reproduzida abaixo.')
    A('')
    A('### 2.3 Os 3 eixos (definição oficial, citada no Parecer)')
    A('')
    t, pi, pj = F.quote(PARECER, 'A área é organizada em 3 (três) eixos', 'manifestações culturais contextualizadas e críticas.')
    A(f'Parecer CNE/CEB 2/2022, {pag_txt(pi, pj)} [VERIFICADO] (o Parecer cita aqui as Diretrizes da SBC):')
    A('')
    t = t.replace('conforme abaixo: [...]', 'conforme abaixo:\n> [...]')
    t = re.sub(r'\s+(?=[123]\. (Pensamento Computacional|Mundo Digital|Cultura Digital):)', '\n> \n> ', t)
    A(bq(t))
    A('')
    A('**Conceitos/pilares de cada eixo** — Parecer, PDF p.15, "Figura 2 – Eixos da Computação" (mapa mental; imagem, lida visualmente) [VERIFICADO na figura]:')
    A('')
    A('| Eixo | Conceitos/pilares da Figura 2 |')
    A('|---|---|')
    A('| Pensamento Computacional | Análise · Abstração · Automação |')
    A('| Mundo Digital | Codificação · Processamento · Distribuição |')
    A('| Cultura Digital | Tecnologia e Sociedade · Cidadania Digital · Letramento Digital |')
    A('')
    A('Definições do Glossário oficial (Parecer, Anexo – Glossário) [VERIFICADO]:')
    A('')
    for ini, fim in [
        ('Pensamento Computacional: Conjunto de habilidades', 'em diversas áreas do conhecimento.'),
        ('Mundo Digital: Compreende artefatos digitais', 'de maneira segura e confiável.'),
        ('Cultura Digital: Diz respeito', 'eficiente, contextualizada e crítica.'),
        ('Linguagem Digital: Refere-se', 'visualização e manipulação de dados.'),
        ('Fluência Digital: Habilidade de encontrar', 'buscar informações e insumos na internet.'),
    ]:
        t, pi, pj = F.quote(PARECER, ini, fim)
        A(f'- ({pag_txt(pi, pj)}) ' + t)
    A('')

    A('### 2.4 Competências específicas de Computação para o Ensino Fundamental (Anexo, impressa p.11)')
    A('')
    t, pi, pj = F.quote(ANEXO, '1. Compreender a Computação como uma área de conhecimento', 'questões de diferentes naturezas.')
    A(f'[VERIFICADO] Anexo, {pag_txt(pi, pj)} — "A ETAPA DO ENSINO FUNDAMENTAL — COMPETÊNCIAS":')
    A('')
    A(bq(t, itens=True).replace('\n> ', '\n> \n> '))
    A('')
    A('> Nota: o Ensino Médio tem sete competências próprias (Anexo PDF p.65), com texto diferente; a Educação Infantil **não** tem "competências", tem "premissas" e "objetivos de aprendizagem" (seção 3). As habilidades do Ensino Fundamental **não** vêm numeradas por competência no Anexo: a ligação habilidade ↔ competência é interpretativa e deve ser tratada como tal.')
    A('')
    A('### 2.5 Como o Parecer orienta as etapas (trechos literais úteis)')
    A('')
    t, pi, pj = F.quote(PARECER, 'A Computação permite vivenciar e explorar o mundo por meio de múltiplas formas', '(Ensino Médio).')
    A(f'Parecer, {pag_txt(pi, pj)}, seção "3. Competências Específicas de Computação para a Educação Básica" [VERIFICADO]:')
    A('')
    t = re.sub(r'\s+(?=\d\) )', '\n> \n> ', t)
    A(bq(t))
    A('')
    t, pi, pj = F.quote(PARECER, 'Os Anos Iniciais sugerem conceitos', 'de forma desplugada (sem uso de computadores) nos Anos Iniciais.')
    A(f'Parecer, {pag_txt(pi, pj)} [VERIFICADO]:')
    A('')
    A(bq(t))
    A('')
    t, pi, pj = F.quote(PARECER, 'É necessário reiterar o disposto na BNCC', 'implementação gradual, ano a ano.')
    A(f'Parecer, {pag_txt(pi, pj)}, seção "5. Implementação da Computação na Educação Básica" [VERIFICADO]:')
    A('')
    t = re.sub(r'\s+(?=\d\) )', '\n> \n> ', t)
    t = t.replace(' No Ensino Fundamental,', '\n> \n> No Ensino Fundamental,')
    A(bq(t))
    A('')

    # ---------------- 3 EI
    A('## 3. Educação Infantil (Pré-escola)')
    A('')
    A('**Resposta direta:** a Educação Infantil **tem códigos próprios de Computação** no Anexo: **EI03CO01 a EI03CO11 (11 objetivos de aprendizagem)**, todos no padrão EI03 (grupo etário "03 = Crianças pequenas (4 anos a 5 anos e 11 meses)", ou seja, a **Pré-escola**). **Não existem** códigos EI01CO.. (bebês) nem EI02CO.. (crianças bem pequenas) no Anexo — conferido por busca no texto do PDF (validação (c) acima: só aparece o prefixo EI03).')
    A('')
    # confere no PDF da BNCC (xref danificado: leitura via Ghostscript) pagina 28
    gs = subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-sDEVICE=txtwrite', '-dFirstPage=28', '-dLastPage=28',
                         '-sOutputFile=-', F.pdf(BNCC)], capture_output=True, text=True).stdout
    gsn = re.sub(r'\s+', '', gs)
    for marcador in ['01=Bebês(zeroa1anoe6meses)', '02=Criançasbempequenas', '03=Criançaspequenas', '(4anosa5anose11meses)',
                     'EO=Oeu,ooutroeonós', 'CG=Corpo,gestosemovimentos', 'TS=Traços,sons,coreseformas',
                     'EF=Escuta,fala,pensamentoeimaginação', 'ET=Espaços,tempos,quantidades,relaçõesetransformações']:
        if marcador not in gsn:
            raise SystemExit(f'BNCC p.28: marcador nao encontrado: {marcador}')
    A('Conferência da faixa etária do código "EI03" na BNCC oficial (arquivo MEC da BNCC EI/EF, PDF p.28, lido via Ghostscript; marcadores conferidos pelo script) [VERIFICADO]: o primeiro par de números do código indica o grupo por faixa etária — "01 = Bebês (zero a 1 ano e 6 meses)", "02 = Crianças bem pequenas (1 ano e 7 meses a 3 anos e 11 meses)", "03 = Crianças pequenas (4 anos a 5 anos e 11 meses)".')
    A('')
    t, pi, pj = F.quote(ANEXO, 'A Computação permite explorar e vivenciar experiências', 'reutilizadas para outros problemas.')
    A(f'**Premissas oficiais da etapa** — Anexo, {pag_txt(pi, pj)} (impressa p.1), "A ETAPA DA EDUCAÇÃO INFANTIL — PREMISSAS" [VERIFICADO]:')
    A('')
    A(bq(t, itens=True).replace('\n> ', '\n> \n> '))
    A('')
    A('**Relação com os campos de experiência** (texto oficial, acima): "Estas experiências se relacionam com diversos dos campos de experiência da Educação Infantil e devem considerar as seguintes premissas." O Anexo **não** atribui cada objetivo a um campo de experiência específico (a tabela da EI tem só duas colunas: EIXO e OBJETIVO DE APRENDIZAGEM) e **não** tem a coluna "objeto de conhecimento".')
    A('')
    t, pi, pj = F.quote(RES25, 'Art. 32. Na Educação Infantil devem ser assegurados', 'integradas aos campos de experiências.')
    A(f'Reforço normativo posterior — Resolução CNE/CEB 2/2025, {pag_txt(pi, pj)} [VERIFICADO]:')
    A('')
    t = re.sub(r'\s+(?=(§ 1º|§ 2º|I - |II - |III - ))', '\n> \n> ', t)
    A(bq(t))
    A('')
    A('> Nota: (1) "CO" no código EI03CO01 é a sigla de Computação; **não** é um dos cinco campos de experiência da BNCC (EO, CG, TS, EF, ET — BNCC, mesma página 28), então para referenciar a Pré-escola use o código EI03CO.. + o eixo, e, se quiser indicar campo(s) de experiência, trate como escolha pedagógica sua (o Anexo diz apenas "diversos dos campos"). (2) O Anexo não diz explicitamente "Pré-escola"; a equivalência EI03 = crianças pequenas de 4 anos a 5 anos e 11 meses vem da BNCC (acima). (3) O EI03CO03 diz literalmente "brincando com objetos (des)plugados" e os exemplos oficiais de todos os onze objetivos trazem variante "desplugada" (ou "(des)plugada"): o Anexo prevê expressamente atividades desplugadas na Pré-escola.')
    A('')
    ei = [r for r in dados if r['tabela'] == 'educacao_infantil']
    for r in ei:
        A(f'#### {r["codigo"]} [VERIFICADO]')
        A('')
        A(f'- **Eixo:** {r["eixo"]}')
        A(f'- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)')
        A(f'- **Objetivo de aprendizagem (literal):** {r["habilidade_literal"]}')
        A(f'- **Página:** PDF p.{r["pagina"]} (impressa {r["pagina_impressa"]}); exemplos oficiais: PDF p.{r["pagina_explicacao"]} (impressa {r["pagina_explicacao_impressa"]})')
        A(f'- **Exemplos oficiais (literal):** {r["exemplos_oficiais"]}')
        A('')

    # ---------------- 4/5 EF
    def secao_ef(titulo, filtro):
        A(titulo)
        A('')
        grupos = collections.OrderedDict()
        for r in dados:
            if filtro(r):
                grupos.setdefault((r['ano_ou_faixa'], r['tabela']), []).append(r)
        for (faixa, tab), rs in grupos.items():
            rot = faixa + (' — tabela "POR ETAPA"' if tab == 'por_etapa' else '')
            A(f'### {rot} ({len(rs)} habilidades)')
            A('')
            for r in rs:
                A(f'#### {r["codigo"]} [VERIFICADO]')
                A('')
                A(f'- **Eixo:** {r["eixo"]}')
                if r.get('organizador'):
                    A(f'- **Objeto de conhecimento (organizador > objeto):** {r["organizador"]} > {r["objeto_especifico"]}')
                    A(f'- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** {r["habilidade_geral_da_celula"]}')
                else:
                    A(f'- **Objeto de conhecimento:** {r["objeto_conhecimento"]}')
                A(f'- **Habilidade (literal):** {r["habilidade_literal"]}')
                A(f'- **Página:** PDF p.{r["pagina"]} (impressa {r["pagina_impressa"]}); explicação/exemplos: PDF p.{r["pagina_explicacao"]} (impressa {r["pagina_explicacao_impressa"]})')
                if r.get('explicacao_oficial'):
                    A(f'- **Explicação da habilidade (literal):** {r["explicacao_oficial"]}')
                A(f'- **Exemplos (literal):** {r["exemplos_oficiais"]}')
                if r['codigo'] != r['codigo_normalizado']:
                    A(f'- Nota: o PDF imprime este código como "{r["codigo"]}" (3 dígitos). Por sequência (EF05CO01–10 + este), o código pretendido é {r["codigo_normalizado"]}; use o literal "{r["codigo"]}" ao citar o documento e a forma normalizada só em buscas.')
                if r['codigo'].startswith('EF69') and r['codigo'] in ('EF69CO01', 'EF69CO02', 'EF69CO03', 'EF69CO04', 'EF69CO05', 'EF69CO06'):
                    pass
                A('')
        A('')

    secao_ef('## 4. Ensino Fundamental — Anos Iniciais (1º ao 5º ano)', lambda r: r['etapa'] == 'Ensino Fundamental - Anos Iniciais')
    A('> Nota (EF15): na tabela "POR ETAPA – 1º ao 5º ANO", os códigos são EF15CO01–09 ("15" = 1º ao 5º ano). São habilidades agregadas; vários textos de exemplos dessa tabela coincidem literalmente com os de habilidades de anos específicos (conferido por comparação: ex.: EF15CO01 = EF01CO01; EF15CO02 = EF01CO03; EF15CO04 = EF03CO03; EF15CO05 = EF03CO05; EF15CO06 = EF02CO03).')
    A('')
    secao_ef('## 5. Ensino Fundamental — Anos Finais (6º ao 9º ano)', lambda r: r['etapa'] == 'Ensino Fundamental - Anos Finais')
    A('> Nota (EF69): na tabela "POR ETAPA – 6º ao 9º ANO", vários textos de explicação/exemplos coincidem literalmente com os de habilidades de anos específicos (conferido por comparação: EF69CO02 = EF06CO02; EF69CO03 = EF06CO03; EF69CO06 = EF06CO06; EF69CO08 = EF06CO08; EF69CO09 = EF08CO05). Em EF69CO01 (PDF p.61) as colunas "Explicação" e "Exemplos" trazem o mesmo texto, e esse texto não é igual ao do EF06CO01 — é assim que está impresso no documento oficial e foi preservado.')
    A('')

    # ---------------- 6 EM
    A('## 6. Ensino Médio (fora do escopo do produto; só inventário)')
    A('')
    A('| Código | Competência específica (início) | Habilidade (literal) | PDF p. |')
    A('|---|---|---|---|')
    for r in dados:
        if r['tabela'] == 'ensino_medio':
            comp = (r.get('competencia_especifica') or '')[:70].replace('|', '/')
            A(f'| {r["codigo"]} | {comp}… | {r["habilidade"].replace("|", "/")} | {r["pagina"]} |')
    A('')

    # ---------------- 7 2025
    A('## 7. Norma complementar recente: Resolução CNE/CEB nº 2/2025 (Educação Digital e Midiática)')
    A('')
    A('> Nota: esta Resolução **não reescreve nem renumera** as habilidades da BNCC Computação: a busca no texto do ato por "altera", "revoga", "anexo", "EF0", "EI03", "EF15" e "EF69" não retornou nenhuma ocorrência (só menções genéricas a "competências e habilidades" da BNCC). Ela estabelece diretrizes de integração curricular que **reforçam** o uso de computação desplugada na Educação Infantil e a cidadania digital como dimensão estruturante. Os trechos abaixo são literais [VERIFICADO].')
    A('')
    trechos25 = [
        ('Art. 3º, II, IV e V (conceitos)', 'II - educação digital escolar:', 'Lei nº 14.533, de 11 de janeiro de 2023.'),
        ('Art. 28 e 29 (cidadania digital como dimensão estruturante)', 'Art. 28. As políticas de educação digital', 'ambientes digitais para o bem comum.'),
        ('Art. 32 a 34 (etapas)', 'Art. 32. Na Educação Infantil devem ser assegurados', 'reflexão sobre cidadania digital e participação social.'),
        ('Art. 36 (prazos)', 'Art. 36. A elaboração dos novos currículos', 'grau de proficiência do corpo docente.'),
    ]
    for rot, ini, fim in trechos25:
        t, pi, pj = F.quote(RES25, ini, fim)
        t = re.sub(r'\s+(?=(Art\. \d+[º.]|§ \d+º|Parágrafo único\.|[IVX]+ - ))', '\n> \n> ', t)
        A(f'**{rot}** — {pag_txt(pi, pj)}:')
        A('')
        A(bq(t))
        A('')
    t, pi, pj = F.quote(RES25, 'Art. 36. A elaboração dos novos currículos', 'currículos de transição')
    A('> Nota: o Art. 36 fixa "efetiva implementação obrigatória a partir do ano de 2026"; na data desta extração (19/12/2026) esse prazo já passou, então materiais novos devem assumir que as redes já estão em implementação. O art. 36, § 1º diz que, na Educação Infantil, a implementação "poderá ser concomitante em todos os anos, integrando os conteúdos e brincadeiras aos campos de experiências já programados".')
    A('')

    # ---------------- 8 notas
    A('## 8. Notas, anomalias e lacunas')
    A('')
    A('1. **Código impresso "EF05CO011"** (PDF p.36, impressa p.32): o Anexo imprime três dígitos neste código. O JSON mantém `codigo = "EF05CO011"` (literal) e `codigo_normalizado = "EF05CO11"`. A cópia secundária (Canoas) reproduz o mesmo erro, o que sugere cópia do original.')
    A('2. **Tabelas paralelas**: não confundir EF15CO/EF69CO ("por etapa") com as habilidades por ano. Ver nota na seção 2.2.')
    A('3. **Rótulos de tabela normalizados** no JSON (campos `organizador`, `objeto_especifico`, `objeto_conhecimento`): removi a marca " (cont.)" (continuação de tabela, em EF09CO05) e juntei a palavra "responsabilidad e" que o extrator partiu (EF09CO06–09). Os rótulos exatamente como lidos ficam em `rotulos_literais_pdf`. O texto das habilidades **não** sofreu nenhuma correção.')
    A('4. **Coluna sem título no 6º–9º ano**: entre "objeto de conhecimento" e a habilidade com código há uma coluna que, no PDF, está sob o cabeçalho "HABILIDADE" (ex.: "Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento…"). Guardada como `habilidade_geral_da_celula`; o nome do campo é meu, não do documento.')
    A('5. **Versão do Anexo**: o PDF usado é o hospedado em gov.br/mec "escolas-conectadas" (diagramado em 13/04/2022). O Parecer homologado em 3/10/2022 cita "anexos (documento SEI 3247470)", sem reproduzir as tabelas. Não consegui baixar a cópia de `portal.mec.gov.br/docman/...236791...` para comparar. Checagem cruzada com fonte secundária (Referencial Curricular de Canoas/RS): 92 das 104 habilidades EF coincidem palavra por palavra; as 12 restantes diferem por ponto final omitido, caixa baixa, texto acrescentado após a habilidade ou erros de digitação da prefeitura (ex.: "compreenção", "froma", "uando"), ou por ausência (EF04CO06) — nenhuma contradiz o texto oficial extraído. [SECUNDÁRIO]')
    A('6. **Lacuna**: não há, no Anexo, objetos de conhecimento para a Educação Infantil nem vínculo explícito objetivo ↔ campo de experiência (ver seção 3).')
    A('7. **Lacuna**: o Anexo não traz competências por etapa para a Educação Infantil; só premissas.')
    A('8. **Parecer CNE/CEB 4/2025** foi baixado mas não analisado em detalhe; a Resolução CNE/CEB 2/2025 que dele decorre está citada acima. Se o produto for citar "Educação Digital e Midiática", vale ler os eixos de educação midiática no Parecer 4/2025 (pendente).')
    A('')

    # ---------------- 9 hashes
    A('## 9. Rastreabilidade dos arquivos')
    A('')
    A('```text')
    for rel in [ANEXO, PARECER, RES22, PAR25, RES25]:
        h = subprocess.run(['sha256sum', F.pdf(rel)], capture_output=True, text=True).stdout.split()[0]
        A(f'{h}  {rel}')
    A('```')
    A('')
    A('Scripts: `tools/bncc_pdfgeom.py` (geometria da tabela), `tools/extrair_bncc_computacao.py` (gera o JSON), `tools/validar_bncc_computacao.py` (valida), `tools/gerar_md_bncc_computacao.py` (gera este arquivo). Texto bruto extraído: `research/bncc/texto-extraido/`.')
    A('')
    open(saida, 'w', encoding='utf-8').write('\n'.join(L))
    print('ok ->', saida, len('\n'.join(L)), 'bytes')


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
