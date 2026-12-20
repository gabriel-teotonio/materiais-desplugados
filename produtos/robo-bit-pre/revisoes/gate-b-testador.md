# Gate B - Testador (robo-bit-pre)

Veredito: AJUSTAR

| atividade | aluno simulado | professor | código | veredito |
|---|---|---|---|---|
| A01 | ok (8 figuras, 4 lacunas, 4 reservas) | ok | pecas conferem (12 "carta" = 8 A01 + 4 A02) | ok |
| A02 | ok (4 cartas embaralhadas, 1 a 4) | ok | gabarito = figuras | ok |
| A03 | ok (3 cima, 3 dir, 1 baixo, 1 esq; 2 soluções) | Aula 2 soma 46 min, não 45 | solver ok (4 de 8 peças, 2 soluções, depuração 1 erro) | AJUSTAR |
| A04 | travou: pág. 5 não diz onde estão as cartas (pág. 6) | ok, mas kit.yaml diz 5 semáforos | solver NÃO cobre A04; manual: 3 anda + 3 para usados de 4+4 | AJUSTAR |

## Bugs
1. A04, kit.yaml: objetivo_observavel diz "5 semáforos" e evidencia diz "5 cartas coladas". A folha tem 6 semáforos e o gabarito tem 6 cartas. Corrigir para 6.
2. A04, folha da criança (pág. 5): nada aponta para a pág. 6, onde estão as cartas. Criança e professor podem não achar. Correção: acrescentar na pág. 5 "Cartas na página seguinte" (ou na linha do professor).
3. P02 (Aula 2): 9+25+8+4 = 46, mas duracao_min = 45. Correção: abertura 8 min.
4. P01: o material lista "3 cartas grandes de movimento para a roda", mas o roteiro não usa nenhuma. Remover do material ou usar na abertura (palma, pé).
5. Menor, A04: a trilha tem posição 0 (robô) e casas 1 a 6, e a numeração dos semáforos também vai de 1 a 6. A criança pode confundir "semáforo 3" com "casa 3". Sugestão: usar números diferentes ou pontos na trilha. O professor lê que cada verde avança 1 casa? O enunciado fala só em "anda". Dizer "anda 1 casa".
6. O solver e o validar_kit só verificam grades (A03). A04 não tem inventário em `grade.pecas` nem checagem por código. Verificado à mão (itens abaixo).

## Verificações A04 (foco)
- Semáforos da folha: V, R, V, V, R, R.
- Gabarito professor: anda, para, anda, anda, para, para. Confere com a folha.
- Casa final: 3 verdes, robô termina na casa 3. Confere com o texto do gabarito e com a trilha.
- Peças: 4 "anda" + 4 "para" (carta solida x8). Necessárias 3+3, reservas 1+1. Suficiente em qualquer ordem, inclusive se errarem uma carta.
- Ordem no gabarito: 6 cartas em ordem de semáforo, sem conflito com as peças (sem numeração nas cartas, intencional).
- Cartas distinguíveis sem cor: seta contra quadrado, com rótulo "anda"/"para". Semáforo tem ✓ e barra. P&B legível.

## Inventário (HTML aluno-cor, igual no P&B)
"carta" 12, "carta solida" 16, "cartas" 4 (contêineres). A01 8, A02 4, A03 8, A04 8. Todas as atividades têm peças suficientes. A03: 4 setas usadas de 8 (peças-isca baixo e esquerda).

## Consistência e versões
- Títulos, códigos BNCC e rodapés iguais em kit, folhas e planos. EI03CO03/04/05 na pág. 4 é consistente.
- PDFs cor, P&B e professor: 6 páginas cada. Texto cor e P&B idêntico (diff vazio). A04 em P&B resolvível (✓ e barra).
- Nenhuma página promete algo inexistente. O guia diz "Guia do professor em arquivo separado" e existe.
- Pág. de créditos do professor: pílula vazia no canto superior direito (cosmético).

## Tempo de preparação
Professor: ≤ 15 min por aula (10 min de corte por turma + impressão). Plausível. Roteiros P01 (45) e P03 (40) somam certo.
