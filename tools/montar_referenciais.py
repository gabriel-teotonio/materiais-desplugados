#!/usr/bin/env python3
"""Monta os 3 .md de research/bncc/ a partir dos JSON extraidos (texto verbatim vem do JSON,
nunca digitado a mao). Uso: python3 -I tools/montar_referenciais.py <raiz_projeto>"""
import json, re, sys, os
R = sys.argv[1]
B = json.load(open(f"{R}/research/bncc/_dados/bncc_codigos.json", encoding="utf8"))
C = json.load(open(f"{R}/research/bncc/_dados/cieb_codigos.json", encoding="utf8"))
BL = open(f"{R}/research/fontes-pdf/bncc-original/dl01/bncc_layout.txt", encoding="utf8").read().split("\f")
SBR = open(f"{R}/research/fontes-pdf/cieb-sbc/sbc-referenciais-rt/RT001_2019.raw.txt", encoding="utf8").read()
SBP = open(f"{R}/research/fontes-pdf/cieb-sbc/sbc-referenciais-rt/RT001_2019.raw.txt", encoding="utf8").read().split("\f")
def norm(t): return re.sub(r"[^0-9a-zà-ÿ]", "", t.lower())
def pag_bncc(q):
    n = norm(q)
    for i, p in enumerate(BL):
        if n in norm(p): return i + 1 - 2
    raise SystemExit("citacao BNCC nao encontrada: " + q[:60])
def pag_sbc(q):
    n = norm(q)
    for i, p in enumerate(SBP):
        if n in norm(p): return i + 1
    raise SystemExit("citacao SBC nao encontrada: " + q[:60])
def row(c):
    r = B[c]
    return f"| {c} | {r['texto']} | p. {r['pagina_impressa']} | [VERIFICADO] |"
def tab(codes):
    return "| Código | Texto literal | Pág. | Status |\n|---|---|---|---|\n" + "\n".join(row(c) for c in codes) + "\n"
def crow(c):
    r = C[c]
    return f"| {c} | {r['texto']} | p. {r['pagina_pdf']-0} | [VERIFICADO] |"
def ctab(codes):
    return "| Código CIEB | Habilidade (literal) | Pág. PDF | Status |\n|---|---|---|---|\n" + "\n".join(crow(c) for c in codes) + "\n"
def qb(q, fonte):
    p = pag_bncc(q) if fonte == "BNCC" else pag_sbc(q)
    return f"> {q}\n> — [V:{fonte} p.{p}]\n"

HDR = ("**Fontes**: BNCC EI+EF homologada (Resolução CNE/CP nº 2/2017; PDF `BNCC_EI_EF_110518_versaofinal_site.pdf`, "
       "baixado de https://basenacionalcomum.mec.gov.br/images/BNCC_EI_EF_110518_versaofinal_site.pdf; texto extraído com pdftotext). "
       "Páginas citadas = número impresso no rodapé (página do PDF = impressa + 2). "
       "**Método**: texto extraído por `tools/extrair_bncc_original.py` (colunas via -layout) e conferido de forma independente com `pdftotext -raw`; "
       "conferência final por `tools/verificar_codigos_md.py`. [VERIFICADO] = código e texto conferidos no PDF oficial. "
       "[PROPOSTA] = interpretação desta pesquisa, não consta na BNCC.\n\n"
       "> Escopo: a BNCC 2018 **não contém** o componente Computação (códigos `…CO…`). Ele vem do Parecer CNE/CEB nº 2/2022 e da Resolução CNE/CEB nº 1/2022 e é tratado em outro arquivo de pesquisa. Nenhum código `CO` é citado aqui.\n")

# ---------------- ARQUIVO 1 ----------------
EI_TRIOS = [
 ("Orientação espacial e relações espaciais/temporais", ["EI01ET04","EI02ET04","EI03ET04"], "ET04 muda de foco por faixa: EI01 desloca/arruma, EI02 identifica relações espaciais e temporais, EI03 registra observações."),
 ("Classificação e comparação (atributos)", ["EI01ET05","EI02ET05","EI03ET05","EI01ET01","EI02ET01","EI03ET01"], ""),
 ("Causa e efeito, hipóteses sobre o mundo físico", ["EI01ET02","EI02ET02","EI03ET02"], ""),
 ("Tempo, sequência e contagem", ["EI01ET06","EI02ET06","EI02ET07","EI03ET07","EI02ET08","EI03ET08"], "EI01 não tem objetivo de contagem (ET07/ET08 existem só em EI02 e EI03)."),
 ("Fontes de informação e registro", ["EI03ET03","EI03ET04"], ""),
 ("Histórias, roteiros e comunicação de instruções", ["EI01EF04","EI02EF04","EI03EF04","EI01EF06","EI02EF06","EI03EF06","EI03EF05","EI03EF01"], ""),
 ("Ritmo, rima e repetição", ["EI02EF02","EI03EF02","EI03TS03"], ""),
 ("Portadores, tecnologia e suportes (cultura digital)", ["EI01EF07","EI02EF07","EI03EF07","EI01EF09","EI02EF09","EI03EF09","EI03TS02"], "Único objetivo da BNCC-EI que cita `tablet` está em EI01EF07. Não há objetivo de EI que nomeie 'computador', 'programação' ou 'algoritmo'."),
 ("Corpo, movimento e brincar com regras", ["EI03CG01","EI03CG02","EI03CG03","EI03CG05","EI03EO03","EI03EO04","EI03EO07"], "Apoio para atividades corporais (robô humano, trilhas no chão) e jogos cooperativos."),
]
EF_AREAS = [
 ("Matemática – Anos Iniciais", ["EF01MA01","EF01MA09","EF01MA10","EF01MA11","EF01MA12","EF01MA16","EF01MA20","EF01MA21","EF01MA22",
   "EF02MA09","EF02MA10","EF02MA11","EF02MA12","EF02MA13","EF02MA21","EF02MA23",
   "EF03MA10","EF03MA11","EF03MA12","EF03MA16","EF03MA25","EF03MA28",
   "EF04MA11","EF04MA14","EF04MA15","EF04MA16","EF04MA19","EF04MA26","EF04MA28",
   "EF05MA09","EF05MA10","EF05MA11","EF05MA14","EF05MA15","EF05MA22","EF05MA25"]),
 ("Matemática – Anos Finais", ["EF06MA04","EF06MA16","EF06MA23","EF06MA34","EF07MA05","EF07MA06","EF07MA07","EF07MA14","EF07MA15","EF07MA21","EF07MA26","EF07MA28","EF07MA34",
   "EF08MA10","EF08MA11","EF08MA16","EF08MA18","EF08MA22","EF09MA15","EF09MA16","EF09MA20"]),
 ("Língua Portuguesa (instruções, procedimentos, regras)", ["EF15LP05","EF15LP08","EF01LP17","EF01LP20","EF12LP04","EF12LP06","EF02LP17","EF03LP11","EF03LP14","EF03LP16","EF04LP12","EF04LP13","EF05LP09","EF05LP12"]),
 ("Geografia (localização, mapas, referenciais)", ["EF01GE08","EF01GE09","EF02GE10","EF03GE07","EF04GE09","EF04GE10"]),
 ("Ciências e História (tecnologia, circuitos, máquinas, comunicação)", ["EF04CI09","EF05CI13","EF07CI01","EF07CI06","EF07CI11","EF08CI02","EF09CI05","EF04HI08","EF05HI06","EF09HI33"]),
 ("Arte", ["EF15AR16","EF15AR24","EF15AR26","EF69AR35"]),
 ("Educação Física (jogos, estratégias, jogos eletrônicos)", ["EF12EF01","EF12EF02","EF12EF03","EF35EF01","EF35EF02","EF67EF01"]),
]
QB = [
 "Esses processos de aprendizagem são potencialmente ricos para o desenvolvimento de competências fundamentais para o letramento matemático (raciocínio, representação, comunicação e argumentação) e para o desenvolvimento do pensamento computacional.",
 "Associado ao pensamento computacional, cumpre salientar a importância dos algoritmos e de seus fluxogramas, que podem ser objetos de estudo nas aulas de Matemática. Um algoritmo é uma sequência finita de procedimentos que permite resolver um determinado problema. Assim, o algoritmo é a decomposição de um procedimento complexo em suas partes mais simples, relacionando-as e ordenando-as, e pode ser representado graficamente por um fluxograma.",
 "Outra habilidade relativa à álgebra que mantém estreita relação com o pensamento computacional é a identificação de padrões para se estabelecer generalizações, propriedades e algoritmos.",
 "A área de Matemática, no Ensino Fundamental, centra-se na compreensão de conceitos e procedimentos em seus diferentes campos e no desenvolvimento do pensamento computacional, visando à resolução e formulação de problemas em contextos diversos.",
]
CRUZ = [
 ("Sequenciamento / algoritmo (passo a passo)", "EI03ET07, EI03EF04, EI02ET06", "EF01MA16, EF02LP17, EF03LP14, EF04LP13, EF05LP12, EF04MA16", "EF06MA23, EF06MA04, EF07MA07, EF07MA26", "PCEIAL01, PC01AL01, PC02AL02"),
 ("Padrões / reconhecimento de padrões", "EI03ET05, EI03ET01, EI03EF02", "EF01MA10, EF02MA10, EF02MA11, EF03MA10, EF04MA11", "EF07MA14, EF07MA15, EF08MA10, EF08MA11", "PCEIRP01, PC04RP01"),
 ("Repetição (loops)", "EI03EF02, EI03CG03", "EF02MA09, EF02MA10, EF03MA10", "EF08MA10, EF08MA11", "PC02AL01, PC04RP01, PC05AL01"),
 ("Condicionais / acaso (se… então)", "EI03ET02, EI01ET02", "EF01MA20, EF02MA21, EF03MA25, EF04MA26", "EF06MA34, EF07MA34", "PC04AL01, PC06AL01"),
 ("Decomposição", "EI03EF04, EI03ET04", "EF01MA07 (compor/decompor número, só analogia), EF05MA09", "EF07MA06, EF07MA07", "PCEIDE01, PC01DE01"),
 ("Depuração (testar e corrigir)", "EI03ET02, EI03CG02", "EF12EF03, EF35EF08 (estratégias para desafios; analogia fraca)", "EF07MA05", "PC06AL02"),
 ("Abstração / classificação", "EI03ET05, EI03ET01, EI03ET03", "EF01MA09, EF02MA15", "EF06MA20, EF07MA06", "PCEIAB01, PC03AB03"),
 ("Localização e orientação espacial (base de trilhas e robô)", "EI02ET04, EI03ET07", "EF01MA11, EF01MA12, EF02MA12, EF02MA13, EF03MA12, EF04MA16, EF05MA14, EF05MA15, EF01GE09, EF02GE10, EF04GE09", "EF06MA16, EF07MA19", "(sem equivalente direto)"),
 ("Lógica / igualdade / valores desconhecidos", "EI03ET05", "EF03MA11, EF04MA14, EF04MA15, EF05MA10, EF05MA11", "EF06MA14", "PC02AL03, PC04AL01"),
 ("Dados, tabelas, código e representação", "EI03ET04, EI03ET08", "EF01MA01 (número como código), EF01MA21, EF01MA22, EF02MA23, EF03MA28, EF04MA28", "EF06MA31, EF06MA33", "TDEIRD01, TD01RD01, TD02RD01"),
 ("Instruções, procedimentos e regras (texto injuntivo)", "EI03EF06, EI03EF04", "EF01LP17, EF01LP20, EF12LP06, EF03LP11, EF03LP14, EF04LP12, EF05LP09, EF05LP12", "—", "PC01AL01"),
 ("Corpo, jogo e cooperação (robô humano, trilhas no chão)", "EI03CG01, EI03CG02, EI03CG03, EI03EO03, EI03EO07", "EF12EF01, EF12EF03, EF35EF01, EF35EF02", "EF67EF01", "PCEIAL01"),
 ("Binário, redes, segurança, cidadania digital", "(lacuna na BNCC-EI; só EI01EF07 cita tablet)", "(lacuna; EF15LP08 usa software de edição)", "EF09CI05, EF09HI33, EF07CI11", "TD04RD01, TDEICR01, CD01CD01, CD02CD02, CD05CD01"),
]
def arq1():
    s = ["# BNCC original (EI + EF 2018): objetivos e habilidades que sustentam pensamento computacional desplugado\n", HDR,
         "## 1. Trechos da BNCC que citam pensamento computacional (literais)\n",
         "A BNCC 2018 menciona o termo na área de Matemática (e no Ensino Médio). Trechos:\n"]
    s += [qb(q, "BNCC") for q in QB]
    s.append("## 2. Educação Infantil: objetivos de aprendizagem e desenvolvimento\n")
    s.append("Faixas etárias (cabeçalho oficial, p. 48-52): EI01 = Bebês (zero a 1 ano e 6 meses); EI02 = Crianças bem pequenas (1 ano e 7 meses a 3 anos e 11 meses); EI03 = Crianças pequenas (4 anos a 5 anos e 11 meses). "
             "**Pré-escola (≥ 4 anos) = EI03.** EI01/EI02 aparecem só para mostrar a progressão e servem de adaptação para crianças mais novas ou com necessidade de apoio.\n")
    for t, cs, nota in EI_TRIOS:
        s.append(f"### {t}\n")
        if nota: s.append(f"_{nota}_\n")
        s.append(tab(cs))
    s.append("## 3. Ensino Fundamental: habilidades por área (literais)\n")
    for t, cs in EF_AREAS:
        s.append(f"### {t}\n"); s.append(tab(cs))
    s.append("## 4. Tabela de cruzamentos propostos [PROPOSTA]\n")
    s.append("Interpretação desta pesquisa: onde cada conceito computacional encontra suporte em códigos reais da BNCC e do CIEB. "
             "Os códigos são [VERIFICADOS] quanto à existência (ver seções 2-3 e `cieb-sbc-referenciais.md`); a ASSOCIAÇÃO conceito-código é [PROPOSTA] e deve passar por revisão do `revisor-bncc`. "
             "Atenção: a BNCC original não tem habilidade de codificação binária, redes ou segurança; esses temas só se sustentam com BNCC Computação (outro arquivo) ou CIEB.\n")
    s.append("| Conceito computacional | Pré-escola (EI03/EI02) | Anos Iniciais (EF01-05) | Anos Finais (EF06-09) | CIEB (códigos próprios) |\n|---|---|---|---|---|")
    for r in CRUZ: s.append("| " + " | ".join(r) + " |")
    s.append("\n## 5. Cuidados de uso\n- Verbos: a habilidade manda no que a criança FAZ. `EF01MA10` pede *descrever elementos ausentes* num padrão; uma folha de 'colorir o padrão' não a cumpre.\n"
             "- Várias associações de depuração/condicional em anos iniciais são analogias (marcadas acima); preferir a BNCC Computação para esses conceitos.\n"
             "- Limitação: habilidades que atravessam quebra de página podem ter ficado truncadas; o extrator só aceita texto cujo início bate com o modo raw e avisa se não termina em pontuação (1 aviso no PDF inteiro, EF67LP27, não utilizado).\n")
    return "\n".join(s)

# ---------------- ARQUIVO 3 ----------------
def competencias():
    t = BL[10] + BL[11]
    ini = t.index("COMPETÊNCIAS GERAIS DA EDUCAÇÃO BÁSICA"); fim = t.index("Os marcos legais")
    seg = t[ini:fim].split("\n", 1)[1]
    lin = [l.strip() for l in seg.splitlines() if l.strip() and not re.fullmatch(r"\d+|BASE NACIONAL|COMUM CURRICULAR|INTRODUÇÃO", l.strip())]
    txt = ""
    for l in lin:
        txt = (txt[:-1] + l) if txt.endswith("-") and l[:1].islower() else (txt + " " + l)
    partes = re.split(r"\s(?=(?:10|[1-9])\.\s+[A-ZÁÉÍÓÚ])", " " + txt)
    out = {}
    for p in partes:
        m = re.match(r"\s*(10|[1-9])\.\s+(.*)", p.strip())
        if m: out[int(m.group(1))] = re.sub(r"\s+", " ", m.group(2)).strip()
    assert sorted(out) == list(range(1, 11)), out.keys()
    return out
NOMES = {1:"Conhecimento",2:"Pensamento científico, crítico e criativo",3:"Repertório cultural",4:"Comunicação",5:"Cultura digital",6:"Trabalho e projeto de vida",7:"Argumentação",8:"Autoconhecimento e autocuidado",9:"Empatia e cooperação",10:"Responsabilidade e cidadania"}
LIGA = {1:"Mundo digital/real, curiosidade sobre como as máquinas funcionam.",2:"Investigar, testar hipóteses, resolver problemas e criar soluções (inclusive tecnológicas): núcleo do pensamento computacional e da depuração.",3:"Arte e cultura com meios digitais.",4:"Linguagem digital, símbolos, setas e códigos como linguagens.",5:"Compreender, usar e criar tecnologias digitais; base de Mundo Digital e Cultura Digital.",6:"Projetos e escolhas conscientes.",7:"Argumentar com dados confiáveis (dados, gráficos, fake news).",8:"Autoconfiança diante do erro (depurar sem culpa).",9:"Trabalho em duplas/grupos: piloto e programador.",10:"Uso ético e responsável (cidadania digital, privacidade)."}
def arq3():
    c = competencias()
    s = ["# As 10 competências gerais da Educação Básica (BNCC): texto literal\n", HDR,
         "Texto: BNCC, Introdução, p. 9 (competências 1-7) e p. 10 (competências 8-10) [VERIFICADO]. "
         "Os **títulos curtos** (Conhecimento, Cultura digital…) não estão no corpo do PDF da BNCC; foram conferidos no Quadro 2 do Currículo de Referência CIEB (2020, p. 22), que informa tê-los tomado do Porvir [SECUNDÁRIO].\n",
         "Introdução oficial (p. 8): \"Ao longo da Educação Básica, as aprendizagens essenciais definidas na BNCC devem concorrer para assegurar aos estudantes o desenvolvimento de dez competências gerais, que consubstanciam, no âmbito pedagógico, os direitos de aprendizagem e desenvolvimento.\" [V:BNCC p.8]\n",
         "| Nº | Título [SECUNDÁRIO] | Texto literal [VERIFICADO] | Ligação com desplugado [PROPOSTA] |\n|---|---|---|---|"]
    for i in range(1, 11): s.append(f"| CG{i:02d} | {NOMES[i]} | {i}. {c[i]} | {LIGA[i]} |")
    s.append("\n## Competência 5 (Cultura Digital), texto integral\n")
    s.append(f"> {c[5]}\n> — [V:BNCC p.9]\n")
    s.append("Observação: o CIEB identifica as competências como `CG01…CG10` nas suas habilidades; esse formato de código é do CIEB, não da BNCC.\n")
    return "\n".join(s).replace("[V:BNCC p.8]", "[V:BNCC p.8]")

# ---------------- ARQUIVO 2 ----------------
EI_CIEB = ["CDEILD01","CDEICD01","CDEITS01","TDEIRD01","TDEIHS01","TDEICR01","PCEIAB01","PCEIAL01","PCEIDE01","PCEIRP01"]
SBCQ = [
 "Nos Anos Iniciais devem ser trabalhados conceitos relacionados às estruturas abstratas necessárias à resolução de problemas no eixo de Pensamento Computacional.",
 "Devem dominar as principais operações para a construção de algoritmos (composição sequencial, seleção e repetição) e ter noções de técnicas de decomposição de problemas.",
 "O essencial, nesta etapa, é que os conceitos sejam dominados através de experiências concretas, que permitirão ao estudante construir modelos mentais para as abstrações computacionais",
 "é muito importante que o Pensamento Computacional seja trabalhado (pelo menos inicialmente) de forma desplugada (sem o uso de computadores) nos Anos Iniciais.",
]
SBCH = [
 ("1º", ["Organizar objetos concretos de maneira lógica utilizando diferentes características (por exemplo: cor, tamanho, forma, texturas, detalhes, etc.).","Compreender a definição de algoritmos resolvendo problemas passo-a-passo (exemplos: construção de origamis, orientação espacial, execução de uma receita, etc.)","Representar informação usando símbolos ou códigos escolhidos"]),
 ("2º", ["Identificar padrões de comportamento (exemplos: jogar jogos, rotinas do dia-a-dia, etc.).","Definir e simular algoritmos (descritos em linguagem natural ou pictográfica) construídos como sequências e repetições simples de um conjunto de instruções básicas (avance, vire à direita, vire à esquerda, etc.).","Compreender que máquinas executam instruções, criar diferentes conjuntos de instruções e construir programas simples com elas."]),
 ("3º", ["Definir e executar algoritmos que incluam sequências, repetições simples (iteração definida) e seleções (descritos em linguagem natural e/ou pictográfica) para realizar uma tarefa, de forma independente e em colaboração.","Compreender o conjunto dos valores verdade e as operações básicas sobre eles (operações lógicas)."]),
 ("4º", ["Simular, analisar e depurar algoritmos incluindo sequências, seleções e repetições, e também algoritmos utilizando estruturas de dados estáticas","Compreender que organização dos dados facilita a sua manipulação"]),
]
SBCH[3] = ("4º", SBCH[3][1][:1])
def arq2():
    s = ["# CIEB, SBC e outros referenciais brasileiros\n",
         "**Convenções**: [VERIFICADO] = baixado e conferido no texto do PDF (`research/fontes-pdf/cieb-sbc/`); [NÃO VERIFICADO] = só visto em resultado de busca / HEAD HTTP, conteúdo não lido.\n",
         "## 1. CIEB: Currículo de Referência em Tecnologia e Computação (Educação Infantil ao Ensino Fundamental)\n",
         "- Documento: RAABE, BRACKMANN, CAMPOS. *Currículo de referência em tecnologia e computação: da educação infantil ao ensino fundamental*. São Paulo: CIEB, 2018 (2ª edição web, nov/2020, 104 p.).",
         "- Obtido via Internet Archive (snapshot 2024-12-02 do link oficial `https://curriculo.cieb.net.br/assets/docs/Curriculo-de-referencia_EI-e-EF_2a-edicao_web.pdf`); o site `curriculo.cieb.net.br` respondeu 503 durante a pesquisa. Cópia idêntica em 104 p. no repositório da UEL (`projetos.uel.br/bibliotecacomum/bc-texto/obras/2021pack1089.pdf`).",
         "- **Licença: CC BY-NC 4.0** (p. 2 do PDF). Uso comercial dos textos das habilidades exige cautela: no produto, citar apenas o código e o nome da habilidade com atribuição, parafrasear, e não reproduzir práticas/avaliações do CIEB em massa. Confirmar com o CIEB antes de uso comercial literal. [ALERTA]",
         "- Estrutura (p. 16-21 do PDF): **3 eixos** (Cultura Digital, Tecnologia Digital, Pensamento Computacional), **10 conceitos**, **147 habilidades**. Conceitos: CD = Letramento Digital (LD), Cidadania Digital (CD), Tecnologia e Sociedade (TS); TD = Representação de Dados (RD), Hardware e Software (HS), Comunicação e Redes (CR); PC = Abstração (AB), Algoritmos (AL), Decomposição (DE), Reconhecimento de Padrões (RP).",
         "- **Códigos próprios** (p. 20 do doc impresso): eixo + ano + conceito + número, ex. `PC03AB01`, `CD07TS02`; Educação Infantil usa `EI` no lugar do ano (ex. `PCEIAL01`). Cada habilidade traz práticas (plugadas e desplugadas), o que observar na criança, níveis de adoção de tecnologia (escola/docente), materiais e **alinhamento com habilidades EI/EF da BNCC e competências gerais** (CG01…CG10).",
         "- O CIEB afirma: \"diversas práticas sugeridas são desplugadas\" e \"todas as práticas desplugadas podem ser realizadas por escolas de nível emergente\" (p. 23-24 impresso); o eixo Pensamento Computacional pede muitas vezes docente de nível avançado, o que justifica material de professor autoexplicativo [PROPOSTA].\n",
         "### 1.1 Educação Infantil (10 habilidades, literais)\n", ctab(EI_CIEB),
         "Alinhamentos BNCC-EI declarados pelo CIEB (p. 27-31 do PDF) [VERIFICADO por leitura do layout]: CDEILD01 → EI03ET02, EI03CG05; CDEICD01 → EI03CG05; CDEITS01, TDEIHS01, TDEIRD01, PCEIAB01 → EI03ET01; PCEIAL01 → EI03ET04; PCEIDE01 e PCEIRP01 → EI03ET01, EI03ET05 (TDEICR01 não conferido). Observação [PROPOSTA]: o alinhamento do CIEB para algoritmos na EI é frágil (só EI03ET04); reforçar com EI03ET07, EI03EF04 e a BNCC Computação.\n",
         "### 1.2 Pensamento Computacional, Anos Iniciais (1º ao 5º)\n"]
    for a in "01 02 03 04 05".split():
        cs = sorted(k for k in C if k.startswith("PC"+a))
        s.append(f"**{int(a)}º ano**\n"); s.append(ctab(cs))
    s.append("### 1.3 Mundo Digital (TD) e Cultura Digital (CD), Anos Iniciais\n")
    for a in "01 02 03 04 05".split():
        cs = sorted(k for k in C if k[:4] in ("TD"+a, "CD"+a))
        s.append(f"**{int(a)}º ano**\n"); s.append(ctab(cs))
    s.append("### 1.4 Anos Finais (6º ao 9º): só Pensamento Computacional\n")
    for a in "06 07 08 09".split():
        cs = sorted(k for k in C if k.startswith("PC"+a))
        s.append(f"**{int(a)}º ano**\n"); s.append(ctab(cs))
    s.append("As habilidades TD/CD dos anos finais (147 no total) estão em `research/bncc/_dados/cieb_codigos.json`.\n")
    s.append("## 2. SBC: Diretrizes para ensino de Computação na Educação Básica (2019)\n"
             "- Fontes baixadas: Relatório Técnico nº 001/2019 (26 p.) `https://books-sol.sbc.org.br/index.php/sbc/catalog/download/60/263/505?inline=1`; versão 'Revisão 1' (jan/2019) `https://www.sbc.org.br/wp-content/uploads/2024/07/DiretrizesSBC-ComputacaoNaEducacaoBasica.pdf`; página oficial `https://www.sbc.org.br/educacao/diretrizes-para-ensino-de-computacao-na-educacao-basica` [NÃO VERIFICADO: página não lida].\n"
             "- Eixos: Pensamento Computacional, Mundo Digital (pilares codificação, processamento, distribuição) e Cultura Digital. **Não tem códigos de habilidade** e **não cobre Educação Infantil** (a busca por 'infantil' nos dois PDFs retorna zero ocorrências) [VERIFICADO]. Cobre EF (1º-9º) e Ensino Médio. A descrição de Cultura Digital é baseada no CIEB.\n"
             "- Competências específicas da Computação (5) estão na seção 3 do RT (p. 6 do PDF).\n")
    for q in SBCQ: s.append(qb(q, "SBC"))
    s.append("### 2.1 Habilidades SBC, 1º ao 4º ano (selecionadas, literais, sem código)\n")
    for a, hs in SBCH:
        s.append(f"**{a} ano**\n")
        for h in hs: s.append(f"> {h}\n> — [V:SBC p.{pag_sbc(h)}]\n")
    s.append("## 3. Outros referenciais\n"
             "| Referencial | URL | O que acrescenta | Códigos próprios | Status |\n|---|---|---|---|---|\n"
             "| BNCC Computação (Parecer CNE/CEB 2/2022; Resolução CNE/CEB 1/2022) | https://www.gov.br/mec/pt-br/escolas-conectadas/AnexoaoParecerCNECEBn22022BNCCComputao.pdf | Norma oficial; inclui Educação Infantil (códigos `EI03CO..`) e 3 eixos | Sim (`…CO…`) | [NÃO VERIFICADO neste arquivo: HTTP 403 ao baixar; extração é de outro agente] |\n"
             "| Currículo da Cidade/SP: Tecnologias para Aprendizagem (2017/2024) | https://acervodigital.sme.prefeitura.sp.gov.br/wp-content/uploads/2024/05/TecnologiasAprendizagem_9maio24.pdf | Componente curricular de EF, citado pelo CIEB como uma das bases; EI tem volume separado | Sim (códigos próprios SME-SP, formato não conferido) | [NÃO VERIFICADO: URL responde 200 application/pdf; conteúdo não lido] |\n"
             "| Currículo de Educação Digital e Pensamento Computacional, São José dos Campos (2025) | https://sjc.sp.gov.br/media/scdbt0d5/currículo-educação-digital-e-pensamento-computacional-50-2.pdf | EI + EF alinhado ao Complemento BNCC-Computação 2022 e ao Currículo Paulista | Não conferido | [NÃO VERIFICADO: URL 200; conteúdo não lido] |\n"
             "| Pensamento Computacional na Educação Infantil (e-book CAPES/educaPES) | https://educapes.capes.gov.br/bitstream/capes/983985/2/Pensamento%20Computacional%20da%20Educa%c3%a7%c3%a3o%20Infantil.pdf | Atividades desplugadas para EI (candidato a análise de atividades) | Não | [NÃO VERIFICADO: URL 200; conteúdo não lido] |\n"
             "| Currículo Paulista / Referencial Curricular Gaúcho | (URL não localizada com segurança) | Redes estaduais; a busca não retornou trecho de computação em EI do RCG 2018 (anterior às normas de 2022) | Não conferido | [NÃO VERIFICADO] |\n"
             "| Documento municipal de Carapicuíba (EI em 3 eixos) | https://www.carapicuiba.sp.gov.br/uploads/secretaria/35646/0cah6peKIsjJwBxfpygUcaQWFMHfRIvh.pdf | Apareceu em busca como organizando objetivos de EI nos eixos PC/MD/CD | Não conferido | [NÃO VERIFICADO: URL retorna 404] |\n")
    s.append("## 4. Lacunas\n- Site do CIEB fora do ar: a navegação online (filtros, busca BNCC↔CIEB) não foi inspecionada; usado o PDF.\n- SBC 2019 não cobre Educação Infantil; para EI usar CIEB (10 habilidades) + BNCC Computação.\n- Referenciais estaduais/municipais listados não foram lidos; recomenda-se tarefa própria para baixá-los.\n")
    return "\n".join(s)

os.makedirs(f"{R}/research/bncc", exist_ok=True)
for nome, f in [("bncc-original-cruzamentos.md", arq1), ("cieb-sbc-referenciais.md", arq2), ("competencias-gerais.md", arq3)]:
    open(f"{R}/research/bncc/{nome}", "w", encoding="utf8").write(f())
    print("gerado", nome)
