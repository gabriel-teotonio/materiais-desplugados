# Checklists de qualidade e testes

## O que cada teste automático pega (e o que NÃO pega)
| teste | pega | não pega (precisa de revisor humano/agente) |
|---|---|---|
| `bncc_lookup.py` / `validar_kit.py` | código inexistente, ano/etapa errados, verbo não observável, mecânica proibida, pouco recorte/jogo, peça menor que o mínimo, plano sem campos, soma de tempo errada | se a atividade REALMENTE exercita a habilidade (revisor-bncc), se é divertida |
| `solver.py` | grade sem solução, gabarito que falha, gabarito não ótimo, falta de peças (`pecas`), "bug" de depuração que não é bug, ambiguidade (nº de soluções mínimas) | clareza visual da grade |
| `qa_pdf.py` | não-A4, nº de páginas errado (estouro/falta), fonte não embutida, texto proibido (lorem, TODO, `{{`), conteúdo a < 6 mm da borda, página vazia/lotada de tinta | hierarquia, estética, legibilidade fina |
| `revisor-visual-impressao` | hierarquia, slop, linha de corte, consistência, P&B | pedagogia |
| `testador-atividades` | tarefa ambígua, peças insuficientes, inconsistências entre kit/páginas/planos | beleza |

## Gate A — especificação (kit.yaml) — todos devem passar
- [ ] `validar_kit.py` APROVADO (0 erros; avisos lidos e justificados no kit.yaml)
- [ ] Todo código BNCC citado vem de `bncc_lookup.py` e o revisor-bncc deu OK/ressalvas aceitas
- [ ] Cada atividade responde: o que a criança DECIDE? (campo `decisao_computacional`)
- [ ] Progressão: no máximo 1 conceito novo por atividade; dificuldade crescente
- [ ] ≥ 80% mão na massa; ≥ 50% recorte/montagem útil; ≥ 1 jogo; versão sem recorte
- [ ] revisor-pedagogico sem "BLOQUEIA ENTREGA"
- [ ] Origem e licença registradas (`origem`), nenhuma fonte classe B/C copiada

## Gate B — produto (PDF) — todos devem passar
- [ ] Build cor e P&B sem erro; `qa_pdf.py` APROVADO nas duas; mesmo nº de páginas
- [ ] Olhou-se CADA página (PNG) — hierarquia, respiro, linhas de corte, peças nos tamanhos
- [ ] Teste de 30 s anti-slop em cada página (references/06 §D)
- [ ] testador-atividades: nenhum "travou" não resolvido; inventário de peças ≥ gabarito
- [ ] Impressão real (se possível): imprimir 1 página em A4 comum, cortar 3 peças, conferir escala, margem, legibilidade
- [ ] Consistência: título/número/código BNCC iguais em kit.yaml, páginas e planos (`grep`)
- [ ] Texto de venda honesto (só o que existe no PDF)
- [ ] Créditos/licenças presentes (fontes OFL, arte de terceiros)

## Definição de PRONTO
Gate A e Gate B aprovados + relatório ao usuário com: arquivos gerados, nº de páginas/atividades/planos, resultados dos testes (cole as linhas "QA: APROVADO"/"validar_kit: APROVADO"), pendências conhecidas e riscos de direitos. Se algo não foi testado (ex.: impressão real), diga que não foi.

## Rodadas de correção
Máximo 3 rodadas por gate. Se persistir um "BLOQUEIA", pare e reporte o impasse com a evidência, em vez de afrouxar a regra.

## Lições do kit piloto (robo-bit-pre) — erros que os testes automáticos NÃO pegaram e os revisores pegaram
1. Casas de colagem encolhendo em flex (carta não cabia) → `flex:none` + MEDIR no PNG.
2. Resposta coincidindo com o número do semáforo/casa; padrão com menos de 1 ciclo; peças sem reservas.
3. Ícone da meta errado (a estrela no lugar da bateria): `meta_icone` é parâmetro separado de `meta`.
4. Tempos de plano irreais (agora regra em `validar_kit.py`); contagem de itens inconsistente entre kit.yaml e folhas (5 vs 6 semáforos).
5. P&B: cores diferentes viraram a mesma massa cinza → tons distintos no `body.pb`.
6. Promessa de "versão sem recorte" sem arquivo → `cartas.html.j2` (cartas reutilizáveis).
7. Atividade que não é grade (semáforos) ficou sem teste por código → `solver.py` bloco `semaforos`.
Referência viva: `produtos/robo-bit-pre/` (kit.yaml, páginas, revisões dos 2 gates em `revisoes/`).
