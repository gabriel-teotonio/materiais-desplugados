# Guia visual e de impressão (resumo + pesquisa)
**Estado do sistema (aplicado):** paleta daltônica-segura em `base.css` (azul #2457C5, roxo #A98BE0, verde #1F7A4D, coral #E8553F, teal só interface; **âmbar só preenchimento**; texto pequeno usa `--c-*-ink`). Resíduo conhecido: coral×verde em protanopia (ΔE 9) → comandos com essas cores TÊM formas distintas; nunca dependa da cor. Teste: `python3 -I tools/teste_daltonismo.py .claude/skills/material-desplugado/templates/base.css`.
**Tamanhos/medidas por idade são [PRÁTICA COMUM], não há estudo aberto — valide com crianças reais.**
**Lacunas do sistema (ordem de construção):** moldura de carta (corte cinza + moldura decorativa + ID no canto), personagens/mascote (robô de frente + 4 crianças diversas), ícones extras (cotidiano BR, interface, cidadania digital, binário), tabuleiro 4×A4, macros de capa/como-usar/plano tabular/gabarito, modelo de prévia de venda 1080/1200 px com marca d'água "AMOSTRA", modo "traço para colorir".

---

# Guia visual de pesquisa: materiais desplugados imprimíveis (fase 1)

Legenda de evidência: **[VISTO]** = página/imagem que abri e olhei; **[MEDIDO]** = medido com ferramenta (pdfimages/pdffonts/script); **[INFERIDO]** = dedução minha a partir do que vi; **[PRÁTICA COMUM]** = convenção conhecida de gráfica/design/literatura que NÃO verifiquei nesta rodada.

## 0. Escopo real e limites da pesquisa (leia primeiro)

- **Olhei em detalhe (60 dpi, ~440 px/página):** 3 imagens do usuário; Ferrari "Programação Desplugada" p18, p25, p26, p28; TICON p8; Almanaques p20; Várzea Paulista p6; EduCAPES/IFPR-Atividades p12.
- **Olhei em folha de contato (miniaturas, dá layout/cor/estilo, não dá detalhe fino):** Ferrari p1–40; Almanaques p1–24; TICON p1–24; EduCAPES-743058 p1–24; IFSC p1–22; UFRJ p1–24; UDESC-Crema p1–24; Várzea p1–24; GEG "BNCC na prática" p1–32; PBH 9º ano p1–32; CS Unplugged clássico PT-BR p1–60; KIBO Animals p1–39; KIBO Sensing; SciGirls; Manas Digitais (15 págs, capturas); Pensar RN (19 págs, capturas); 4 printables novos do CS Unplugged (setas, grade, Esquerda/Direita, crachás).
- Total: ~20 fontes, ~330 miniaturas e 11 páginas em detalhe. Amostras em `research/visual/amostras/` (`ferrari_p18/p25/p26/p28`, `ticon_p8`, `almanaques_p20`, `varzea_p6`, `educapes743_p12`, `manas_p07`, `pensarRN_p09`, `usuario_*`).
- **Não fiz** pesquisa ao vivo em Elo7/Hotmart/TPT (sem baixar anúncios); a seção 6 usa as 2 imagens de vitrine do usuário [VISTO] + prática comum marcada como tal. Os relatórios `research/referencias/*.md` e `research/bncc/*.md` dos outros agentes não existiam quando terminei (só JSON/texto BNCC).
- Fonte inútil para visual: `kidsakoder-my-robotic-friends` é na verdade um molde de "cup stacking" (pretos sobre branco), não robôs [VISTO]. IFSC, UFRJ, UNESP, RENOTE são artigos acadêmicos só-texto [VISTO miniaturas]: nada a copiar.

## 1. Layouts que funcionam por tipo de atividade

Referência de página: A4 = 210×297 mm; margem útil do nosso `base.css` = 182×271 mm.

| Tipo | O que funciona (evidência) | Medidas / nº de peças sugeridos |
|---|---|---|
| **Grade + robô** | Giz&Clique "Leve o robô até a estrela": grade 5×5 de células quadradas grandes, robô no canto inferior, estrela na meta, 3 obstáculos azuis arredondados, instrução curta em cima [VISTO usuario_giz-clique-folhas]. Ferrari p18 usa grade 15×15 minúscula para desenho com setas — ok para 9+, ilegível para 6–7 [VISTO]. | Pré/1º–2º: 3×3 a 4×4, célula 28–40 mm; 3º–5º: 5×5 a 6×6, célula 20–28 mm; 6º+: até 10×10, célula 12–18 mm [PRÁTICA]. Grade ocupa 55–70% da altura útil; sequência/lacunas embaixo. CS Unplugged "grade" ocupa o A4 com ~7×9 células sem robô (mínimo possível) [VISTO]. |
| **Cartas de comando** | Setas grandes, preenchimento chapado, contorno escuro grosso, moldura arredondada, 1 comando por carta; a seta ocupa ~60% da carta [VISTO usuario_giz-clique-cartas]. CS Unplugged setas: 8×5 = 40 cartas por folha, passo ≈ 23,8 mm [MEDIDO: imagem 2575×1602 px a 344 ppi = 190×118 mm], mas só ícone preto sobre branco, sem cor/moldura [VISTO]. | Pré: carta 40–50 mm (2×3 = 6 por A4... até 9); 1º–3º: 30–35 mm (4×5 = 20/folha); 4º+: 22–26 mm (6–8 colunas). Repetir cada comando 4–6× (CS Unplugged repete setas 8×) [VISTO]. Incluir 2–4 cartas em branco/“Repetir n×”. |
| **Cartas ilustradas ("Dança do Robô")** | Carta vertical ~63×88 mm com moldura colorida (verde/azul), rótulo em caixa alta em cima ("BATER PALMAS", "DOIS PASSOS"), personagem de corpo inteiro num painel de fundo suave [VISTO usuario_giz-clique-cartas]. | 2×3 ou 2×4 por A4 [INFERIDO pela imagem: 2 colunas visíveis]. |
| **Tapete/tabuleiro** | Manas Digitais p7: tabuleiro de percurso amarelo com borda roxa, personagem na largada, 4 cartas de comando ao lado — peça central grande + cartas laterais [VISTO manas_p07]. Ferrari não tem tapete A3. | Tapete 4 folhas A4 coladas (420×594 mm) com células 90–100 mm para uso no chão com robô-criança [PRÁTICA]. Marcar linhas de montagem com 5 mm de sobreposição. |
| **Trilha de recortar e colar** | Ônibus até a escola: grade 6×7 com 6 obstáculos, ônibus e escola nas pontas, 14 peças de estrada em duas fileiras abaixo da linha pontilhada [VISTO usuario_onibus-escola]. Mecânica boa; falhas: peças de ~6 mm, obstáculos em círculo vermelho "X" (ícone de proibido, não objeto do mundo), título WordArt, moldura preta tipo Word, sem nome/data. Ferrari p26 "Aventura na floresta": 5×5 + tampinhas coladas, 5 passos numerados em vermelho, instruções coladas na grade [VISTO ferrari_p26]. | Peças de trilha devem ter 20 mm (≥ 15 mm absoluto) com a célula da grade do mesmo tamanho. 12–18 peças por folha com gutter 4 mm. Incluir ≥2 peças "extras" ou "erradas" para tornar o encaixe uma decisão. |
| **Ordenar sequência** | Ferrari p25 "Folha de impressão": 4–6 cartões por linha com tesoura acima de cada coluna, fotos/ilustrações de passos (lavar mãos, sanduíche, avião, pneu) em 5 linhas [VISTO ferrari_p25]. Ferrari p30/p37: 6 quadros com rótulo numérico vermelho. | 4–6 cartas por faixa, carta 36×36 a 40×40 mm; trilho de numeração 1…n com lacunas de 40 mm no verso/outra folha. |
| **Depuração** | Ferrari p28 "Depurando desenhos": 3 passos numerados em vermelho (1 comece… 2 siga… 3 "Ops! erros…"), grade com o desenho-alvo, faixa "COMECE AQUI" com 3 linhas de setas vermelhas [VISTO ferrari_p28]. Falha: setas vermelhas idênticas em tamanho pequeno dificultam achar o erro. | Mostrar (a) resultado desejado, (b) programa com 1–2 erros marcados só no gabarito, (c) espaço para reescrever o trecho. Usar cartas recortáveis para "trocar a peça errada". |
| **Classificação** | Giz&Clique "Liga ou não liga?": 8 ícones em contorno em grade 4×2 para recortar e 2 caixas de destino (verde "liga", coral "não liga") com cor + ícone [VISTO usuario_giz-clique-folhas]. | Objetos 22–28 mm; 2–3 áreas de destino de ≥ 60×50 mm; cor + rótulo + símbolo. |
| **Binário/pixel** | Ferrari p9–p16: cartas de pontos 1-2-4-8-16 sobre fundo azul e "Colorindo com números" em grade 10×10; nitidez ok, mas fundo azul-gradiente reduz contraste [VISTO miniaturas]. CS Unplugged clássico p13–p28: pontos preto e branco, 5 cartas 1–16 [VISTO miniaturas]. | Cartas 5 por faixa: tamanhos 16/8/4/2/1 pontos; carta ≥ 30×40 mm; pixel de 8–10 mm para grade de colorir. |
| **Jogo** | Cartas + tabuleiro + regra de 3–4 linhas no verso. Manas p7 mostra o conjunto (tabuleiro + cartas) em uma página [VISTO]. | Incluir peça-pino recortável (ficha de robô em pé). |
| **Plano de aula (professor)** | Pensar RN p8–p17: faixa azul com título "PLANO DE AULA…", barras de seção (Descrição, Objetivos, Habilidades BNCC, Materiais), 1 plano por página, ícone numerado grande no canto [VISTO pensarRN_p09]. TICON p8: tabela "Duração / Roteiro / Observações" [VISTO ticon_p8]. Almanaques p20: ficha com Disciplinas, Objetivos, Pilares do PC, Competências, Regras do jogo, cenário em quadrinhos numerados 1-2-3 [VISTO almanaques_p20]. KIBO: tabela "Prior knowledge / Objectives", materiais, vocabulário [VISTO miniaturas]. | 1–2 páginas por aula. Colunas obrigatórias: código BNCC, objetivo observável, tempo, materiais, roteiro cronometrado, perguntas, adaptação, avaliação. Texto 10–11 pt (professor). |
| **Capa** | Ferrari p1 (capa colorida, sobrecarregada), Manas p1 (fundo amarelo chapado + personagem + título roxo grande, sem ruído) [VISTO]. Manas é o melhor do corpus. | Título ≥ 48 pt; 1 personagem/objeto; 2 cores + neutro; faixa de etapa ("Pré-escola"). |
| **Como usar / instruções** | Almanaques p18 "Como usar as fichas de atividade"; Manas p5 "Introdução ao conteúdo"; Várzea p6 "Conversa com o professor" [VISTO]. | 1 página: ícone de imprimir (A4, escala 100%), de recortar, de guardar; lista de materiais; tabela "quantas folhas imprimir"; versão P&B. |

## 2. Convenções de recorte

- **Estilos de linha** [VISTO]: Giz&Clique usa contorno externo cinza fino pontilhado (linha de corte) + moldura decorativa interna colorida tracejada (não confundir com corte) [usuario_giz-clique-cartas]. Ferrari p25 usa ícone de tesoura sobre a coluna a recortar [ferrari_p25]. Peças do ônibus usam tracejado cinza em cada quadradinho [usuario_onibus-escola]. EduCAPES-743 usa pontilhado grande para recortar a trilha inteira [educapes743_p12].
- **Convenção recomendada** [PRÁTICA COMUM]: tracejado 3 mm traço + 2 mm vazio, 0,4–0,5 pt, cinza #6B7280 → corte; ponto-traço (— · —) → dobra; faixa "✂ recorte nas linhas tracejadas" no início da área recortável (já temos `faixa_recorte`).
- **Gutter entre peças** [PRÁTICA]: 4–5 mm para crianças de tesoura (dá espaço para errar sem cortar a figura vizinha); peças coladas lado a lado (gutter 0) só para 8+ ou quando há guilhotina.
- **Cantos arredondados** [PRÁTICA/VISTO]: raio 2,5–4 mm; Giz&Clique usa ~4 mm e é a única referência que parece "pronta para criança" [VISTO].
- **Margem de segurança de corte**: arte a ≥ 3 mm da linha de corte para que um corte torto não corte o desenho [PRÁTICA]. Nos cartões Giz&Clique há folga clara entre seta e linha [VISTO].
- **Abas de cola** [PRÁTICA]: aba de 8–10 mm tracejada com "cole aqui", só para cubo/caixa; para anos iniciais, evitar 3D e preferir peça plana colada em grade.
- **Numeração de peças**: no canto superior (ex.: estrela no Giz&Clique serve de ID de conjunto [VISTO]); ícones de cor + código "A1…" ajudam o professor a reorganizar cartas misturadas. Ferrari p30 numera quadros com quadradinho vermelho [VISTO].
- **Tamanho mínimo da peça por idade** [PRÁTICA, sem fonte de motricidade fina localizada nesta rodada]: 4–5 anos ≥ 40 mm e corte só em linhas retas (ideal: já pré-cortado ou "dobre e rasgue"); 6–7 anos ≥ 30 mm, cantos suaves; 8–10 anos ≥ 20 mm; 11+ ≥ 15 mm. As peças de estrada do ônibus (~6 mm) falham [VISTO].
- **Alternativa sem recorte** (já exigida no projeto): cada peça precisa de versão "para riscar/ligar" na mesma página.

## 3. Tipografia por faixa etária

- **Famílias encontradas** [MEDIDO pdffonts]: Calibri/Calibri-Light (Ferrari, TICON, Várzea), Lato-Black e Century Gothic Bold em títulos (Ferrari), Times New Roman (EduCAPES-743, Várzea, UFRJ), League Spartan Bold (TICON títulos), Noto Sans (CS Unplugged printables). Nenhuma das fontes de aluno usa fonte de alfabetização ('a' de um andar) [VISTO]. Giz&Clique usa sans geométrica semibold nos títulos (parece Poppins/Nunito) [VISTO].
- **Tamanhos [MEDIDO por altura de caixa de palavra do pdftotext, ≈ 1,2 × corpo]:** TICON p8 corpo ≈ 8–9 pt (caixa 10); Várzea p6 ≈ 10–11 pt (caixa 13); Almanaques p20 ≈ 9–10 pt; Ferrari instruções ≈ 12–14 pt. (Ferrari está em Letter, valores relativos.)
- **Faixas recomendadas** [PRÁTICA COMUM]: 
  - 4–5 anos: a criança não lê texto; apenas rótulos de 1 palavra em caixa alta bastão 24–32 pt; instruções de 1 linha para o professor ler em voz alta em 12–14 pt, além de ícones.
  - 6–7 anos: Andika/Escolar 18–22 pt, frases de ≤ 8 palavras, entrelinha 1,4–1,5.
  - 8–10 anos: 14–16 pt, ≤ 2 linhas por instrução.
  - 11–14 anos: 11–13 pt (Nunito/Andika regular ok).
  - Professor: 10–11 pt; legenda/rodapé mínimo 8 pt.
  - Títulos: Fredoka SemiBold 24–32 pt na página de aluno; 40–60 pt na capa.
- **Evidência sobre fontes de alfabetização**: Andika (SIL) foi desenhada para alfabetização, com 'a' e 'g' de um andar e I/l/1 distintos [PRÁTICA COMUM; não achei estudo comparativo nas fontes baixadas — marcar como recomendação, não "prova"]. Nosso `--fonte-crianca: Andika` já está certo.
- **Evitar**: maiúsculas contínuas em parágrafos; texto em itálico; números pequenos dentro de ícones (Ferrari p18: "2→ 1↓ 1→" em 8–9 pt nas células, quase ilegível para criança [VISTO ferrari_p18]).

## 4. Ilustração

- **Funciona** [VISTO]: flat vetor com contorno escuro grosso, formas simples, cor chapada, poucas cores por ilustração (Giz&Clique: setas e crianças; Manas Digitais: personagem com lâmpada, mesmo traço roxo em todas as páginas). Consistência de personagem/estilo em todo o material é o que mais separa "produto" de "colagem".
- **Parece amador** [VISTO]: 
  - Colagem de clip-arts de estilos diferentes na mesma página — Ferrari p26 (abelha 3D, flores, bolinhas com degradê, tampinhas fotográficas) e p28 (homem de terno em 3D/cartoon + foguete flat) [ferrari_p26, ferrari_p28]. 
  - Fundo ilustrado em aquarela gerado por IA atrás da tarefa — EduCAPES-743 p12: árvores e crianças desbotadas, prancheta decorativa grande, a grade útil fica minúscula e o fundo compete com o traçado [educapes743_p12]. Sinais de IA/slop concretos: crianças de fundo sem rosto definido, prancheta com folhas ilegíveis (texto sem sentido), textura aquarela que vaza para a área de trabalho.
  - Moldura de borda preta tipo Word e título WordArt (ônibus) [usuario_onibus-escola].
  - Setas vermelhas idênticas em tamanho miniatura (Ferrari p28).
  - Fotos de peças eletrônicas de banco de imagens (TICON p19–p20: chave, transistor) sem tratamento — são cartas, não decoração; ok como foto de referência mas fora do padrão visual das outras páginas [VISTO miniaturas].
- **Sinais de arte ruim para checar** [PRÁTICA]: mãos com dedos extras/ausentes; rostos assimétricos; texto dentro da imagem que não é o rótulo previsto; mistura de contorno grosso e sem contorno; proporção cabeça/corpo variando entre páginas; sombras e degradês só em alguns elementos.
- **Personagens com função narrativa** [VISTO]: Manas usa a mesma garota-programadora no cabeçalho de cada atividade e "Personalidade Influente" (Ada Lovelace) em p14 [manasshot]; Giz&Clique usa o robô-azul como peça na grade e os personagens-criança nas cartas de movimento. Ferrari usa uma mulher negra adulta "te ajudando" (p18) e um homem de terno (p28) como balões de dica, estilos incompatíveis entre si.
- **Diversidade** [VISTO]: Giz&Clique — menino de pele escura com camiseta coral e menina de pele clara com tranças de coque; é o único conjunto que mostra isso sem tema forçado. Contexto brasileiro: escola, ônibus escolar, quadra, feira, instrumentos locais (ainda ausente em quase todos os materiais; usar IBGE/regionalismos, não bandeiras) [INFERIDO].
- **Robôs/mascotes que funcionam para orientação** [PRÁTICA + VISTO]: (a) robô visto de cima com nariz/seta e "olhos" na frente (nosso `robo()`); (b) robô de frente com seta na barriga — Giz&Clique usa um robozinho azul de frente na grade 5×5 e a orientação fica ambígua [usuario_giz-clique-folhas]; (c) carrinho/ônibus de lado (só quando só se move para a direita, como o ônibus); (d) criança como robô ("Dança do Robô"). Regra: se a orientação importa, o robô precisa ter frente inequívoca (nariz, farol, bico).

## 5. Cor, tinta e daltonismo

- **Paletas dominantes** [VISTO]: Giz&Clique: creme #FFF8EC de fundo, teal e coral como cores de marca, setas laranja/verde/roxo/amarelo; Manas: amarelo + roxo escuro; Pensar RN: azul + verde; Ferrari: azul elétrico + amarelo + vermelho (muito ruído); CS Unplugged: preto no branco. 
- **Fundo cheio vs branco** [VISTO]: capas e listagens podem ter fundo cheio; páginas de aluno que vão à impressora devem ter fundo BRANCO. Ferrari p9 e p13 usam gradiente azul atrás do conteúdo e reduzem contraste, Várzea p6 e EduCAPES p12 usam papel bege/ilustração. 
- **Versão "economiza tinta"**: Giz&Clique anuncia explicitamente "Traço para colorir: economiza tinta" [VISTO]. É um selo de venda. Nosso `body.pb` troca paleta para #444 e remove fundos tintados.

### Teste de daltonismo e contraste (script `tools/teste_daltonismo.py`, rodar `python3 -I tools/teste_daltonismo.py [css]`)
Método: simulação Machado 2009 (severidade 1,0), ΔE CIE76 < 20 = indistinguível; WCAG 2.x.

**Paleta atual (`base.css`) — resultados:**
- Pares de comando indistinguíveis: **protanopia: coral/verde (ΔE 12), azul/roxo (ΔE 7)**; **deuteranopia: azul/roxo (ΔE 16)**; **tritanopia: teal/verde (ΔE 4), teal/azul (ΔE 18)**. Visão normal: nenhum.
- Contraste de cor sobre branco: teal 3,29, coral 3,21, ambar **1,87**, azul 4,47, roxo 4,46, verde 3,11, suave 5,93, corte 4,83, grade 2,04, tinta 14,26.
- Reprovam texto normal (< 4,5): teal, coral, ambar, verde e (por décimo) azul/roxo. `.cab .num` branco sobre teal = 3,29 (aceitável só porque é 17 pt negrito = "texto grande" ≥ 3). `.rod .bncc` teal 8 pt sobre branco = 3,29 **reprova**; `.instr b` teal 13,5 pt semibold = 3,29 reprova. Ambar nunca pode ser texto nem contorno único (1,87).
- Texto tinta sobre variantes -t: 11,4–12,7, aprova com folga. Fundos -t contra branco: 1,13–1,25 (só decoração; nunca separam sozinhos).
- Cor cheia vs. -t (distinção fundo/forma) sob daltonismo: ΔE ≥ 33, ok.

**Ajustes de hex propostos (testados no script):**
| variável | atual | proposto | motivo |
|---|---|---|---|
| `--c-azul` | #3F73DC | **#2457C5** | contraste 6,47 sobre branco; mais escuro que roxo |
| `--c-roxo` | #8A63C9 | **#A98BE0** | mais claro que azul: separa por luminosidade (azul/roxo deixa de ser par ruim em protan/deuter) |
| `--c-verde` | #3AA564 | **#1F7A4D** | contraste 5,32; mais escuro que coral (coral/verde protan resolvido) |
| `--c-coral` | #EE6352 | **#E8553F** | contraste 3,62 (ok para gráfico/título grande) |
| `--c-teal` | #1F9E94 | **#0E8A80** para elementos de texto; usar `#0B6F68` (≈5,6:1) para texto pequeno | rodapé `.bncc` e `.instr b` |
| `--suave` | #5B6478 | **#4F5870** | 7,09 sobre branco |
| `--c-ambar` | #F4B223 | manter para preenchimento; **proibido como texto/linha fina**; usar contorno `--tinta` | 1,87 |

Resultado com a paleta proposta: protanopia e deuteranopia sem pares < 20; tritanopia ainda teal/verde (ΔE 8) e azul/verde (19), por isso **teal NÃO deve ser cor de comando** (só interface: início/cabeçalho) e verde/azul nunca aparecem lado a lado sem forma diferente. Regra geral já presente no projeto continua obrigatória: **cada comando tem forma/ícone próprios, a cor é redundante**.

## 6. Vitrine, capa e prévia de venda

- **O que vi** [VISTO usuario_giz-clique-*]: imagens de anúncio 1200×1200 px (saberdidatico-1) e 554×554 miniatura (gstatic-1). Fundo creme, etiqueta em pílula coral no topo ("CARTAS COLORIDAS", "FOLHAS DA CRIANÇA"), título em 2 linhas (1ª navy, 2ª teal), 2 páginas inclinadas sobrepostas, marca d'água "AMOSTRA" diagonal repetida sobre as páginas, faixa verde/coral inferior com a promessa ("Dança do Robô, siga a seta, tapete e muito mais" / "Traço para colorir: economiza tinta"), assinatura da marca embaixo (@giz.clique), confete de quadradinhos coloridos no canto. Duas imagens consecutivas do mesmo anúncio: **cartas** e **folhas da criança**.
- **Padrão recomendado** [PRÁTICA COMUM — não validei com anúncios de Elo7/Hotmart/TPT]: 6–9 imagens por anúncio, 1080×1080 ou 1200×1200 px quadrado (Elo7 aceita até 10; capa quadrada) — (1) capa com título + etapa + selo; (2) "o que inclui" (nº de páginas, nº de atividades, nº de cartas, plano de aula); (3–5) prévias de páginas inclinadas, 1 de cartas, 1 de folha da criança, 1 de plano do professor; (6) "como usar" (imprimir → recortar → jogar); (7) alinhamento BNCC com 3–4 códigos reais; (8) versão P&B/economiza tinta; (9) formato/entrega ("PDF A4, imprima em casa").
- **Credibilidade**: marca d'água só nas amostras (nunca no PDF vendido); códigos BNCC reais com ano; prévia de página legível; páginas reais (não mockup de IA); ao menos 1 foto de uso real (criança recortando) quando existir; lista exata do que vem.
- **Selos**: "BNCC" (só quando verificado por script), "Para imprimir", "A4", "Sem computador", "P&B incluído", "Plano de aula incluso".
- **Armadilha** [VISTO]: a vitrine de ônibus (WordArt + moldura Word) desqualifica; dê a mesma identidade visual de capa → miolo.

## 7. Checklist visual de aceitação (página a página)

1. Fundo da página de aluno é branco; sem textura/ilustração atrás da área de trabalho.
2. Título + número + etapa/BNCC visíveis em ≤ 2 s; instrução ≤ 2 linhas (≤ 8 palavras para 6–7 anos).
3. Fonte de criança com 'a'/'g' de um andar, ≥ tamanho da faixa (seção 3).
4. Área de trabalho ocupa ≥ 55% da página útil; célula/peça no tamanho mínimo da idade.
5. Cada peça recortável: contorno tracejado cinza, gutter ≥ 4 mm, margem de arte ≥ 3 mm.
6. Ícone de tesoura e faixa "recorte" presentes; linha de dobra distinta, se houver.
7. Peças numeradas/identificadas e contadas no cabeçalho ("12 peças").
8. Existe um lugar para colar/usar a peça (lacuna ou grade) com a mesma dimensão da peça.
9. Pelo menos uma peça "armadilha"/extra por atividade de colar quando faz sentido.
10. Cor nunca é a única informação (forma/ícone/rótulo).
11. Nenhum par de cores de comando falha na simulação de protano/deutero (script).
12. Texto normal ≥ 4,5:1; texto ≥ 18 pt/grande ≥ 3:1; ambar nunca é texto.
13. Versão P&B legível (sem preenchimento essencial) — conferir página em escala de cinza.
14. Um só estilo de ilustração (contorno, espessura, paleta) em todo o kit.
15. Nenhuma mão/rosto distorcido; nenhum texto dentro de imagem raster.
16. Personagens com orientação inequívoca quando a direção é conteúdo (robô com nariz).
17. Diversidade presente sem estereótipo (pele, gênero, cabelo, cadeira de rodas); contexto brasileiro.
18. Campo Nome/Data presente; espaço de escrita ≥ 8 mm de altura de linha (6–7 anos ≥ 12 mm).
19. Margens ≥ 10 mm da borda (impressoras domésticas); nada importante nos 5 mm externos.
20. Cada página tem objetivo BNCC real e verificável (rodapé com código) e gabarito no caderno do professor.
21. Plano de aula: objetivo observável, tempo, materiais, roteiro, avaliação, adaptação.
22. Rodapé com nome do produto/página; licença/crédito de fonte quando adaptado.
23. A página imprime em escala 100% e ocupa o A4 inteiro sem corte de conteúdo.

## 8. As 10 regras de ouro (priorizadas)

1. Fundo branco e área de trabalho grande: nada decorativo atrás da tarefa.
2. Cada peça de recorte tem destino claro (lacuna/grade) e tamanho adequado à idade.
3. Um único sistema visual (traço, cor, personagens) do capa ao plano de aula.
4. Cor é redundante: forma/ícone/rótulo sempre, e paleta testada para daltonismo.
5. Robô com frente inequívoca; direção é conteúdo.
6. Texto mínimo, fonte de alfabetização, tamanhos por faixa etária.
7. Linhas de corte padronizadas (tracejado, tesoura, gutter 4–5 mm, cantos arredondados).
8. Versão P&B/"economiza tinta" e versão sem recorte sempre incluídas.
9. Vitrine/capa com prévia real, marca d'água em amostra, selos verdadeiros e lista exata do que vem.
10. Código BNCC visível em cada página e gabarito conferido (solver) — sem atividade "enfeite".

## 9. Críticas ao sistema atual (`base.css` / `kitlib.py`)

**Pontos fortes** [VISTO código]: vetorial em mm, comando com forma própria, `body.pb`, Andika para criança, grade/robô/trilha/carta/tesoura prontos, `solid`/dashed, A4 com margens corretas.

**Problemas e lacunas:**
1. Paleta com 4 pares ruins para daltonismo e vários textos reprovados (seção 5). Prioridade alta, correção barata.
2. **Sem personagens/mascote**: só robô de cima. Falta uma "família" visual (robô de frente, 2–3 crianças diversas, mascote) para capa, dicas e narrativa. Referência do mercado (Manas, Giz&Clique) depende disso [VISTO].
3. **Cartas sem moldura**: `carta()` só tem borda tracejada/colorida simples; falta moldura dupla (corte cinza + moldura decorativa), cantinho de ID, marca de conjunto (estrela do Giz&Clique), verso/versão ilustrada ("Dança do Robô").
4. **Sem tabuleiro/tapete multi-página** (A3 em 4 A4) nem marcas de montagem.
5. **Sem layouts de página prontos** além de cabeçalho: faltam capa, "como usar", índice, plano de aula em tabela, página de gabarito, página de prévia de vendas (macros).
6. **Ícones**: só 8 objetos (estrela, casa, escola, flor, árvore, bateria, pedra, ônibus). Faltam objetos do cotidiano brasileiro para classificação/ordenação (escova, fruta, cadeira, mochila, feira), ícones de interface (mouse, teclado, tela), cidadania digital (cadeado, balão de chat, coração), binário (lâmpada on/off).
7. Sem `kit.pb` automático de contornos: `pb` só troca cores; falta modo "traço" que remove preenchimento das ilustrações.
8. Texto em SVG (`<text>`) depende da fonte; incluir fonte em SVG ou converter.
9. `.instr b` teal e `.rod .bncc` teal falham contraste.
10. Tamanho do número de página/rodapé 8 pt ok; mas `.carta .canto` 7 pt é abaixo do mínimo para impressão doméstica.

**Lista priorizada do que construir (com dimensões esboço):**
1. **Paleta nova + variáveis de texto** (`--c-*-ink` para texto), regra "ambar só preenchimento" — 1 h.
2. **Moldura de carta** 40×40 e 63×88 mm: borda de corte cinza raio 3 mm, moldura interna 2 mm decorativa, ID no canto, rótulo; versão P&B só contorno.
3. **Personagens**: robô de frente (corpo 60×70 unidades, olhos, antena, seta de peito) + 4 crianças diversas (altura 1:3, cabeça 1:4 do corpo, contorno 1 pt) + mascote; SVG único, tamanho exportável 20–80 mm.
4. **Conjunto de ícones** (24–40) no mesmo traço: objetos, interface, cidadania digital, binário.
5. **Tabuleiro/tapete**: módulo de 1 célula 90–100 mm para 4×A4, margens de sobreposição 5 mm, marcas de alinhamento em cruz.
6. **Macros de página**: capa (A4, título ≥ 48 pt), "como usar", índice, plano de aula tabular (cabeçalho BNCC, objetivo, tempo, roteiro 3 colunas), gabarito.
7. **Modelo de prévia de venda** (1080×1080 e 1200×1200): 8 slides com marca d'água "AMOSTRA" automática.
8. **Gerador de folha de peças** com contagem, gutter 4 mm, tesoura e verificação de que a arte fica ≥ 3 mm da linha.
9. **Teste de contraste/daltonismo no `qa_pdf`**: integrar `tools/teste_daltonismo.py` e checar tamanho mínimo de peça por idade.
10. Modo "traço para colorir" que remove fundos e deixa ilustração em contorno de 0,8 mm.

## Arquivos relacionados
- `research/visual/guia-visual-pesquisa.md` (este arquivo)
- `research/visual/amostras/*.png`
- `tools/visual_contact.py` (folhas de contato), `tools/teste_daltonismo.py` (daltonismo + WCAG)
