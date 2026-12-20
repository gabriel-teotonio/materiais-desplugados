#!/usr/bin/env python3
"""Gera references/01-bncc-computacao.md a partir de data/bncc-computacao.json (texto literal, sem paráfrase)."""
import json
from pathlib import Path
SK = Path(__file__).resolve().parent.parent
d = json.loads((SK / "data" / "bncc-computacao.json").read_text(encoding="utf-8"))
ordem = [("Educação Infantil", "Educação Infantil — Pré-escola (EI03CO..)"),
         ("Ensino Fundamental - Anos Iniciais", "Ensino Fundamental — Anos Iniciais (1º–5º)"),
         ("Ensino Fundamental - Anos Finais", "Ensino Fundamental — Anos Finais (6º–9º)")]
out = ["""# BNCC Computação — códigos oficiais (texto literal)

Fonte: *Normas sobre Computação na Educação Básica – Complemento à BNCC* (Parecer CNE/CEB nº 2/2022 e Resolução CNE/CEB nº 1/2022), anexo com as habilidades.
Gerado automaticamente de `data/bncc-computacao.json`, validado contra o PDF oficial (141/141 códigos e textos conferidos). **Não edite à mão; para consultar use `scripts/bncc_lookup.py`.**

## Como a BNCC Computação se organiza
- **3 eixos**: Pensamento Computacional · Mundo Digital · Cultura Digital.
- **Educação Infantil TEM códigos próprios de Computação**: `EI03CO01`–`EI03CO11` (crianças pequenas, pré-escola 4–5 anos). Não é preciso depender só de campos de experiência (ver `02-bncc-cruzamentos.md` para os cruzamentos).
- **Ensino Fundamental**: habilidades por ano (`EF01CO..` a `EF09CO..`) e habilidades que valem para um bloco: `EF15CO..` (1º ao 5º ano) e `EF69CO..` (6º ao 9º ano). Ao montar um kit de 3º ano, use as do 3º ano **e** as `EF15`.
- O texto oficial usa verbos como "conhecer/compreender/entender". **Nossos objetivos** de atividade, porém, precisam de verbo observável (ver `data/regras.yaml`).
- Cada habilidade tem, no documento oficial, uma explicação e exemplos para o professor; use `bncc_lookup.py -v` para vê-los.
- Ensino Médio (`EM13CO..`) está nos dados, mas fora do escopo do produto.
- Nota de fidelidade: o PDF oficial imprime `EF05CO011` (p. 36, erro de digitação do documento); normalizamos para `EF05CO11`.
"""]
for etapa, titulo in ordem:
    itens = [i for i in d if i["etapa"] == etapa]
    out.append(f"\n## {titulo}\n")
    atual = None
    for i in itens:
        if i["ano_ou_faixa"] != atual:
            atual = i["ano_ou_faixa"]; out.append(f"\n### {atual}\n")
            out.append("| código | eixo | objeto de conhecimento | habilidade (literal) |\n|---|---|---|---|")
        obj = (i.get("objeto_conhecimento") or i.get("objeto_especifico") or "—").replace("|", "/")
        out.append(f"| **{i['codigo']}** | {i['eixo']} | {obj} | {i['habilidade'].replace('|', '/')} |")

out.append("""
## Normas vigentes que sustentam o produto (trechos literais, verificados no texto oficial)
**Resolução CNE/CEB nº 2/2025 (Educação Digital e Midiática)** — não altera os códigos acima; reforça o uso no currículo. Fonte e texto completo em `research/bncc/computacao-oficial.md` §7.
- **Art. 32, §1º**: "A construção do currículo da educação infantil deverá incluir: I - a prioridade à experiência e exploração do mundo; II - a integração da família para conscientização sobre o uso equilibrado de dispositivos digitais; e **III - a computação desplugada**."
- **Art. 32, §2º**: "A vocação da educação digital e midiática na Educação Infantil é de estimular e servir de apoio ao desenvolvimento da criança, devendo as habilidades estar integradas aos campos de experiências."
- **Art. 33, parágrafo único** (Anos Iniciais): inclui "o pensamento computacional para consolidar conhecimentos matemáticos e lógicos" e "a promoção da segurança e dos direitos digitais".
- **Art. 34, parágrafo único** (Anos Finais): inclui "o desenvolvimento do pensamento complexo e da programação" e "a reflexão sobre cidadania digital e participação social".
- **Art. 29, V**: "a cidadania digital deve ser considerada como dimensão estruturante das competências e habilidades relacionadas à educação digital e midiática".
- **Art. 36**: implementação obrigatória dos novos currículos "a partir do ano de 2026".
Uso permitido em venda: "alinhado à BNCC Computação (Parecer CNE/CEB 2/2022)" e "em linha com a Resolução CNE/CEB 2/2025, que inclui a computação desplugada no currículo da Educação Infantil (Art. 32, §1º, III)". NÃO afirmar "obrigatório por lei" além do que o Art. 36 diz (a implementação cabe às redes de ensino).

Texto integral dos eixos, pilares, glossário e explicações/exemplos oficiais: `research/bncc/computacao-oficial.md` (§2–§5). Atenção: o anexo traz tabelas por ano E tabelas por bloco (EF15, EF69) — não some as duas contagens.
""")
(SK / "references" / "01-bncc-computacao.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok", sum(1 for _ in out), "linhas")
