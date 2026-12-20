# Gate B (BNCC) - robo-bit-pre

Escopo: kit.yaml, dist/*.html, dist/*.pdf (pdftotext), paginas/*.j2 e previas PNG.

## Codigos
Os 6 codigos existem (bncc_lookup rc=0 para todos): EI03CO01 a 06. Todos sao pre-escola, eixo Pensamento Computacional.
O grep no HTML, no PDF e nos .j2 so achou esses 6, sem codigo fantasma.
Os textos oficiais na folha do professor sao literais (conferidos um a um contra o lookup).

## Tabela
| atividade | codigo | veredito | motivo | correcao minima |
|---|---|---|---|---|
| A01 | CO01 | OK | A crianca completa o padrao e diz "o que repete". Bate com "reconhecer padrao de repeticao". | - |
| A02 | CO02 | OK | Ordena 4 cartas e narra primeiro/depois/ultimo. Gabarito confere com as pecas. | - |
| A03 | CO03 + CO04 | OK | Executa com o dedo e com o corpo (trios na grade do chao). Representa o caminho com setas. Ha so 2 solucoes de 4 passos, e as duas estao no gabarito. | - |
| A03 | CO05 | AJUSTAR | A comparacao so acontece na aula (trocar de folha, roda). A folha da crianca nao pede nada para comparar. Se os dois colegas montarem o mesmo caminho, nao ha comparacao entre solucoes diferentes. | Incluir na fala do professor da folha: "Mostre ao colega. O seu caminho e igual ou diferente? Os dois chegam?". Ou orientar a dupla a montar um caminho diferente do colega. |
| A04 | CO06 | AJUSTAR | A aderencia agora e razoavel: pergunta "e verdade que esta verde?" e a decisao em dois estados. Ha problema de consistencia: o kit.yaml diz 5 semaforos (objetivo e evidencia) e a folha, o guia e o gabarito tem 6. | Corrigir o kit.yaml para 6 semaforos (objetivo_observavel e evidencia). |
| Capa aluno (cor e P&B) | CO01-06 | FALHA (menor) | A capa lista "EI03CO01 · 02 · 03 · 04 · 06" e omite o CO05, que o rodape da A03 e o guia citam. | Trocar por "01 · 02 · 03 · 04 · 05 · 06". |

## Alegacoes normativas (research/bncc/computacao-oficial.md §7)
- Res. CNE/CEB 2/2025, Art. 32 §1º III: a citacao "deverá incluir: [...] III - a computação desplugada" e literal. O [...] omite os incisos I e II de forma honesta.
- "Anexo ao Parecer CNE/CEB nº 2/2022" como fonte dos codigos EI03CO confere (fonte #1 da pesquisa).
- Ressalva: o kit.yaml (premissas) diz "Sem tela, conforme Res. CNE/CEB 2/2025". A Resolucao exige computacao desplugada. Ela nao diz "sem tela". O guia fala "em linha com", que e correto. Ajustar a premissa para "em linha com" (nao esta no produto impresso).
- A Resolucao nao altera nem renumera as habilidades, conforme a nota do §7.

## Outros pontos
- Cobertura: so o eixo Pensamento Computacional, e isso esta declarado nas premissas. Mundo Digital e Cultura Digital nao existem no kit. O titulo nao os promete. Conceitos prometidos (padroes, sequencia, algoritmo, condicional) tem atividade. "localizacao_espacial" e "logica" aparecem como conceito sem codigo proprio, o que e aceitavel.
- Marketing: nao ha "100% alinhado" em nenhum arquivo. "BNCC Computação" na capa e honesto.
- Gabaritos conferidos contra as imagens. A3: so ha 2 caminhos de 4 passos, e o programa com defeito sai do mapa. A4: anda, para, anda, anda, para, para, com 3 verdes e casa final 3. A2 confere.
- tempo_min bate com os planos: A01 e A02 15 min cada, A03 25, A04 20.
- kit.yaml A02 materials: "feijão e algodão (opcional" e "para plantar de verdade)" estao quebrados em 2 itens por causa da virgula. E cosmetico.

## Veredito geral: APROVADO COM RESSALVAS
Nao ha codigo inexistente nem ano errado, e o texto oficial esta literal.
Faltam tres correcoes pequenas antes de vender:
1. Ajustar a capa para incluir o CO05.
2. Corrigir o kit.yaml de 5 para 6 semaforos.
3. Dar ao CO05 uma acao observavel na folha ou no roteiro da A03.
Depois delas, a frase "alinhado a BNCC Computação" pode ser usada. Nao use "100%".
