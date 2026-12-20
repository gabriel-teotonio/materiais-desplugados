# Base pedagógica: progressão, design de atividade, plano de aula, avaliação, cidadania digital e acessibilidade

Pesquisa da fase 1 (somente pesquisa; nenhum material ou skill foi criado). Data da pesquisa: 2026-12-19.
Escopo: robótica desplugada / pensamento computacional / BNCC Computação para Pré-escola (4-5 anos), Anos Iniciais (1º-5º) e Anos Finais (6º-9º). Códigos BNCC, mercado e licenças ficam com outros agentes; aqui só aparecem referências a códigos quando a própria fonte os cita.

## Como ler as marcas de confiança

| Marca | Significado |
|---|---|
| `[R#]` | Afirmação apoiada em fonte que EU ABRI (texto lido, total ou parcialmente). O número remete à lista de referências no fim. |
| `[B#]` | Fonte localizada só por resultado de busca/resumo; texto NÃO aberto por mim. Tratar como pista, conferir antes de citar. |
| `[SÍNTESE]` | Inferência minha combinando fontes abertas. Não é achado de pesquisa; é hipótese de trabalho defensável. |
| `[PRÁTICA COMUM, sem fonte]` | Convenção de sala de aula/autoria que não encontrei documentada. Tratar como valor inicial a calibrar com professores e crianças. |
| `[NÃO VERIFICADO]` | Veio de memória ou de resumo não confirmado. Não citar sem checar. |

Aviso de lacuna principal: a tese de Brackmann (2017, UFRGS/LUME) NÃO foi aberta (repositório fora do ar, HTTP 502 em várias tentativas). Usei os dois artigos que a replicam e resumem (R1, R2). O Currículo de Referência CIEB (2018) também NÃO foi aberto (503); o que digo sobre ele vem de R1.

---

## 0. Dez regras operacionais extraídas da evidência (para o skill)

1. **Toda atividade nasce de um conceito-alvo + um comportamento observável**, não de um tema ou personagem. O guia da CAS é explícito: o foco é o processo de pensamento, "não a produção de artefatos" [R7]; os materiais do CS Unplugged marcam, ao fim de cada aula, onde cada habilidade de PC apareceu para o professor observar [B-CSU, resumo de página; não confirmado em profundidade].
2. **Toda atividade tem uma meta/desafio concreto para a criança** ("chegue ao tesouro", "faça o robô dançar a música"). Em 16 turmas de pré-escola com KIBO, os professores relataram que, sem objetivo específico, as crianças "só juntam os blocos sem sequência lógica" [R3, seção 5-6].
3. **Corpo primeiro, mesmo em idade mais alta.** Em turmas de 5º/6º ano (média 11,4 anos), mais da metade teve grande dificuldade com a perspectiva da seta ("virar à direita da seta"); o que resolveu foi levantar e caminhar/girar seguindo os comandos escritos [R1, seção 4.1].
4. **Peças recortáveis e jogos de decisão engajam mais que fichas de ligar/colorir.** Atividade mais motivadora no estudo brasileiro: "Autômatos da Mônica" (cortar, colar, criar estratégia, com mais de uma resposta correta e comparação entre colegas) [R1, 4.1].
5. **Dose importa e o efeito é modesto: planeje sequências, não aulas soltas.** Replicação no Brasil: 10 aulas de 1 h em 5 semanas (~2 h/semana, ~2 atividades por sessão), ganho de +17,0% no grupo de intervenção (9,50 -> 11,12 de 28; p=0,002) contra +2,9% no controle (p=0,72); os próprios autores chamam de "pequena variação" [R1].
6. **Desplugado não é currículo completo.** Em estudo com 9º ano (Malta) não havia atividade desplugada adequada para portas lógicas e dispositivos de entrada/saída, e a conclusão foi que a abordagem "não é suficiente como pedagogia isolada" [R11]. Toda sequência precisa de ponte para o conceito formal/programação quando a escola tiver recurso.
7. **Educação Infantil: sem tela como regra.** Resolução CNE/CEB 2/2025, art. 10: uso de telas por estudantes na EI, "mesmo para fins pedagógicos", não é recomendado como regra, só em caráter "absolutamente excepcional"; art. 32 §1º III: o currículo da EI "deverá incluir a computação desplugada" [R14].
8. **Anos iniciais: PC a serviço de lógica/matemática, respeitando a alfabetização** (art. 33 da mesma Resolução) [R14]. Isto autoriza, e exige, pouco texto e muita representação visual/manipulável.
9. **Concreto não é automaticamente superior ao virtual.** Experimento com 48 crianças (9-10 anos): manipulável físico vs. virtual (AR) em "concreteness fading" não teve diferença significativa [R12]. A escolha pelo desplugado se justifica por política (R14), acesso e custo [R1], não por superioridade cognitiva provada. Não prometer isso na copy do produto.
10. **Teste com crianças reais antes de publicar.** Todos os estudos abertos relatam ajustes após o uso (scanner do KIBO, perspectiva da seta, atividade "infantil" demais para mais velhos) [R1, R3].

---

## 1. Pilares e conceitos do pensamento computacional

### 1.1 Quais "listas" existem (e qual usar)

| Fonte | Conjunto | Observação |
|---|---|---|
| Brackmann (2017), adotado no CIEB (2018) segundo R1 | 4 pilares: Decomposição, Reconhecimento de Padrões, Abstração, Algoritmos | É a lista brasileira mais conhecida; vem de Code.org/BBC Learning/Liukas/Grover & Pea [R1] |
| CAS, Csizmadia et al. (2015) | Pensamento algorítmico, Decomposição, Generalização (padrões), Abstração, Avaliação; com Raciocínio lógico como base | CC BY-NC-SA; lista comportamentos observáveis por conceito [R7] |
| Raspberry Pi Foundation (2020) | Decomposição, Algoritmos, Padrões e generalização, Abstração, Avaliação, Dados; lógica sustenta tudo | Objetivos de aprendizagem por tema, sem faixa etária [R8] |
| Bers (2018): "7 ideias poderosas" para crianças pequenas | Algoritmos, Modularidade, Estruturas de controle, Representação, Hardware/software, Processo de design, Depuração | Pensada para 4-7 anos [R4, R5] |
| CSTA (2017) | 5 conceitos: Sistemas computacionais, Redes e Internet, Dados e análise, Algoritmos e programação, Impactos da computação | Padrões por faixa: 1A (5-7 anos), 1B (8-11), 2 (11-14), 3A (14-16) [R6] |
| Barr & Stephenson (2011), citado por R5 | 9 subdomínios: coleta, análise e representação de dados, decomposição, abstração, algoritmos/procedimentos, automação, paralelização, simulação | Origem de "paralelismo" e "simulação" na lista pedida [R5, citação indireta] |

**Recomendação [SÍNTESE]:** usar internamente os 12 conceitos abaixo (pedidos), mapeados para (a) os 4 pilares de Brackmann, que professores brasileiros reconhecem, e (b) o eixo "Pensamento Computacional" da BNCC Computação; manter "Mundo Digital" e "Cultura Digital" como eixos separados (seção 6).

### 1.2 Tabela de conceitos: definição, idade, evidência observável

Leitura das colunas de idade: são **sínteses** ancoradas nas fontes indicadas em cada linha. Quando a fonte cobre só uma faixa, as outras vêm marcadas. Faixas CSTA: 1A = 5-7 anos (K-2), 1B = 8-11 (3º-5º dos EUA), 2 = 11-14 [R6]. No Brasil: pré 4-5; 1º-2º ≈ 6-7; 3º-5º ≈ 8-10/11; 6º-9º ≈ 11-14.

| Conceito | Definição curta | 4-5 anos | 6-8 anos | 9-11 anos | 12-14 anos | Evidência observável (o que a criança FAZ) |
|---|---|---|---|---|---|---|
| **Decomposição** | Quebrar tarefa/problema/objeto em partes menores [R7, R8] | Ordena as etapas de uma rotina ("hora de dormir") com cartões; encena e diz "o que vem antes/depois" [R13 premissa 4 e exemplos; R10] | Lista os passos de uma tarefa simples (ex.: plantar uma árvore) e quebra um desenho em formas [R1 ativ. "Decomposição"; R6 1A-AP-11] | Divide um problema em subproblemas e distribui entre colegas [R6 1B-AP-11, 1B-AP-16] | Subproblemas reaproveitáveis e plano de equipe com prazos [R6 2-AP-13, 2-AP-18] | Aponta e nomeia as partes; resolve uma parte sem refazer o todo; reorganiza o plano quando uma parte falha |
| **Reconhecimento de padrões / generalização** | Achar repetições e semelhanças; adaptar solução a uma classe de problemas [R7, R8] | Continua padrão de cor/forma/som/movimento; diz "o que repete" [R13 premissa 1; R10: todas as crianças continuaram sequências com blocos "sem dificuldades", n=22, estudo qualitativo] | Percebe repetição num percurso e a agrupa ("3x ↑") [R1 "Mapa da Mônica" usou multiplicadores com 5º/6º; para 6-8 anos é [SÍNTESE] via R6 1A-AP-10] | Reusa uma solução em problema parecido; cria regra geral ("a cada N...") [R8 obj. patterns a-e] | Generaliza com variáveis/parâmetros [R6 2-AP-14] | Diz "isso é igual àquilo porque..."; transfere solução a um caso novo |
| **Abstração** | Focar no essencial, ignorar detalhe; escolher representação [R7, R8] | Usa figura/objeto como símbolo (ex.: bloco = "casa"); sabe que o robô de papel "faz de conta" [R4 "representação"; faixa etária [PRÁTICA COMUM, sem fonte]] | Usa setas/ícones para ações; representa dados por símbolos ou números [R6 1A-AP-09] | Descreve uma forma ou rota só com comandos permitidos (ex.: "Tetris 1") [R1] | Constrói modelo/notação própria; fluxogramas/pseudocódigo [R6 2-AP-10] | Explica o que deixou de fora e por quê; troca de representação mantendo o resultado |
| **Algoritmos e sequência** | Passos precisos, em ordem, executáveis por um agente [R7] | Ordem de 2-4 ações; executa com o corpo ("primeiro, depois, por último") [R13; R3: já aos 3 anos "ordem" é viável] | Cria e segue algoritmos para tarefas do cotidiano [R6 1A-AP-08] | Compara e refina algoritmos para a mesma tarefa [R6 1B-AP-08] | Fluxogramas e pseudocódigo para problemas complexos [R6 2-AP-10] | Outro colega executa seu algoritmo e chega ao resultado esperado; sem ambiguidade |
| **Repetição (laços)** | Repetir grupo de instruções [R8 2.j] | Percebe repetição em música/rotina/padrão [R13]. "Repita N vezes" só concreto e só >4 anos (KIBO) [R3] | Laços simples [R6 1A-AP-10] | Laços dentro de programas com eventos/condicionais [R6 1B-AP-10] | Laços aninhados [R6 2-AP-12] | Troca "↑↑↑↑↑" por "5x ↑"; explica quantas vezes e por quê |
| **Condicionais** | Escolher entre instruções conforme condição [R8 2.i] | Só aos 5 anos, só como causa-e-efeito com gatilho concreto (ex.: "espere a palma") [R3: condicional só para 5 anos] | "Se... então" falado/encenado com cartas, sem notação formal [SÍNTESE: CSTA 1A não lista condicionais] | Programas com condicionais [R6 1B-AP-10] | Condicionais compostas [R6 2-AP-12] | Diz "se chover, guarda-chuva; senão, boné"; escolhe o ramo certo ao executar |
| **Eventos** | "Quando X acontece, faça Y" [R6 1B-AP-10 inclui eventos] | Reage a um gatilho (palma, cor) [R3 sensor de som] | Cartas "quando... então" em brincadeira [PRÁTICA COMUM, sem fonte] | Eventos em programas [R6 1B-AP-10] | Eventos + estados [PRÁTICA COMUM, sem fonte] | Identifica gatilho e resposta; prevê o que acontece "quando" |
| **Paralelismo** | Instruções executadas ao mesmo tempo por agentes diferentes [R8 2.m; R7] | Duas crianças fazem ações simultâneas em roda, sem nome técnico [PRÁTICA COMUM, sem fonte] | Duas equipes/dois robôs de papel [PRÁTICA COMUM, sem fonte] | Coordena dois "processos" (ex.: duas receitas) [PRÁTICA COMUM, sem fonte] | Sincronização/espera simples [PRÁTICA COMUM, sem fonte] | Explica por que ações simultâneas precisam de combinação (quem espera quem) |
| **Depuração** | Identificar e corrigir erro por teste/rastreio [R7, R6] | Percebe que "não deu certo", aponta onde e tenta de novo [R3: depuração faz parte do currículo KIBO] | Acha e corrige erro em sequência/laço simples [R6 1A-AP-14] | Testa e depura algoritmo até funcionar como planejado [R6 1B-AP-15] | Testes sistemáticos com vários casos [R6 2-AP-17] | Diz "o erro está no passo 4 porque..."; executa passo a passo (rastreio) [R8 Eval. h] |
| **Lógica booleana** | E/OU/NÃO e valor verdadeiro/falso [R8 2.p-s] | Não formal: classifica por critério (forma, cor, tamanho) formando conjuntos [R13 premissa 1] | Classifica por 2 atributos ("é azul E é redondo") [SÍNTESE] | "E/OU/NÃO" em condições [PRÁTICA COMUM, sem fonte] | Tabelas-verdade, portas lógicas [R8] (atenção: R11 não achou atividade desplugada adequada para portas lógicas) | Justifica por que um item entra/não entra em um conjunto |
| **Dados e representação** | Armazenar, organizar, codificar, visualizar informação [R6 1A-DA, 1B-DA, 2-DA] | Reúne e organiza objetos por critério; pictograma de objetos [R13] | Coleta e apresenta o mesmo dado em formatos visuais; acha padrões em gráficos [R6 1A-DA-06/07] | Organiza e apresenta dados para sustentar uma afirmação [R6 1B-DA-06/07] | Codifica dados em vários esquemas (ex.: binário) [R6 2-DA-07] | Muda a representação sem perder a informação; lê um gráfico e prevê |
| **Simulação / modelagem** | Modelar comportamento de um sistema e prever [R8 Abstração: modelagem] | Faz de conta que é o robô; "o robô só obedece o que está escrito" [R4 hardware/software; R5 cita Mioduser & Levy: explicação "mecânica" em vez de "mágica" indica nível maior] | Simula o algoritmo com peças e prevê o resultado [R8 Pred. f-g; faixa [SÍNTESE]] | Modela redes/hardware-software com objetos [R6 1B-NI-04, 1B-CS-02] | Refina modelos com dados [R6 2-DA-09] | Prevê antes de executar e confere; explica a diferença entre previsão e resultado |

**Observação sobre "Estruturas de controle" de Bers:** agrupa padrões, repetição e causa-e-efeito [R5 tabela 1]; é boa tradução infantil para Repetição + Condicionais + Eventos.

**Evidência de aprendizagem que NÃO é só o produto final:** o guia da CAS lista comportamentos observáveis por conceito (ex.: "dividir artefatos em partes", "adaptar soluções para uma classe de problemas", "percorrer algoritmo passo a passo") [R7]. Estudos com crianças pequenas usam a **linguagem da criança**: quem atribui as ações do robô à "mágica" recebe nota baixa; quem dá explicação mecânica, nota mais alta (Mioduser & Levy 2010, citado por R5, citação indireta).

---

## 2. Progressão por etapa

### 2.1 O que a evidência aberta realmente diz (âncoras)

- **Repetição e condicional por idade (robótica tangível):** no currículo KIBO com 172 crianças de 3-5 anos, "repetir" foi recomendado só para maiores de 4 anos e "condicional" só para crianças de 5 anos; para 3 anos, ambos foram omitidos [R3, 4.2]. A progressão ao longo da unidade foi: jogos preliminares, ideia poderosa via desafio, trabalho individual/grupo, roda de apresentação, exploração livre [R3].
- **CSTA:** 1A (5-7 anos): sequências, laços simples, depurar, decompor; 1B (8-11): variáveis, eventos, condicionais, comparar algoritmos; 2 (11-14): laços aninhados, condicionais compostas, procedimentos com parâmetros, fluxograma/pseudocódigo, codificações de dados, protocolos e criptografia [R6].
- **Orientação espacial é pré-requisito oculto:** na pré-escola, um jogo feito para 6-12 anos exigiu leitura de símbolos, orientação espacial e lateralidade e só funcionou com mediação docente (Sousa & Silva 2020, relatado em R9). Em 5º/6º ano, perspectiva da seta foi o maior obstáculo [R1].
- **Leitura e matemática básica limitam:** houve alunos de 5º/6º que "não conseguiam ler ou compreender a atividade" [R1]. Reduzir texto e usar ícones.
- **Concretude em etapas (Bruner: enativo/icônico/simbólico):** o modelo de "concreteness fading" (inspirado em Bruner) usa representações intermediárias entre o concreto e o abstrato [R12]. Bruner (1966) em si: [NÃO VERIFICADO]. Resultado de busca sugere que em crianças de 9-10 anos as três representações coexistem em vez de seguir sequência rígida [B-EIS]. Logo: **corpo -> objeto manipulável -> figura -> símbolo é ordem de partida, não dogma**; permitir ir e voltar.

### 2.2 Quadro por etapa

Valores numéricos de grade/comandos/passos/tempo/recorte: **[PRÁTICA COMUM, sem fonte]**, não achei estudo que os estabeleça. São parâmetros iniciais para o skill, a validar com 3 professores e pequenas testagens.

| Parâmetro | Pré-escola (4-5) | 1º-2º (6-7) | 3º-5º (8-10/11) | 6º-9º (11-14) |
|---|---|---|---|---|
| **Consegue** | Ordenar 2-4 ações; continuar padrões; executar com o corpo; reconhecer "deu certo/errado" [R10, R13] | Seguir/criar 4-6 passos; laços simples; achar 1 erro [R6 1A] | Variáveis, eventos, condicionais, comparar algoritmos [R6 1B] | Laços aninhados, procedimentos, binário/codificação, protocolos [R6 2] |
| **Ainda não consegue** | Perspectiva relativa ("vire à direita do robô") sem apoio corporal; ler comandos; manipular notação; tempo longo [R9, R1 por analogia] | Perspectiva relativa sem corpo/marcador [R1]; texto longo | Abstrações sem exemplo concreto; boolean formal [R11] | Atividades "infantilizadas" desmotivam [R1] |
| **Grade** | 3x3 (tapete grande, casa >= 30 cm, andar nele); mesa 3x3 | 4x4 a 5x5 | 5x5 a 7x7 | 8x8 ou mais; mapas livres |
| **Nº de comandos** | 2-3 | 3-4 (direção absoluta ↑↓←→ antes de "frente/girar") [SÍNTESE de R1] | 4-6 + repetir + 1 função | 6+ e parâmetros |
| **Passos por programa** | 2-4 (até 5 em dupla) | 4-6 (até 8 com laço) | 6-12 | 10+ ou modular |
| **Vocabulário** | primeiro/depois/por último, repete, igual/diferente, erro, "instruções" | sequência, algoritmo, repetir, padrão, "achar o bug" | laço, condição, evento, variável, teste, depurar, função | fluxograma, pseudocódigo, parâmetro, binário, protocolo |
| **Introduzir laço** | >4 anos, concreto e com contagem [R3] | sim, simples [R6] | sim, em programas [R6] | aninhado [R6] |
| **Introduzir condicional** | só 5 anos, gatilho concreto [R3] | oral/encenado [SÍNTESE] | sim [R6 1B] | composto [R6 2] |
| **Variável** | não | "caixa com nome e valor" como símbolo [R6 1A-AP-09] (2º ano) [SÍNTESE] | sim, criar e modificar [R6 1B-AP-09] | tipos e operações [R6 2-AP-11] |
| **Binário** | não | não | codificar com 2 símbolos (cartas frente/verso) [PRÁTICA COMUM, sem fonte] | sim, [R6 2-DA-07] "múltiplos esquemas de codificação" |
| **Formato** | corpo -> objeto -> figura-ícone; zero símbolo abstrato | corpo + cartas com ícone e palavra curta -> setas | cartas/tabuleiro -> papel e lápis -> notação | papel/notação; corpo só para casos difíceis (ex.: perspectiva) [R1] |
| **Tempo total da aula** | 20-30 min, blocos de 5-10 min com troca de modalidade [PRÁTICA COMUM, sem fonte; R3 usou sessões de ~45 min com 3-5 anos, adaptadas, incluindo brincadeira e exploração livre] | 35-45 min [PRÁTICA COMUM] | 45-50 min (R1: ~1 h-aula, 2 atividades/semana-sessão com 5º/6º) | 50 min |
| **Atenção** | [PRÁTICA COMUM, sem fonte]; não achei fonte com minutagem por idade (busca em português retornou apenas blogs). R3 recomenda evitar sexta no último horário | idem | idem | idem |
| **Recorte** | Padrão: peças pré-recortadas; recorte opcional em retas, peças >= 5 cm, margem de 5 mm. Alternativas: rasgar, dobrar (BNCC EI: "rasgar", "dobradura") [R15 EI02CG05, EI03CG05, EI03TS02]; idade de uso de tesoura: [PRÁTICA COMUM]; sites de saúde citam 3-5 anos [B-tesoura] | Tesoura escolar sem ponta; retas e curvas suaves; peças >= 3 cm; 6-8 peças | Contornos; peças >= 2 cm; 10-16 peças | Cortes de precisão, dobraduras, montagem |

### 2.3 Armadilha específica: referencial de direção

Replicação brasileira: "Tetris 2" (comandos relativos "para frente / gire à direita") exigiu explicar "diversas vezes e de maneiras diferentes" e só funcionou com os alunos de pé caminhando [R1]. **Regra para o skill:** introduzir direção ABSOLUTA (mapa visto de cima, setas fixas) antes da RELATIVA; ao introduzir a relativa, usar marcador de "mão direita" (pulseira/fita) e executar com o corpo; desenhar o personagem com rosto/nariz para indicar a frente.

---

## 3. Padrões de design que funcionam e erros comuns

### 3.1 Padrões (com conceito, mãos na massa e ponto de reflexão)

| # | Padrão | Conceito | Etapa | Mãos na massa | Reflexão |
|---|---|---|---|---|---|
| 1 | **Robô humano** (criança é o robô; colega dá comandos) | sequência, depuração | Todas | mover-se; cartões de comando | "O robô entendeu o que eu disse ou o que eu quis dizer?" |
| 2 | **Tapete/grade com cartas de comando** | sequência, laço, depuração | Pré-6º | encaixar/ordenar cartas recortadas, mover peão | "Há outro programa mais curto?" |
| 3 | **Depurar programa errado pronto** | depuração | 1º-9º | trocar/remover cartas | "Onde está o erro? Como você provou?" (R6 1A-AP-14; tarefa de "depuração" nos testes CTt/TechCheck [R5]) |
| 4 | **Rotina/receita em cartões** | sequência, decomposição | Pré-3º | ordenar, encenar, desenhar etapa faltante | [R13 exemplo "hora de dormir"; R10: todas as crianças compreenderam] |
| 5 | **Padrões com peças** (blocos, tiras de cor) | padrão, repetição | Pré-2º | montar e continuar sequência | "O que se repete? Quantas vezes?" [R13, R10] |
| 6 | **Mapa com setas e multiplicadores** | algoritmo, padrão | 3º-6º | traçar rota, agrupar "5x ↑" | "Qual rota é a mais curta?" [R1 "Mapa da Mônica"] |
| 7 | **Rotas com recursos limitados (peças coloridas, mais de 1 solução)** | decomposição, abstração | 3º-9º | cortar e colar trilhas | comparar soluções com colegas [R1 "Autômatos"] |
| 8 | **Instruir o colega "às cegas" com comandos limitados** | abstração, algoritmo | 3º-9º | desenhar/montar a forma | "Que comando faltou?" [R1 "Tetris 1"] |
| 9 | **Música/dança como programa** | repetição, sequência | Pré-2º | cartas de passos de dança | funciona com pequenos, desagradou aos mais velhos [R1 "Elefantes"; R3 KIBO dança] |
| 10 | **"Se... então" com cartas de gatilho** | condicional, evento | 5 anos-5º | cartas "quando/se" + ação | "O que muda se o gatilho mudar?" [PRÁTICA COMUM; R3] |
| 11 | **Pacotes de mensagem (tiras numeradas)** | redes, abstração | 3º-9º | cortar mensagem, embaralhar, remontar | "Por que numerar?" [R6 1B-NI-04] |
| 12 | **Cifra com disco recortável** | dados, segurança | 6º-9º | montar disco, cifrar | "Qual vantagem/limite?" [R6 2-NI-06] |
| 13 | **"O robô não é mágico"** (abrir um robô de papelão: sensor, "cérebro", motor) | hardware/software | Pré-5º | montar com peças | "Quem diz ao robô o que fazer?" [R4/R5 ideia 5] |

### 3.2 Contrato mínimo de atividade [SÍNTESE]

Conceito-alvo único; comportamento observável; desafio com final claro; **verificação autônoma** (a criança consegue checar sozinha se acertou, por exemplo executando o programa com o peão); pelo menos uma manipulação (cortar, encaixar, mover, dobrar); mais de uma solução quando possível (R8 padrões b: "um problema pode ter várias soluções"); fechamento de reflexão.

### 3.3 Erros comuns, por que prejudicam e antídoto

| Erro | Por que | Antídoto |
|---|---|---|
| Só cobrir, ligar, pintar, ou contar objetos sem conceito (pseudoatividade) | PC é processo de pensamento, não produto [R7]; sem desafio, crianças só empilham peças [R3] | Teste "e se retirar o conceito?": se a folha continua igual, reprovar |
| Comandos ambíguos ("vire" sem referencial) | perspectiva foi o maior obstáculo [R1]; lateralidade [R9] | ícones, direção absoluta primeiro, marcador de mão direita |
| Grade sem solução ou com solução trivial/única sem verificação | frustra; impede discussão (R1: várias soluções motivaram) | validar solução por script; indicar nº mínimo de passos no gabarito |
| Só funciona com tela | contra R14 (EI); exclui escolas sem recurso [R1] | versão sem tela é a base; tela opcional como ponte |
| Sobrecarga cognitiva (novo conceito + novo vocabulário + novo símbolo + texto) | Bers: boas linguagens reduzem carga de baixo nível para sobrar atenção para depuração [R4]; leitura insuficiente [R1] | um conceito novo por atividade; símbolos já conhecidos |
| Sem reflexão/metacognição | KIBO usa "roda da tecnologia" para apresentar e compartilhar [R3]; CAS: "Reflecting" [R7] | 3 perguntas mediadoras obrigatórias no plano |
| Falta de mão na massa | atividade mais motivadora envolvia cortar, colar e criar estratégia [R1] | peças recortáveis, cartas, tabuleiro, dobradura |
| Fácil demais ou infantil para a idade | alunos de 9º ano acharam "básica e sem graça" atividade que revisava o que já sabiam [R11]; música infantil desagradou os mais velhos [R1] | calibrar pela etapa; desafio progressivo |
| Tratar desplugado como currículo completo | [R11]; [B-CACM] | ponte para plugado/formal |
| Não testar com crianças | todos os estudos ajustaram após aplicar [R1, R3] | piloto com 1 turma e checklist de observação |
| Cor como única pista | daltonismo (seção 7) | forma/ícone/padrão além da cor |
| Personagens licenciados sem autorização | R1 agradece formalmente Estúdios Maurício de Souza e ThinkFun | usar personagens originais (licenças: outro agente) |

---

## 4. Estrutura recomendada de plano de aula

Base: estrutura de sessão do currículo KIBO (jogos preliminares, desafio com ideia poderosa, trabalho individual/grupo, apresentação/roda, exploração livre) [R3]; observabilidade dos conceitos [R7]; BNCC EI exige integração a campos de experiência e que a computação sirva ao desenvolvimento da criança [R14 art. 32 §2º].

| Campo | Conteúdo | Justificativa |
|---|---|---|
| Tema e título | nome curto + conceito | clareza para o professor |
| Etapa/ano e faixa etária | ex.: Pré-escola 5 anos; 2º ano | cada parâmetro depende da etapa (seção 2) |
| Tempo | total + por bloco | planejamento realista; evita estourar a atenção |
| Código(s) BNCC | verificados por script (outro agente) | alinhamento e exigência legal |
| Objetivos observáveis | "a criança ... (verbo observável)" | avaliabilidade; R7 lista comportamentos |
| Conceitos de PC (e Mundo/Cultura Digital) | 1 principal, até 1 secundário | evita sobrecarga |
| Materiais | lista + o que recortar + quantidade por criança/dupla | autonomia do professor |
| Preparação do professor | tempo de preparo, recortes, gabarito | R11: o preparo de adereços é gargalo; reduzir com materiais prontos |
| Roteiro com tempos | **Abertura/ludicidade** (corpo, roda) -> **Desenvolvimento** (desafio com meta, peças) -> **Sistematização/reflexão** (nomear o conceito, comparar soluções) -> **Encerramento** (registro, ticket de saída) | espelha R3; corpo antes de símbolo (seção 2) |
| Perguntas mediadoras | 3 a 5 por bloco | ver 4.1 |
| Adaptações | menos desafio / mais desafio / NEE / motricidade / baixa visão | LBI: adaptações razoáveis e materiais didáticos acessíveis [R17 art. 3 VI, art. 28 III e VI]; UDL 3.0 [R21] |
| Avaliação e rubrica simples | ver seção 5 | formativa; EI sem objetivo de promoção [R18 art. 31 I] |
| Conexões interdisciplinares | matemática (padrões, orientação espacial), língua (instrução, narrativa), artes, ed. física | R14 art. 33: PC para consolidar matemática/lógica; R3: conexão com arte, música, estudos sociais |
| Versão "sem recorte" | peças pré-recortadas/impressas em cartolina, ou materiais da sala | motricidade, tempo, e escolas sem tesoura [R1] |
| Versão "recurso mínimo" | giz no chão, folhas, tampinhas, o próprio corpo | R1: materiais escolares comuns, sem eletricidade |
| Ponte (opcional) | como levar ao plugado ou ao formal | [R11] |

### 4.1 Banco de perguntas mediadoras [SÍNTESE a partir de R7, R8]
- Decomposição: "Quais são as partes? Qual vem primeiro?"
- Padrão: "O que se repete? Dá para escrever mais curto?"
- Algoritmo: "Se outra pessoa seguir seu passo a passo, chega ao mesmo lugar?"
- Depuração: "Onde deu errado? Como você descobriu?"
- Abstração: "O que podemos ignorar sem mudar o resultado?"
- Avaliação: "Existe outro jeito? Qual é melhor e por quê?"
- Metacognição: "O que foi difícil? O que você faria diferente?"

---

## 5. Avaliação formativa em PC desplugado

Princípios: avaliar o raciocínio (explicação, previsão, correção), não a pintura; não pontuar indivíduo a partir de trabalho em grupo sem observação específica (limitação reconhecida em R3); na EI, acompanhamento e registro, sem objetivo de promoção [R18]. Evitar coletar dados pessoais de crianças além do necessário (LGPD art. 14: tratamento no melhor interesse; consentimento específico de pelo menos um responsável para dados de crianças [R19]).

### 5.1 Instrumentos
- **Checklist observacional** (professor): comportamentos de R7 por conceito.
- **Rubrica de 3 níveis:** *Ainda não / Com apoio / Com autonomia*, por conceito.
- **Ticket de saída** (1-3 itens, 3 tipos de tarefa que instrumentos validados usam: **sequenciar, completar, depurar** [R5 sobre o CTt: sequenciamento, completar, depuração]). Tarefas do TechCheck: sequenciamento, caminho mais curto, séries com símbolo faltando, decomposição de objeto, labirinto com obstáculos, simetria, identificação de conceitos tecnológicos [R5]. Usar como modelos de **tipo** de tarefa; não copiar itens.
- **Portfólio/documentação:** registros da criança (foto da construção sem rosto, desenho, fala transcrita) [PRÁTICA COMUM, sem fonte; EI exige documentação do desenvolvimento, LDB art. 31 V, [R18]].
- **Entrevista curta:** "como o robô sabe o que fazer?" (mágica x mecânica) [R5/Mioduser].
- **Checklist tipo "Solve-Its"** (KIBO): pontuação 0-6 pela complexidade da sequência (sequência, repetição, condicional, depuração) [R3].
- Instrumentos externos: TechCheck (15 itens, 5-9 anos, papel/online, validado) [R5]; CTt (28 itens, 10-15 anos, online) [R5]; Bebras (8-18 anos, não validado para uso rotineiro) [R5]. Tempo médio de ~13 min do TechCheck: [B, site dos autores]. Itens e uso comercial têm direitos próprios; não reproduzir.

### 5.2 Exemplos curtos por etapa
- **Pré-escola:** 1 pergunta oral + gesto: "Mostre com o corpo o que o robô faz primeiro, depois..."; registrar *Ainda não / Com apoio / Autônomo* para ordenar 3 cartões.
- **1º-2º:** ordenar 4 cartas e achar a carta trocada (depuração).
- **3º-5º:** (1) completar um programa com laço; (2) prever onde o peão termina; (3) escrever uma instrução mais curta.
- **6º-9º:** tabela de rastreio de um fluxograma; justificar qual de dois algoritmos é melhor [R7 avaliação].

---

## 6. Cidadania digital e Mundo Digital desplugados

### 6.1 Âncoras normativas e pedagógicas
- Complemento à BNCC Computação: para o 1º ano, refletir sobre resguardar dados pessoais (nome, endereço, idade, escola) e não compartilhá-los com qualquer pessoa; exemplos nos anos iniciais pedem identificar dados pessoais pedidos por jogos/sites e riscos [R13].
- Res. CNE/CEB 2/2025, art. 33: anos iniciais com educação midiática (autoria e propósito, evidências, representação) e segurança e direitos digitais "assegurando proteção sem comprometer a autonomia"; art. 34: anos finais com cidadania digital e participação social [R14].
- CSTA: 1A: explicar o que são senhas e por que usá-las; manter login em segredo (1A-NI-04, 1A-IC-18); 1B: discutir problemas reais de segurança e proteção de informações pessoais (1B-NI-05); 2: tradeoffs público/privado (2-IC-23), medidas e criptografia (2-NI-05/06) [R6].
- Guia **Crianças, Adolescentes e Telas** (Secom, 2025), resumo oficial: sem telas antes de 2 anos; escolas devem avaliar com critério uso de aparelhos na primeira infância e evitar uso individual; evitar tarefas que estimulem a posse de celular antes dos 12 [R25, página-resumo].
- **ECA Digital (Lei 15.211/2025):** obrigações recaem sobre fornecedores de produtos/serviços de TI, não sobre professores; texto não cita escolas nem material impresso; art. 4º VIII (promoção da educação digital) e art. 6º §2º (programas de conscientização incluindo educadores); vigência em 17/03/2026 pelo art. 41-A [R16, lido via resumo de página; lei não lida integralmente]. Interpretação para um PDF vendido online: [NÃO VERIFICADO]; cautela prática: sem coleta de dados de crianças, sem login, sem QR para serviços que coletem dados.
- **Cartilha de Segurança / guia "Internet Segura para seus filhos"** (CERT.br/NIC.br/CGI.br): dirigido a pais, linguagem de risco; licença CC BY-NC-ND (não permite derivação nem uso comercial) [R23]. Usar só como referência de conteúdo, não adaptar.
- **SaferNet "Guia Cidadão Digital":** dirigido a adolescentes (palestras, protagonismo adolescente) [R24]; não é base para EI. Disciplina "Cidadania Digital" (cidadaniadigital.org.br): [B].

### 6.2 Abordagens por faixa (sem tela, sem assustar)

| Tema | Pré-escola | 1º-2º | 3º-5º | 6º-9º |
|---|---|---|---|---|
| Privacidade/dados pessoais | "Quem pode saber seu nome completo?" jogo de cartas com personagens (nunca dados reais da criança) | cartas "posso contar / peço ajuda ao adulto" sobre nome, endereço, escola [R13] | listar dados pedidos por jogos/sites fictícios e riscos [R13] | termos de uso, configurações padrão, tradeoffs público/privado [R6 2-IC-23; R13] |
| Senhas | "chave secreta" do cofre do robô; não revelar [R6 1A] | cofre de papel com cadeado de 3 símbolos; o que torna uma senha forte (apenas como jogo, senha fictícia) | tentativa e erro: quantas combinações? (conceito de força) [SÍNTESE] | cifras, criptografia por disco [R6 2-NI-06] |
| Uso consciente | combinados de rotina; foco em brincar sem tela [R14 art. 23] | "tempo de tela" como gráfico de pictogramas da turma (dados) | decisões: pausa, sono, atenção | design persuasivo, impactos [R6 2-IC-20] |
| Notícias falsas | "quem disse? como sabemos?" com histórias de bichos | comparar duas versões de um relato | autoria, propósito, evidência [R14 art. 33] | checagem de fontes, vieses [R6 2-IC-21] |
| Pegada digital | não abordar tecnicamente | "tudo que colocamos num mural público fica" (mural da sala) | linha do tempo de uma publicação fictícia | reputação e permanência |
| Hardware/software/E-S | "robô não é mágico": entrada (sentidos), processamento, saída [R4] | identificar partes (hardware) e o "programa" [R6 1A-CS-02] | modelar hardware+software [R6 1B-CS-02] | camadas e abstração [R6 3A] |
| Redes/Internet | carta passada de mão em mão | caminho do bilhete entre mesas | pacotes numerados [R6 1B-NI-04] | protocolos [R6 2-NI-04] |
| Armazenamento | caixa/gaveta de cartões: guardar, achar, apagar [R6 1A-DA-05] | pastas de papel | organização e busca | codificação e compressão |

### 6.3 Cuidados com crianças pequenas
- Evitar linguagem de ameaça ("perigo", "bandido"); usar normas positivas e "peço ajuda a um adulto de confiança".
- Nunca pedir dado real da criança, foto, endereço, senha real, nem tarefa para casa que exija celular/internet.
- Personagens fictícios como "donos" dos dados.
- Na EI, nenhuma atividade de segurança que dependa de tela [R14 art. 10].
- Envolver a família com texto curto, sem alarmismo (R14 art. 32 §1º II: integração da família sobre uso equilibrado).

---

## 7. Acessibilidade e inclusão em material impresso

| Tema | Diretriz | Base |
|---|---|---|
| Contraste | texto normal >= 4,5:1; texto grande (>= 18 pt, ou >= 14 pt negrito) >= 3:1; nunca texto sobre ilustração movimentada | W3C WCAG 1.4.3 [R20] (norma web, usada aqui como referência para impressão) |
| Fontes e dislexia | sans-serif, caracteres distintos (evitar I/l/1 confusos), sem itálico longo; fontes "especiais" para dislexia não superaram fontes comuns como Arial/Helvetica | Rello & Baeza-Yates 2013 [B-fonte, resumo de busca; 48 participantes]; guia da BDA [NÃO VERIFICADO: não consegui abrir]. Tamanho >= 14 pt, entrelinha ~1,5, alinhamento à esquerda, sem texto justificado: [PRÁTICA COMUM; NÃO VERIFICADO contra BDA] |
| Daltonismo | nunca só cor: acrescentar forma, ícone, padrão (hachura), rótulo textual; evitar vermelho/verde e semáforos sem indicador secundário; rotular lápis; ~8% dos homens e ~0,5% das mulheres (dados do Reino Unido) | Colour Blind Awareness 2018 [R22] |
| TEA | rotina visual no início (passos numerados com ícones), layout idêntico em todas as folhas, marcador de "terminou", poucas surpresas e sem poluição visual | suportes visuais como prática baseada em evidência (NCAEP 2020 via AFIRM) [B-TEA, resumo de busca]; aplicação ao material: [SÍNTESE] |
| Baixa visão | arquivo em vetor (amplia sem perder qualidade), versão A3 ou ampliada, bordas grossas, sem fundo texturizado, evitar papel brilhante | [PRÁTICA COMUM, sem fonte]; direito a materiais acessíveis: [R17 art. 28 VI] |
| Motricidade fina reduzida | alternativas ao recorte: peças pré-recortadas, cartolina grossa, peças maiores, aba de pegada, velcro/ímã, arrastar/colar em vez de cortar, trabalho em dupla com papéis; versão "apontar e dizer" | [PRÁTICA COMUM, sem fonte]; BNCC EI prevê desenvolvimento progressivo (rasgar, dobrar) [R15] |
| Surdez/Libras, cegueira | instruções por pictogramas; peças em relevo/texturas para tato; glossário em Libras opcional | [PRÁTICA COMUM]; LBI art. 28 XII (Libras, Braille, tecnologia assistiva) [R17] |
| Linguagem | frases curtas, uma instrução por linha, ícone + palavra; o público alfabetizando não depende de texto | [R1 dificuldades de leitura; R14 art. 33] |
| Diversidade nas ilustrações | variar tons de pele, cabelos, corpos, idades, configurações familiares, crianças com deficiência (óculos, cadeira de rodas, aparelho auditivo); evitar estereótipo de gênero em robótica (exposição precoce a STEM reduz estereótipos, segundo literatura citada em R3) | [PRÁTICA COMUM] + R3 (citação indireta) |
| Desenho universal | projetar para todos desde o início, sem adaptações específicas quando possível; adaptações razoáveis quando necessário | [R17 art. 3 II e VI]; UDL 3.0 (representação, ação/expressão, engajamento) [R21] |

---

## 8. Lacunas e próximos passos
1. Tese de Brackmann (2017) e Currículo CIEB (2018) não abertos; tentar de novo (LUME 502; CIEB 503) ou buscar espelho.
2. Sem fonte para duração de atenção, tamanho mínimo de peças e idade de uso de tesoura: tratar como hipóteses e validar com professores.
3. Revisões de Huang & Looi (2020/21), Bell & Vahrenhold (2018), Nishida et al. (2009) e a meta-análise de 2023 (g≈1,03, 49 estudos segundo resumo de busca) não foram abertas: trazem as melhores evidências sobre quando o desplugado funciona; priorizar.
4. Fundação Lemann/Porvir, Raabe e Valente: não pesquisados em profundidade.
5. Evidência quantitativa sobre tamanho de grade e nº de passos por idade: não encontrada.

---

## Referências

### Abertas (texto lido, total ou parcial). Cópias locais em `research/fontes-pdf/pedagogia/<slug>/`
- R1. Brackmann, C. P.; Caetano, S. V. N.; Silva, A. R. (2020). Pensamento Computacional Desplugado: ensino e avaliação na educação primária brasileira. RENOTE 17(3):636-647. DOI 10.22456/1679-1916.99894. https://seer.ufrgs.br/index.php/renote/article/view/99894 (slug `renote-brackmann-2020-desplugado`; lido integral)
- R2. Brackmann, C. P. et al. (2018). Computational Thinking Unplugged: Teaching and Evaluation in Spanish Primary Education. Journal on Computational Thinking 2(1). DOI JCThink.2018.v2.n1.36. https://periodicos.univali.br/index.php/IJCThink/article/view/12415 (`ijcthink-brackmann-2018`; só resumo lido)
- R3. Bers, M. U.; González-González, C.; Armas-Torres, M. B. (2019). Coding as a playground. Computers & Education 138:130-145. DOI 10.1016/j.compedu.2019.04.013 (`bers-2019-computers-education-kibo`; lido por trechos)
- R4. Bers, M. U. (2018). Coding, Playgrounds and Literacy in Early Childhood Education: KIBO Robotics and ScratchJr. IEEE EDUCON. https://sites.bc.edu/devtech/wp-content/uploads/sites/181/2018/05/EDUCON.pdf (`bers-2019-seven-powerful-ideas`; por trechos)
- R5. Relkin, E.; de Ruiter, L.; Bers, M. U. (2020). TechCheck: Development and Validation of an Unplugged Assessment of Computational Thinking in Early Childhood Education. J Sci Educ Technol. https://sites.bc.edu/devtech/wp-content/uploads/sites/181/2020/05/Relkin2020_Article_TechCheckDevelopmentAndValidat.pdf (`relkin-2020-techcheck`; por trechos)
- R6. CSTA (2017). K-12 Computer Science Standards, Revised 2017 (CC BY-NC-SA 4.0). https://csteachers.org/wp-content/uploads/2025/03/csta-k-12-computer-science-standards-revised.pdf (`csta-k12-standards-2017`; níveis 1A, 1B, 2 lidos)
- R7. Csizmadia, A. et al. (2015). Computational thinking: A guide for teachers. Computing At School (CC BY-NC-SA 4.0). Cópia: https://openlab.bmcc.cuny.edu/edu-211-b18l-spring-2024-j-longley/wp-content/uploads/sites/3085/2023/07/150818_Computational_Thinking_1_-2.pdf (`cas-ct-guide-openlab`)
- R8. Quinlan, O.; Cross, R. (2020). Computational thinking framework v1.0, Raspberry Pi Foundation. https://www.raspberrypi.org/app/uploads/2020/09/Raspberry_Pi_Foundation_Computational_Thinking_Framework_v1.pdf (`rpf-ct-framework-v1`)
- R9. Ferreira, R. L. P.; Burlamaqui, A. A. R. S. S. (2024). Integração do PC ao currículo da Educação Infantil: mapeamento sistemático. EM TEIA 15(2). DOI 10.51359/2177-9309.2024.263932 (`emteia-pre-escola-bncc-comp`; 6 estudos, 2017-2022)
- R10. Ferreira & Burlamaqui (2024). BNCC da Computação e as crianças da pré-escola. EM TEIA. DOI 10.51359/2177-9309.2024.264086 (`emteia-264086-bncc-comp-pre-escola-vivencias`; n=22, 5-6 anos, qualitativo)
- R11. Busuttil, L.; Formosa, M. (2020). Teaching Computing without Computers. Informatics in Education 19(4):569-587. DOI 10.15388/infedu.2020.25 (`infedu-2020-unplugged-five-activities`; 9º ano em Malta, por trechos)
- R12. Trory, A. et al. (2024). Physical vs. Virtual Representations Within Concreteness Fading for Primary School Computing. IEEE VL/HCC. DOI 10.1109/VL/HCC60511.2024.00018 (`concreteness-fading-uva-primary-computing`; resumo)
- R13. Anexo ao Parecer CNE/CEB 2/2022 (Computação na Educação Básica, Complemento à BNCC): texto extraído em `research/bncc/texto-extraido/anexo-parecer-2-2022.txt` (por outro agente; li premissas da EI e exemplos).
- R14. Resolução CNE/CEB 2/2025 e Parecer CNE/CEB 4/2025: `research/bncc/texto-extraido/resolucao-2-2025.txt`, `parecer-4-2025.txt` (arts. 10, 23, 32-35 lidos).
- R15. BNCC (2018), objetivos da EI (EI02CG05, EI03CG05, EI03TS02): `research/bncc/texto-extraido/bncc-ei-ef.txt`.
- R16. Lei 15.211/2025 (ECA Digital). https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2025/Lei/L15211.htm (lida via resumo do WebFetch)
- R17. Lei 13.146/2015 (LBI), arts. 3 e 28. https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm
- R18. Lei 9.394/1996 (LDB), art. 31. https://www.planalto.gov.br/ccivil_03/leis/l9394.htm
- R19. Lei 13.709/2018 (LGPD), art. 14. https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
- R20. W3C, WCAG 2.2, SC 1.4.3. https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- R21. CAST, UDL Guidelines 3.0 (jul/2024). https://udlguidelines.cast.org/
- R22. Colour Blind Awareness (2018). Teaching children with a colour vision deficiency. https://www.colourblindawareness.org/wp-content/uploads/2021/01/Detailed-advice-sheet-for-teachers-Nov-2018.pdf (organização encerrada em 2025; conteúdo pode estar defasado)
- R23. CERT.br/NIC.br/CGI.br. Internet Segura para seus filhos (CC BY-NC-ND 4.0). https://cgi.br/media/docs/publicacoes/13/guia-internet-segura-pais.pdf (introdução lida)
- R24. SaferNet Brasil. Guia Cidadão Digital (índice lido). https://www.ced.seduc.ce.gov.br/wp-content/uploads/sites/82/2023/07/Guia-Cidadao-Digital.pdf
- R25. Secom/PR (2025). Crianças, Adolescentes e Telas, página de recomendações. https://www.gov.br/secom/pt-br/assuntos/uso-de-telas-por-criancas-e-adolescentes/guia/destaques-do-guia/resumo-das-recomendacoes/ (resumo via WebFetch; PDF do guia não aberto)

### Só resultado de busca (NÃO abertas)
- B-CSU: csunplugged.org/en/computational-thinking (resumo de página).
- B-CACM: "CS Unplugged or Coding Classes?", https://cacm.acm.org/opinion/cs-unplugged-or-coding-classes (HTTP 403; só trecho de busca).
- Huang & Looi (2020/21), Computer Science Education 31(1):83-111, DOI 10.1080/08993408.2020.1789411.
- Bell & Vahrenhold (2018), DOI 10.1007/978-3-319-98355-4_29 (cópia local licenciada como shareware não foi mantida).
- Nishida et al. (2009), A CS Unplugged Design Pattern, SIGCSE, DOI 10.1145/1508865.1508951 (DOI conflitante em fontes).
- Meta-análise 2023, Int. J. STEM Educ., DOI 10.1186/s40594-023-00434-7.
- Rello & Baeza-Yates (2013), Good Fonts for Dyslexia, DOI 10.1145/2513383.2513447. B-EIS (concreteness/EIS). B-tesoura (sites de saúde). B-TEA (NCAEP/AFIRM).
- Relkin & Bers, TechCheck-K; CIEB (2018); Be Internet Awesome; Rodriguez et al. (2017), DOI 10.1145/3017680.3017779.

### Só de memória [NÃO VERIFICADO]
Bruner (1966); Wing (2006, DOI 10.1145/1118178.1118215, citado por R8 e R7); Papert (1980, citado por R8); guia de estilo da BDA (valores numéricos); Use-Modify-Create (Lee et al. 2011).
