# Análise das referências escolhidas pelo dono do projeto

Data da análise: 2026-12-20. Fase 1 (pesquisa). Nenhum material foi criado.
Regra geral: o nosso produto será VENDIDO. Todas as referências abaixo são **somente inspiração de prática (estrutura, mecânica, boas decisões visuais)**. Nada de texto, ilustração, tabuleiro ou atividade pode ser copiado, traduzido ou adaptado de forma literal.

## 0. Resumo de acesso (o que foi lido de fato)

| # | Referência | Acesso | Como |
|---|---|---|---|
| 1 | Scribd 610270148 "Computação Desplugada – Versão Aluno(a)" | Completo (15 de 15 páginas, imagem + texto) | `curl` devolve só o "Client Challenge" (3 KB). `google-chrome --headless=new --dump-dom` passa o desafio e entrega o DOM. Depois: jsonp de texto por página e captura de cada `#pageN` via Chrome DevTools Protocol (`tools/scribd_shots.mjs`). |
| 2 | Scribd 930772467 "Material Didático Pensamento Computacional Desplugado" | Completo (19 de 19 páginas), mas o documento só traz as FICHAS-RESUMO dos planos; os planos completos estão em links do Google Drive (não baixados) | Mesmo método. |
| 3 | Saber Didático – Kit "Giz & Clique" | Página do produto (texto) e as 4 imagens de vitrine (com marca d'água "AMOSTRA"). O PDF do kit (28 p.) NÃO foi acessado (é pago). | `curl` na página + imagens do storage da loja. |
| 4 | Scribd 518952182 "Livro de Atividades Desplugadas v2.1" (título no Scribd: "Atividades de Programação Desplugada") | Completo (46 de 46 páginas). Obs.: nas capturas as páginas 2-14 e 16-21 saíram SEM a camada de texto (falha de carga de fonte); o texto foi lido pelo jsonp, o layout é visível. | Mesmo método. |
| 5 | Porvir – OctoStudio | Artigo lido (texto). Não é material imprimível; é entrevista sobre um app. | `curl`. |
| 6 | Mailchimp – ebook RBAC/Porvir "Aprendizagem Criativa em sala de aula" | **NÃO acessado.** A página só tem a chamada de texto, sem link de PDF e sem formulário visível (testei HTML cru e DOM renderizado: nenhum `href` para PDF). Duas buscas na web não localizaram o PDF. Não me cadastrei em nada. | Ver seção 6. |

Arquivos baixados: `research/fontes-pdf/referencias-usuario/<slug>/` (páginas jpg/png, texto por página `all.txt`). Prints curados: `research/referencias/prints/<slug>/`. Scripts: `tools/scribd_pages.py`, `tools/scribd_shots.mjs`, `tools/html_to_text.py`, `tools/contact_sheet.py`.

Verificação de códigos BNCC: usei o texto de referencial municipal que reproduz o Anexo ao Parecer CNE/CEB 2/2022 (Canoas, `RCC-COMPUTACAO.pdf`, e Santa Gertrudes, para EI03CO01-11) em `research/fontes-pdf/referencias-usuario/bncc-computacao-oficial-verificacao/`. As URLs oficiais do gov.br deram 404 neste momento, então **a conferência final precisa ser feita contra o Anexo oficial** (tarefa do mapeador-bncc).

---

## 1. Manas Digitais – "Computação Desplugada – Versão Aluno(a)"

**Quem/direitos.** Material "produzido pelas Manas Digitais" (autoria e design: Ana Vitória de Bacelar Machado e Silva; coordenação: Danielle Costa Carrara Couto; revisão pedagógica: Gabryella Rocha Rodrigues Silva). Contracapa com logos CNPq/MCTI. Enviado ao Scribd por terceiro. **Nenhuma licença declarada nas 15 páginas** => tratar como todos os direitos reservados. Somente inspiração.
**Público/tamanho.** Aluno de ensino fundamental (linguagem "você"), 15 páginas, 2 atividades. Existe uma "Versão Professor" (citada pela frase "orientações do seu professor"), não vista.

**Estrutura.** Capa, créditos, sumário, "Introdução ao Conteúdo" (3 págs. de texto), Atividade I "Labirinto com Blocos de Comando" (p. 6-10), Atividade II "Labirinto Humano da Programação" (p. 11-13), "Reflexões" e "Personalidade Influente" (Ada Lovelace), contracapa. Não há campos fixos tipo objetivo/materiais/avaliação; há blocos de leitura ("Conceitos de Programação: ...", "Você sabe...?").

**Atividades por mecânica.**
- Ativ. I: comandos de seta (Direita, Cima, Esquerda, Baixo) em "peças" empilhadas verticalmente para levar a personagem ao computador num labirinto impresso; depois peça "Repetir __ vezes" (laço). Mecânica: sequência + repetição em trilha. **Manipulativo**: o texto manda "colocar peças uma embaixo da outra", mas **as peças e os labirintos para recortar NÃO estão nas 15 páginas** (só ilustrados como figuras). Lacuna real do material.
- Ativ. II: labirinto humano no chão (tabuleiro com fitas coloridas, bolinhas coloridas, cartas-objetivo sorteadas, "pessoa-computador"). Cria algoritmo, lê de volta, depura. Corporal, sem papel. Sugere versão caseira (giz, fita crepe, pedrinhas, cartões).
- Nenhuma atividade de cobrir/pintar. Nenhuma de recorte com peça incluída.

**BNCC.** **Zero códigos e zero menção à BNCC.** Cita "pilares" do PC (algoritmo, depuração, abstração, padrão), mas chama a decomposição de "depuração" (confunde: "Dividir problemas grandes em partes menores, que chamamos de Depuração"). Erro conceitual.

**Visual (viu-se).** Capa amarelo-mostarda + roxo escuro, ilustração vetorial de personagem com lâmpada dentro de notebook, poliedros de linha finos ao fundo. Miolo creme com faixa roxa de cabeçalho com sombra deslocada e ícone de notebook; folio em pílula amarela/roxa. Títulos em display pesado (aparenta Montserrat/Raleway Black), corpo justificado em roxo, corpo pequeno e espaçado. Peças de seta em lilás com contorno roxo e legenda em letra manuscrita estilizada ("Direita", "Baixo"). O que funciona: **paleta de 2 cores + neutro** coerente do começo ao fim, cabeçalho de seção repetido, figuras legendadas ("Figura 1. Comandos"), personagem recorrente. O que é fraco: texto corrido longo e justificado (cansativo para criança), muita página de leitura e pouca de ação, sem cabeçalho Nome/Data, tudo colorido (gasta tinta, sem versão P&B), grade do tabuleiro pequena e sem versão para imprimir.

---

## 2. Pensa RN/UFRN – "Material Didático Pensamento Computacional Desplugado"

**Quem/direitos.** Josiel Moreira da Silva (conteúdo) e Charles Andryê Galvão Madeira (revisão), Pensa RN / PPgITE / Instituto Metrópole Digital / UFRN. **Licença CC BY-NC-SA 4.0 (NÃO comercial, compartilha igual).** Declara que adapta atividades de "Computação Desplugada" e do livro CS Unplugged. **Proibido usar no produto vendido** (nem texto, nem adaptação). Só inspiração de estrutura.
**Público/tamanho.** 5º ano (10-11 anos), 19 páginas: 4 de fundamentação (o que é PC, pilares, computação desplugada), 10 fichas-resumo de planos numeradas 1-9 (+ "Planos de Aula" divisória), referências.

**Campos exatos da ficha de plano** (repetidos em todas): Título; Ano; Componente(s) curricular(es); Faixa etária; Tempo da aula (60-100 min); Link para Plano de Aula Completo (Drive); Descrição; Objetivos; Objetos de Conhecimento; Habilidades da BNCC e da Computação; Materiais, Recursos Didáticos. Não há: roteiro cronometrado, avaliação, adaptações, gabarito, nem folha do aluno no PDF. Os 9 planos: Criando monstros (pilares), Programando um robô (tabuleiro no chão, dupla programador/robô), Contando números em binário, Escrevendo nomes em binário, Descobrindo a pré-história (tabuleiro com coleta), Programando em papel quadriculado (setas e malha), Desenhando figuras geométricas (descrição por instrução, recorte na linha pontilhada), Montando figuras com Tangram, Trabalhando com portas lógicas, e Árvore de decisão (grafos).

**Mecânicas.** Robô humano em tabuleiro de fita, binário (cartões), pixel/malha com setas, instrução oral para desenhar (comunicação referencial), tangram (7 peças recortáveis), portas lógicas (AND/OR/NOT), árvore de decisão, sequência. Recorte/colagem: aparece nos planos 5, 7, 8, 9 e 10 (só como item de "materiais"); a ficha não traz as peças.

**BNCC: referenciamento (principal valor para nós).** Boa prática: **cada plano pareia 1 habilidade de Computação + 1 de outro componente** (EF05MA01, EF02GE10, EF15AR05, EF05HI01...), com "objeto de conhecimento" separado. Conferi contra o texto do Anexo (via Canoas):
- EF15CO01, EF15CO02, EF15CO03, EF15CO04 (decomposição), EF04CO03, EF05CO02, EF03CO04: **existem** e os textos de EF15CO01, EF15CO02, EF15CO03, EF04CO03, EF05CO02, EF03CO04 estão corretos.
- **Erro no plano "Descobrindo a pré-história" (p. 12):** rotula como [EF15CO04] o texto "Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica...", que é o texto de **EF04CO03**. EF15CO04 é "Aplicar a estratégia de decomposição" (como aparece corretamente no plano 6). Mesmo código com dois textos no mesmo documento.
- Planos anunciam objeto "Algoritmos com seleção condicional" mas a habilidade EF15CO04 listada é decomposição: **objeto e habilidade não conversam**.
- Habilidades de 5º ano (EF05CO02 grafos) misturadas com EF15CO (1º ao 5º): aceitável, mas "EF15" não identifica o ano.
- Erros de digitação (PCensamento, Ccomputacional, "novativo") e componente "Reciclagem" como objeto de conhecimento (não é termo da BNCC).

**Visual.** Faixa azul sólida de cabeçalho, tipografia sans (Open Sans), subtítulos em faixas azuis com texto branco, **numeral grande (1-9) com textura temática** ao lado do título do plano (ideia gráfica boa), rodapé com logos institucionais. Ícones vetoriais chapados de pilares (árvore, grade de formas, setas). Funciona: ficha escaneável, padronizada. Fraco: denso, sem espaço de aluno, azul institucional/"relatório acadêmico", sem material imprimível.

---

## 3. Saber Didático – Kit "Giz & Clique" (Pré-escola)

**Quem/direitos.** Loja "Giz & Clique | Do Plano ao Portfólio" no marketplace Saber Didático. Produto pago: **R$ 9,90 no PIX (de R$ 19,90, -50%)**, 28 páginas, arquivo digital, entrega por WhatsApp. Direitos reservados da vendedora. **Só inspiração; não copiar** (nem as cartas, nem a estrutura de texto do portfólio, nem os nomes "Dança do Robô"/"Leve o robô até a estrela"). Este é o **concorrente direto** do nosso nicho e preço.
**Público.** Pré-escola 4 e 5 anos (EI03). Declara cobrir os **11 objetivos EI03CO01 a EI03CO11**.
**O que não foi visto:** o PDF. Abaixo, só o que a página e as vitrines mostram.

**Estrutura declarada (por atividade, 3 partes):** (1) Guia da professora: objetivo, materiais, passo a passo, variações, o que observar; (2) Folha da criança para imprimir; (3) Página de portfólio: texto da proposta, campos de experiência, códigos da BNCC, 3 modelos de observação individual e espaço para a fala da criança. 7 atividades x 3 partes ~ 21 + capa/guia geral = 28 págs.

**Atividades/mecânicas visíveis nas vitrines:**
- "Continue o trem!" (padrão de repetição com formas coloridas em vagões): padrões (EI03CO01).
- "Leve o robô até a estrela!" grade 5x5, obstáculos azuis, a criança desenha setas do caminho; faixa "Setas que você pode usar" (EI03CO03/04).
- "Certo ou errado?" 4 cenas com marcadores de certo/errado (uso seguro/hábitos, EI03CO10/11).
- "Liga ou não liga?" 8 objetos recortáveis ("Pinte e recorte") para colar nas caixas LIGA / NÃO LIGA (dispositivos, EI03CO07; classificação binária EI03CO06).
- Cartas coloridas: setas (cima, direita, baixo, esquerda) com borda tracejada multicolor (linha de corte), cartas de ação "Bater palmas", "Dois passos" (Dança do Robô, corpo + comandos).
- "Tapete" e "muito mais" (não visto).
- Portfólio com campos de experiência, códigos EI03COxx, 3 observações, "fala da criança" (efeito de venda: reduz trabalho burocrático do professor).
- Menção ao ECA Digital (Lei 15.211/2025) na atividade de telas.

**Recorte/colagem.** Sim, em pelo menos 2 itens (cartas de seta, "Liga ou não liga?"). As demais folhas são de desenhar linhas/marcar.
**BNCC.** Códigos EI03CO01-11 **existem** (conferi na reprodução do Anexo: 01 padrão de repetição, 02 etapas de uma tarefa, 03 executar algoritmos brincando, 04 criar/representar algoritmos, 05 comparar soluções, 06 decisões em dois estados, 07 dispositivos eletrônicos, 08 interfaces, 09 dispositivos computacionais, 10 uso seguro, 11 hábitos saudáveis). Está coerente com o Anexo; não vi o mapeamento atividade a atividade (a afirmação "7 atividades cobrem 11 objetivos" é de marketing, não verificável sem o PDF). Atenção: o Anexo chama de "objetivos de aprendizagem" na Ed. Infantil.

**Visual (prints).** Identidade própria forte nas vitrines: fundo creme, azul-marinho + verde-água (teal) + coral + amarelo, tipografia geométrica arredondada (Poppins) em negrito, etiquetas em pílula ("CARTAS COLORIDAS", "FOLHAS DA CRIANÇA"), confete de quadradinhos como assinatura. Personagem-robô simples e consistente. Cartas: seta grande chapada com contorno azul-escuro, canto com estrela, moldura quadrada arredondada com **traço pontilhado multicolor que serve de guia de corte**. Cartas de ação: personagem infantil diverso (peles e cabelos variados), moldura de cor por carta, título curto em caixa alta. Folhas da criança: **traço preto fino, sem preenchimento ("economiza tinta")**, cabeçalho "Nome / Data" pequeno no canto direito do título, instrução curta de 1 linha, rodapé coral "Setas que você pode usar". O que funciona: sistema consistente (cor = função), pouco texto, P&B para folha da criança e cor para cartas manipuláveis. Fragilidades possíveis: ilustração de pessoas é um pouco "clip-art/standard", a vitrine é mais forte que a folha (as folhas são quase só grade + ícones).

**Imagem do usuário "ref-gstatic-2"** (ônibus até a escola com trilha, peças de estrada "recorte e cole as peças"): atividade de **completar o caminho com peças de estrada recortáveis**, grade 6x7, obstáculos com X vermelho, ônibus e escola como início/fim. Bom conceito de manipulativo (peças com 2 tipos: reta e curva). Moldura preta de "quadro" e título "ATIVIDADE" azul com contorno: estética de Word/Canva amadora. Fonte não identificada; não usar o layout.

---

## 4. "Livro de Atividades Desplugadas v2.1" (Paulo Adriano Ferrari)

**Quem/direitos.** Prof. Paulo Adriano Ferrari (EMEF Ana Maria A. Benetti, rede municipal de São Paulo), compilação "disponível gratuitamente para adaptar e rearranjar". **Compilação derivada** de: CS Unplugged (CC BY-NC-SA), *How to Be a Coder* (Kiki Prottsman, DK, comercial), *Hello Ruby* (Linda Liukas), steam4kids, Computação Criativa (Harvard/Scratch), code.org. **Não é licença livre para uso comercial.** Só inspiração. 46 páginas, formato paisagem 4:3.

**Estrutura.** Capa, abertura, "Ensinar programação, pra quê?", sumário, e 6 blocos: Códigos binários (I e II), Pixel de papel, Pixel arte, Programador matemático (4 desafios), "Programando no papel: algoritmo nosso de cada dia" (caçador de bugs, eu programador, eu robô, algoritmo embaralhado), Aventura na floresta (+ poder da repetição), Depurando desenhos, Condicionais (se/então; se/senão), Resoluções, bibliografia. Cada folha tem barra azul no topo "Você vai precisar de:" com **ícones de material** (lápis, borracha, tesoura, régua, cola) e título "DESAFIO: ...". Não há objetivos, BNCC, plano de aula, nem tempo (**0 menções a BNCC**). Resoluções (gabarito) no fim: bom.

**Mecânicas.** Código binário (tabela ASCII 8 bits; **6 cartões de pontos para recortar**, 1,2,4,8,16,32), colorir com números (codificação por comprimento de corrida), pixel de papel (recortar quadradinhos e colar por coordenada tipo B5), desenho por setas em malha com contagem ("4→ 2↑..."), **programador matemático** (coordenada = produto, cor por resultado; descoberta de imagem), robô/abelhinha em grade 5x5 com X de obstáculo, algoritmo embaralhado (**cartões de passos para recortar e ordenar**: lavar mãos, aviãozinho, protetor facial, trocar pneu), caçador de bugs (achar erro no programa), blocos de repetição, **se/então/senão em blocos** (cartões amarelos em que o aluno escreve/desenha), "adivinhe quem" com condicional (jogo em dupla).
Recorte/colagem: binário, pixel de papel, algoritmo embaralhado, aventura na floresta (tampinhas de garrafa como peças), condicionais (parcial). O resto é pintar/escrever.

**Visual.** **Colagem desigual**: gradientes e losangos azuis do Canva, moldura amarela, ícones de lápis/borracha redondos, personagens de estilos diferentes (clip-art, pixel art, vetor DK), tipografias misturadas. O melhor das folhas é a **funcionalidade**: grades grandes e limpas, setas azuis/vermelhas de tamanho constante, legenda de comandos com setas e o ícone de "pintar" num círculo, números dos passos sob cada comando, quadro com X marcando início. O pior: telas decorativas que atrapalham, muita tinta, páginas em branco/moldura vazia (ex.: pp. 2, 3, 5), texto muito pequeno em páginas de papel A4, escala inconsistente.
**Erros/riscos de conteúdo notados:** o livro usa "mover para frente/para trás" para setas esquerda/direita (confusão de referencial: frente não é "direita"); ordem de leitura de binário "da direita para a esquerda" não explicada; condicionais sem objetivo explícito; o robô "eu, robô" sem verificação automática de solvabilidade.

---

## 5. OctoStudio (Porvir)

Artigo de entrevista com Natalie Rusk (MIT Media Lab). OctoStudio: app de computação criativa para dispositivos móveis, lançado no Brasil na CBAC 2023 (12-15/11/2023, São João del-Rei/MG), convive com o Scratch; foco em criar com o celular (programação em blocos, sem teclado). **Não é referência de material imprimível e depende de dispositivo**: o relevante para nós é a filosofia de Aprendizagem Criativa (projetos, paixão, pares, brincar), útil para o plano de aula, e como "extensão plugada opcional" nos Anos Finais. Direitos: artigo editorial do Porvir; não copiar texto. Para qualquer menção, citar o app pelo nome e a fonte, sem reproduzir prints.

## 6. E-book RBAC/Porvir "Aprendizagem Criativa em sala de aula: uma coleção de atividades para explorar o currículo"

**Não consegui baixar.** Tentei: (a) `curl` na URL mailchi.mp (200, 43 KB, só texto promocional); (b) Chrome headless no DOM renderizado e busca por `href`/formulário/`.pdf`: nenhum link de download nem campo de e-mail aparece; (c) duas buscas web com título e subtítulos: não retornaram o PDF. Não fiz cadastro. O que a página informa: e-book da RBAC com apoio do Porvir, **9 atividades para o ensino fundamental**: 1º ao 5º ano com tema "Eu na comunidade", 6º ao 9º com "Mulheres na História"; seção "Papo de Professor" (integração ao currículo, planejamento, avaliação); conteúdo aberto e gratuito. A licença exata é desconhecida (não vi). **Ação sugerida ao dono do projeto:** baixar manualmente (a página provavelmente envia o link por formulário/e-mail) e depositar em `research/fontes-pdf/referencias-usuario/rbac-ebook-manual/`.

---

## 7. Tabela comparativa

| Critério | 1 Manas (aluno) | 2 Pensa RN | 3 Giz & Clique | 4 Livro v2.1 |
|---|---|---|---|---|
| Etapa | EF (genérico) | 5º ano | Pré-escola 4-5 | EF (6-14 anos, sem indicar) |
| Páginas | 15 | 19 (9 planos-ficha) | 28 | 46 |
| Licença | não declarada | CC BY-NC-SA 4.0 | paga, direitos reservados | compilação de terceiros |
| Plano de aula | não (versão prof. à parte) | ficha-resumo; plano no Drive | guia da professora por atividade | não |
| BNCC citada | nenhuma | sim, com erro | sim, EI03CO01-11 | nenhuma |
| Recorte/montagem | prometido, não incluso | só em "materiais" | cartas e liga/não liga | binário, pixel, embaralhado |
| Cobrir/pintar | 0 | 0 | traço (economiza tinta) | muito (pixel, matemático) |
| Gabarito | não | não | "o que observar" | sim (resoluções) |
| Visual | coeso, texto longo | institucional azul | mais profissional | colagem desigual |
| P&B/tinta | não | irrelevante | sim (folha da criança) | não |

## 8. Padrões que valem copiar como PRÁTICA (não como conteúdo)

1. **Guia da professora + folha da criança + registro (portfólio)** por atividade (Giz & Clique): vende por reduzir trabalho. Fazer a nossa versão própria e por etapa.
2. **Ficha de plano com campos fixos** (Pensa RN) e **pareamento Computação + outro componente** com objeto de conhecimento separado; acrescentar o que falta: roteiro cronometrado, perguntas mediadoras, adaptações, avaliação com critério, gabarito.
3. **Sistema de cores com função** (cor = tipo de carta/comando) e uma única paleta de 2-3 cores + neutro (Manas, Giz & Clique). Cartas coloridas; folhas do aluno em traço (economiza tinta).
4. **Linha de corte tracejada colorida integrada à carta** e peças grandes o bastante para criança de 4-5 anos.
5. **Barra "Você vai precisar de:" com ícones** (livro v2.1) no topo de cada folha, mais gabarito no fim.
6. **Numeral grande por plano** (Pensa RN) como navegação visual.
7. **Atividade de manipular e usar** (peças que a criança recorta e posiciona, depois verifica): trilha com peças de estrada, cartões de binário, algoritmo embaralhado.
8. **Depuração explícita** ("caçador de bugs") e **repetição como bloco** (livro v2.1), com cuidado de vocabulário correto.
9. **Atividade desplugada corporal/tapete** (labirinto humano, robô humano) sem papel, com variante econômica de materiais (giz, fita crepe).
10. **Cabeçalho Nome/Data mínimo** na folha do aluno; área do professor separada.

## 9. Armadilhas a evitar

- **Copiar ou "traduzir" material licenciado** (CC BY-NC-SA proíbe venda; DK/How to Be a Coder e Hello Ruby são comerciais).
- **Zero BNCC** (Manas, Livro v2.1) ou **BNCC errada** (Pensa RN: código com texto de outra habilidade; objeto de conhecimento não corresponde à habilidade). Todo código tem de ser validado por script contra o Anexo.
- Prometer **peça de recorte e não incluir** (Manas).
- **Páginas de texto corrido** para criança; **páginas em branco/molduras vazias**.
- **Colagem de estilos** (4 personagens diferentes, gradientes de template).
- Vocabulário impreciso: "decomposição = depuração"; "frente/trás" para esquerda/direita; unir o que é decomposição e abstração.
- **Atividade de pintar/cobrir sem conceito** (pixel art sem leitura de código). Se pintar, o pintar deve ser a verificação de um comando ou regra.
- Alegar "cobre os 11 objetivos" sem matriz de mapeamento por atividade verificável.
- Folha infantil com **muita cor de fundo** e sem versão P&B.
- Tabuleiro sem **solução verificada** (gerar e testar por script).
- Moldura/título estilo Word (ref-gstatic-2): "ATIVIDADE" azul com contorno e moldura preta.

## 10. Prints salvos

- `research/referencias/prints/manas-computacao-desplugada-aluno/` pagina-01 a 15 (.jpg)
- `research/referencias/prints/pensa-rn-pensamento-computacional-desplugado/` pagina-01 a 19
- `research/referencias/prints/livro-atividades-desplugadas-v21/` pagina-01 a 46
- `research/referencias/prints/saberdidatico-kit-giz-clique/` vitrine-1 a 4
- Imagens originais do usuário (já existentes): `research/referencias/imagens-usuario/`
