---
name: material-desplugado
description: Cria produtos low-ticket de materiais impressos (atividades + planos de aula) de robótica desplugada, pensamento computacional, mundo digital e cultura/cidadania digital alinhados à BNCC Computação, para Pré-escola, Anos Iniciais e Anos Finais. Use quando o usuário pedir kit, pack, ebook, atividade, jogo de cartas, tapete/tabuleiro de programação ou plano de aula de computação desplugada, robótica desplugada, pensamento computacional ou BNCC Computação, ou quiser pesquisar concorrentes/referências desse nicho. Orquestra pesquisa, mapeamento BNCC verificado por script, design instrucional com peças de recortar e usar, ilustração vetorial, geração de PDF A4 e revisão com testes automáticos.
---

# Material desplugado — da pesquisa ao PDF testado

Produto final: PDFs A4 imprimíveis (aluno em cor e P&B + professor com planos e gabaritos), vendidos como low-ticket (≈ R$ 9–47) para professoras brasileiras.
Tudo em pt-BR. Referências em `references/` (leia só o que a fase pede). Dados oficiais em `data/`. Scripts em `scripts/` (rode com `python3 -I`).
Caminhos abaixo são relativos à raiz do projeto (`materiais-desplugados/`); a skill vive em `.claude/skills/material-desplugado/` (`$SK`).

## Regras inegociáveis (valem para você e para todos os subagentes)
1. **Nenhuma atividade sem objetivo real**: cada atividade tem código(s) BNCC **verificados por `bncc_lookup.py`** (nunca de memória), objetivo observável (verbo de ação) e evidência de aprendizagem. `validar_kit.py` reprova o contrário.
2. **Nada de material genérico**: a criança precisa tomar decisões computacionais (ordenar, prever, corrigir, repetir, decompor, classificar, codificar). Cobrir/pintar/ligar pontos/copiar **nunca** é a atividade principal.
3. **Mão na massa**: recortar, montar, colar, jogar, mover o corpo. ≥ 80% das atividades com mão na massa e ≥ 50% com peças recortadas/montadas que a criança USA na própria atividade; ≥ 1 jogo; versão sem recorte para cada atividade com recorte.
4. **Nada de "IA slop"**: sem arte raster gerada por IA, sem emoji/clip-art aleatório, sem decoração sem função. Ilustração = vetor do sistema do projeto (`scripts/kitlib.py`, `assets/svg/`) ou arte com licença confirmada. Ver `references/06-anti-slop.md`.
5. **Originalidade e licença**: referências inspiram; não se copiam texto, arte nem layout. CS Unplugged, Code.org e muitos outros são **não comerciais** — o produto é vendido. Ver `references/09-licencas-e-direitos.md`.
6. **Desplugado de verdade**; Cor nunca é a única informação; fundo branco (economia de tinta); margens seguras.
7. **Evidência e honestidade de venda** (`references/03`, regras 5, 6, 9, 10): sequências valem mais que aulas soltas; desplugado não é currículo completo; **não prometa que concreto é cognitivamente melhor que digital** (a justificativa é política, acesso e custo); limites de grade/passos/peças são prática comum — recomende testar com crianças reais antes de publicar. Todo conceito nasce de um comportamento observável e todo desafio tem meta concreta (sem meta, a criança só empilha peças). Corpo primeiro: perspectiva da seta (relativo) exige andar/girar antes do papel.
8. **Honestidade**: só prometa "alinhado à BNCC" depois do Gate A; só diga "testado" o que `qa_pdf.py`, `solver.py` e os revisores de fato testaram.

## Estrutura de um produto
```
produtos/<slug>/
  kit.yaml          # FONTE ÚNICA DA VERDADE (produto, atividades, planos) — ver references/08 e templates/kit.exemplo.yaml
  pesquisa/         # relatorio.md, mapa-bncc.md
  paginas/          # *.html.j2 (aluno, professor, capa) — usam templates/macros.html + kitlib
  dist/             # PDFs, previas PNG
  revisoes/         # saídas dos revisores (gate-a-*.md, gate-b-*.md)
```

## Fluxo (7 fases, 2 gates)

**Fase 0 — Briefing.** Defina com o usuário (ou assuma e registre em `kit.yaml: premissas`): etapa e ano(s); tema/conceitos; nº de atividades (padrão 8–12) e de planos (1 por 1–2 atividades); preço-alvo; estilo. Só pergunte o que mudaria o produto; nunca bloqueie por detalhe.

**Fase 1 — Mapa BNCC.** Delegue ao `mapeador-bncc` (ou faça): consulte `scripts/bncc_lookup.py`, leia `references/01-bncc-computacao.md` e `02-bncc-cruzamentos.md`. Saída: códigos + objetivo observável + evidência por ideia de atividade; ideias sem aderência são reprovadas já aqui.

**Fase 2 — Pesquisa.** Cheque o cache (`research/referencias/`, `research/fontes-pdf/*/INDEX.md`, `references/04`, `09`, `10`). Só se o tema for novo ou houver lacuna, dispare `pesquisador-referencias` (pode rodar vários em paralelo, 1 por subtema). Registre classe de licença (A/B/C) de tudo que inspirar.

**Fase 3 — Design instrucional.** `designer-instrucional` escreve `kit.yaml` (sequência progressiva, mecânica de `references/04`, manipulativos, `grade:` com gabarito, versões, acessibilidade, planos). Parta de `templates/kit.exemplo.yaml`. Rode até `validar_kit.py` aprovar.

### GATE A — especificação (antes de gastar tempo com layout)
Em **paralelo**: `python3 -I $SK/scripts/validar_kit.py produtos/<slug>/kit.yaml` + subagentes `revisor-bncc` e `revisor-pedagogico` (somente leitura). Grave as respostas em `revisoes/gate-a-*.md`. Corrija tudo que "BLOQUEIA". Itere (máx. 3 rodadas; depois reporte ao usuário o impasse).

**Fase 4 — Planos e páginas (em paralelo).** `redator-plano-aula` (planos e folha do professor) e `ilustrador-layout` (páginas do aluno: grades, cartas, peças, capa) trabalham em arquivos diferentes. Build:
`python3 -I $SK/scripts/build_pdf.py produtos/<slug>/paginas/aluno.html.j2 --out produtos/<slug>/dist/<slug>-aluno-cor.pdf --png --qa --paginas N`
(mesmo comando com `--pb` para a versão econômica; idem `professor.html.j2`). Sempre **olhe as prévias PNG** (Read).

### GATE B — produto
Em **paralelo**: `qa_pdf.py` (já no build) + `revisor-visual-impressao` + `testador-atividades` + `revisor-bncc` (reauditoria do texto final). Corrija os "BLOQUEIA", rebuild, repita (máx. 3 rodadas).

**Fase 5 — Empacotamento.** PDFs finais (aluno cor, aluno P&B, professor, opcional "completo"), imagens de vitrine/mockups (prévias das páginas mais fortes), `descricao-venda.md` (honesta, com o que está e não está incluso; ver `references/10`), créditos/licenças. Relate ao usuário: o que foi gerado, resultados dos gates, pendências, e riscos de direitos.

## Produto de referência (piloto testado)
`produtos/robo-bit-pre/` — pré-escola, 4 atividades, 3 planos, 4 PDFs (aluno cor/P&B, professor, cartas reutilizáveis), com relatórios dos Gates A e B em `revisoes/`. Copie a estrutura, os templates `paginas/*.j2` e leia `references/11` (lições). `python3 -I $SK/scripts/selftest.py` testa os testadores (rode após qualquer mudança nos scripts).

## Ferramentas (todas em `$SK/scripts/`)
| script | para quê |
|---|---|
| `bncc_lookup.py` | consultar códigos/textos oficiais (`--codigo`, `--ano`, `--eixo`, `--buscar`) |
| `validar_kit.py` | Gate A automático (BNCC real, verbos, mão na massa, limites por etapa, planos, solver) |
| `solver.py` | prova solvabilidade/gabarito/depuração/inventário de peças das atividades de grade e a lógica das de semáforos; conta soluções mínimas |
| `selftest.py` | testa os testadores: 21 defeitos propositais devem ser reprovados + QA de PDF + lookup |
| `kitlib.py` | primitivas SVG/HTML: `grade`, `robo`, `comando`, `carta_comando`, `cartas_comandos`, `folha_cartas`, `trilha_peca`, `icone`, `faixa_recorte` |
| `build_pdf.py` | Jinja → HTML → PDF A4 (Chrome headless) + `--png` prévias + `--qa` + `--pb` |
| `qa_pdf.py` | A4, nº de páginas, fontes embutidas, texto proibido, margem segura, tinta por página |
Templates: `templates/base.css` (sistema de impressão), `macros.html` (páginas padrão), `kit.exemplo.yaml`. Fontes OFL embutidas em `assets/fonts/` (Fredoka, Nunito, Andika).

## Subagentes (`.claude/agents/`)
`pesquisador-referencias`, `mapeador-bncc`, `designer-instrucional`, `redator-plano-aula`, `ilustrador-layout` (produzem) · `revisor-bncc`, `revisor-pedagogico`, `revisor-visual-impressao`, `testador-atividades` (auditam, somente leitura).
Dispare com `Agent(subagent_type=<nome>)`, passando: caminho do `kit.yaml`, etapa/ano, o que foi decidido, o que NÃO fazer e o formato de saída esperado. Revisores não devem receber a sua conclusão — dê o artefato, não a opinião. Se o tipo não for reconhecido (agentes criados com a sessão aberta), use `general-purpose` colando o conteúdo de `.claude/agents/<nome>.md` no prompt.

**Codex:** esta skill também é lida pelo Codex (`.agents/skills/material-desplugado` → symlink para esta pasta) e os subagentes existem como `.codex/agents/*.toml` (nomes em snake_case: `revisor_bncc` etc.), gerados por `scripts/sync_codex_agents.py` a partir de `.claude/agents/*.md` (fonte única). Veja `AGENTS.md` na raiz. No Codex, peça o subagente pelo nome; "Agent(subagent_type=...)" é sintaxe do Claude Code.

## Referências (leia sob demanda)
`01-bncc-computacao` códigos oficiais por etapa · `02-bncc-cruzamentos` BNCC geral/Campos de Experiência · `03-progressao-pedagogica` idade × conceito × formato × motricidade · `04-catalogo-mecanicas` mecânicas de atividade (com ideia de adaptação BR) · `05-guia-visual-e-impressao` sistema visual · `06-anti-slop` · `07-modelo-plano-de-aula` · `08-modelo-atividade` · `09-licencas-e-direitos` · `10-mercado-e-produto-lowticket` · `11-checklists-qa`.
