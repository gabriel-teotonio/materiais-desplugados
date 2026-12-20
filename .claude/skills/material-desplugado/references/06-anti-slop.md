# Anti-slop — o que NUNCA entra no produto (e como reconhecer)

"Slop" = material que parece pronto, mas não foi pensado: genérico, decorativo, inconsistente, sem função pedagógica.
Todo revisor (e o orquestrador) passa por esta lista. Um único item "BLOQUEIA" impede a entrega.

## A. Slop pedagógico (BLOQUEIA)
1. Atividade sem código BNCC **verificado** (`bncc_lookup.py`) ou com código que não corresponde ao que a criança faz.
2. Objetivo com verbo não observável (entender, saber, conhecer, aprender, compreender).
3. Atividade cuja ação principal é **cobrir pontilhado, pintar, ligar pontos, copiar, caça-palavras** com tema "robô/computação" colado por cima. Colorir só pode ser apoio (ex.: pintar a peça depois de usá-la).
4. "Pensamento computacional" só no título: se tirar as palavras "robô/algoritmo" e a tarefa continuar a mesma, é slop.
5. Instrução que a criança da etapa não consegue ler, ou comando ambíguo (esquerda de quem? o robô está virado para onde?).
6. Puzzle sem solução, com solução trivial óbvia, ou com peças insuficientes para o gabarito (o `solver.py` e o inventário pegam isso).
7. Um conceito novo por atividade — kits que "cobrem tudo" em 1 folha são slop de cobertura.
8. Reflexão ausente: nenhuma pergunta mediadora, nenhuma sistematização no plano.
9. Cidadania digital moralista ou assustadora, ou que peça dados pessoais reais da criança.

## B. Slop visual (BLOQUEIA se afetar o uso; AJUSTAR se só estética)
1. **Arte raster gerada por IA** (mãos/rostos/olhos estranhos, texto ilegível dentro da imagem, estilo "brilhoso", fundo borrado, objetos que não fazem sentido). Nada de imagem gerada em modelo de difusão. Ilustração é vetor do sistema do projeto (kitlib/assets/svg) ou arte licenciada de forma explícita (references/09).
2. Emoji ou ícone de fonte como ilustração principal; clip-art de estilos misturados (flat + contorno grosso + 3D).
3. Elemento decorativo que compete com a tarefa (moldura florida, mascote repetido em todo canto, estrelinhas, fundo estampado). Regra: **todo elemento ensina, orienta ou é peça de uso.**
4. Hierarquia plana: tudo do mesmo tamanho/peso; a área de trabalho não é o maior elemento; texto longo antes da tarefa.
5. Layout de Word/Canva-padrão: moldura preta, WordArt, título com contorno azul, caixas desalinhadas, margens irregulares.
6. Fundos cheios/gradientes/sombras que gastam tinta e borram na impressora; texto sobre imagem; texto claro sobre fundo colorido médio.
7. Cor como única informação (daltonismo e impressão P&B quebram a atividade).
8. Linha de corte inexistente, inconsistente ou cortando a figura; peças coladas sem gutter; peças fora da margem segura (< 6 mm).
9. Tipografia sem legibilidade para a idade (menor que o mínimo em references/05), mistura de mais de 2–3 famílias, caixa-alta longa.
10. Personagens sem papel: o robô/personagem que aparece sempre igual e só "enfeita". Personagens servem para dar contexto narrativo (ex.: o robô precisa chegar à bateria), não para preencher espaço.
11. Pessoas sem diversidade, estereotipadas, ou sempre só de um tipo.

## C. Slop de produto (AJUSTAR)
1. Título/promessa de venda que o conteúdo não cumpre ("100% BNCC" sem validação, "50 atividades" que são 12 repetidas com troca de cor).
2. Páginas-preenchimento para inflar número de folhas.
3. Texto de plano de aula genérico copiado entre atividades (troque só o título e o resto igual = slop).
4. Créditos/licenças ausentes para qualquer elemento de terceiros.

## D. Teste rápido de 30 segundos (faça em cada página)
- Cubra o título: dá para saber o que a criança faz? (sim = bom)
- Tire as cores (P&B): ainda funciona? (sim = bom)
- Pergunte "para que serve este elemento?" para cada objeto na página; sem resposta = remova.
- A professora consegue explicar a atividade em 2 frases? (sim = bom)
