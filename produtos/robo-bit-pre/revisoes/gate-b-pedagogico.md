# Gate B pedagógico: robo-bit-pre (pré-escola, 5 anos, 20 crianças)

Conferido em kit.yaml, paginas/*.j2 e PNGs de dist/. validar_kit.py: APROVADO (0 erros). O solver confirma A03: ótimo = 4 comandos, 2 soluções. O validador NÃO vê os problemas abaixo.

## Itens do Gate A
- Resolvidos: 1 (peças em tiras, tempos alinhados), 2 (trilha de 6 semáforos), 3 (✓ e barra nas luzes, funciona em P&B), 4 (A02 com ordem única), 5 (trios, cartaz de "cima"), 6 ("mesmo tamanho?"), 7 (A01 +4 cartas, A04 +1/+1), 9, 12, 13.
- Parciais: 8 (carga), 10 (antropomorfismo residual), 11 (versão sem recorte).

## BLOQUEIA ENTREGA
1. A02, folha da criança: as casas de colagem encolhem para cerca de 34 mm no PDF, mas as cartas têm 38 mm (medido em p-3.png). A carta não cabe e sobrepõe a vizinha. Correção: casas com largura fixa (flex-shrink:0), 2x2 ou setas menores.
2. A04, folha da criança: a casa de colagem mede 40x30 mm e as cartas 36x36 mm, então a carta invade o semáforo de baixo. Correção: casa de 40x40 mm e 2 linhas de 3 com espaço vertical, ou cartas de 36x28 mm sem perder o mínimo.

## AJUSTAR
3. A04, decisão e ambiguidade: os semáforos ficam fora da trilha, então a carta continua sendo correspondência 1:1. A previsão se reduz a contar verdes (3). Os números 1-6 dos semáforos coincidem com os da trilha, e a resposta é 3, igual ao semáforo 3. A criança pode acertar sem raciocinar. Correção: sequência com 4 verdes (ex.: V V F V F V, resposta 4) e pôr o peão (ou o dedo) saindo da casa 0 a cada carta. Alternativa: trocar os números da trilha por pontinhos.
4. A04, símbolo: "anda" usa a MESMA seta azul para cima de "cima" na A03, mas a trilha é horizontal e o robô olha para a direita. Isso entra em conflito com a A03 (seta = direção). Correção: usar um ícone próprio de "pé/vai", ou seta para a direita na trilha.
5. kit.yaml desatualizado: A04 objetivo_observavel e evidencia dizem "5 semáforos / 5 cartas", mas a folha e o gabarito têm 6. O guia diz "Menos desafio: 3 semáforos" e "criar a sequência", e a folha não traz nada disso. Correção: alinhar o texto e acrescentar uma linha em branco de semáforos para a criança criar.
6. A04, folha de peças separada: o plano P03 manda "imprimir 1 folha de A04" e lista só "folha A04" em materiais. Não cita a folha de peças (p.6), que é obrigatória. O guia diz "imprima 1 por criança" sobre 6 páginas, o que inclui a capa. Correção: citar as 2 páginas (sugerir frente e verso) e excluir a capa.
7. Tempo: a premissa diz aula de 40 min, mas P01 e P02 têm 45 min. P02 soma 9+25+8+4 = 46 min, e o rótulo diz 45. A ref. 03 recomenda 20-30 min por aula, em blocos de 5-10. Correção: dividir P01 em 2 sessões (A01; A02 + roda), ou declarar 2 sessões de ~25 min. Tirar 1 min de P02.
8. Recorte vs tempo: a criança corta 8 cartas em A01 e A03 e usa 4 (A01: 8 recortes em 15 min com colagem e fala). Correção: padrão com cartas já separadas em tiras de 1 linha por mesa, ou usar só as cartas necessárias mais 2 extras. A "versão sem recorte" (premissa: "versões incluídas: cor, P&B e sem recorte") não é um arquivo. Plastificar 240 cartas (A01+A02, 20 crianças) em 15 min é irreal. Correção: corrigir a premissa e sugerir 1 jogo por trio.
9. A01, padrão inferível? Fileiras 2 e 3 mostram menos de um ciclo repetido ("flor, árvore, estrela, ?" e "estrela, estrela, flor, ?"). Qualquer figura é defensável. Correção: mostrar 2 ciclos nas linhas 2 e 3, com a lacuna no fim.
10. A03, abertura: 7 trios com 1 grade de fita no chão. Correção: 2-3 grades, ou rodízio com a sala dividida. "Direita" no chão ainda é ambígua para quem comanda; marcar a direita (fita ou pulseira).
11. A03, depuração só no quadro: nenhuma criança pratica. Sugestão: um cartão com defeito por trio.
12. Antropomorfismo: "o robô anda", "ensina o robô Bit a repetir", "o que o robô faz quando está vermelho?". Trocar por "o programa manda" (P01 abertura, P03 perguntas).

## SUGESTÃO
13. A04 pede "marcar a casa final" com giz: P&B e baixa visão aceitam, mas dar um peão de papel evita rasuras. A capa lista EI03CO01-06 sem o 05.

## Veredito
NÃO APROVADO ainda: corrigir 1-2 (layout das casas) e 3 (resposta que coincide por acaso), e revisar 4-9. O restante da estrutura está sólido: A03 é resolvível e sem erro de gabarito, A02 tem ordem única, A04 funciona em P&B.
