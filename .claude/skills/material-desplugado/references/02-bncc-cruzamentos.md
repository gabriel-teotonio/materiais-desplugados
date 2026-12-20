# Cruzamentos com a BNCC geral, CIEB e competências gerais

Códigos da BNCC geral citados aqui estão em `data/bncc-outros.json` e valem como APOIO (o código principal da atividade é de Computação). CIEB é CC BY-NC 4.0: no produto vendido, só código+nome da habilidade com atribuição, parafraseando.

# BNCC original (EI + EF 2018): objetivos e habilidades que sustentam pensamento computacional desplugado

**Fontes**: BNCC EI+EF homologada (Resolução CNE/CP nº 2/2017; PDF `BNCC_EI_EF_110518_versaofinal_site.pdf`, baixado de https://basenacionalcomum.mec.gov.br/images/BNCC_EI_EF_110518_versaofinal_site.pdf; texto extraído com pdftotext). Páginas citadas = número impresso no rodapé (página do PDF = impressa + 2). **Método**: texto extraído por `tools/extrair_bncc_original.py` (colunas via -layout) e conferido de forma independente com `pdftotext -raw`; conferência final por `tools/verificar_codigos_md.py`. [VERIFICADO] = código e texto conferidos no PDF oficial. [PROPOSTA] = interpretação desta pesquisa, não consta na BNCC.

> Escopo: a BNCC 2018 **não contém** o componente Computação (códigos `…CO…`). Ele vem do Parecer CNE/CEB nº 2/2022 e da Resolução CNE/CEB nº 1/2022 e é tratado em outro arquivo de pesquisa. Nenhum código `CO` é citado aqui.

## 1. Trechos da BNCC que citam pensamento computacional (literais)

A BNCC 2018 menciona o termo na área de Matemática (e no Ensino Médio). Trechos:

> Esses processos de aprendizagem são potencialmente ricos para o desenvolvimento de competências fundamentais para o letramento matemático (raciocínio, representação, comunicação e argumentação) e para o desenvolvimento do pensamento computacional.
> — [V:BNCC p.266]

> Associado ao pensamento computacional, cumpre salientar a importância dos algoritmos e de seus fluxogramas, que podem ser objetos de estudo nas aulas de Matemática. Um algoritmo é uma sequência finita de procedimentos que permite resolver um determinado problema. Assim, o algoritmo é a decomposição de um procedimento complexo em suas partes mais simples, relacionando-as e ordenando-as, e pode ser representado graficamente por um fluxograma.
> — [V:BNCC p.271]

> Outra habilidade relativa à álgebra que mantém estreita relação com o pensamento computacional é a identificação de padrões para se estabelecer generalizações, propriedades e algoritmos.
> — [V:BNCC p.271]

> A área de Matemática, no Ensino Fundamental, centra-se na compreensão de conceitos e procedimentos em seus diferentes campos e no desenvolvimento do pensamento computacional, visando à resolução e formulação de problemas em contextos diversos.
> — [V:BNCC p.471]

## 2. Educação Infantil: objetivos de aprendizagem e desenvolvimento

Faixas etárias (cabeçalho oficial, p. 48-52): EI01 = Bebês (zero a 1 ano e 6 meses); EI02 = Crianças bem pequenas (1 ano e 7 meses a 3 anos e 11 meses); EI03 = Crianças pequenas (4 anos a 5 anos e 11 meses). **Pré-escola (≥ 4 anos) = EI03.** EI01/EI02 aparecem só para mostrar a progressão e servem de adaptação para crianças mais novas ou com necessidade de apoio.

### Orientação espacial e relações espaciais/temporais

_ET04 muda de foco por faixa: EI01 desloca/arruma, EI02 identifica relações espaciais e temporais, EI03 registra observações._

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI01ET04 | Manipular, experimentar, arrumar e explorar o espaço por meio de experiências de deslocamentos de si e dos objetos. | p. 51 | [VERIFICADO] |
| EI02ET04 | Identificar relações espaciais (dentro e fora, em cima, embaixo, acima, abaixo, entre e do lado) e temporais (antes, durante e depois). | p. 51 | [VERIFICADO] |
| EI03ET04 | Registrar observações, manipulações e medidas, usando múltiplas linguagens (desenho, registro por números ou escrita espontânea), em diferentes suportes. | p. 51 | [VERIFICADO] |

### Classificação e comparação (atributos)

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI01ET05 | Manipular materiais diversos e variados para comparar as diferenças e semelhanças entre eles. | p. 51 | [VERIFICADO] |
| EI02ET05 | Classificar objetos, considerando determinado atributo (tamanho, peso, cor, forma etc.). | p. 51 | [VERIFICADO] |
| EI03ET05 | Classificar objetos e figuras de acordo com suas semelhanças e diferenças. | p. 51 | [VERIFICADO] |
| EI01ET01 | Explorar e descobrir as propriedades de objetos e materiais (odor, cor, sabor, temperatura). | p. 51 | [VERIFICADO] |
| EI02ET01 | Explorar e descrever semelhanças e diferenças entre as características e propriedades dos objetos (textura, massa, tamanho). | p. 51 | [VERIFICADO] |
| EI03ET01 | Estabelecer relações de comparação entre objetos, observando suas propriedades. | p. 51 | [VERIFICADO] |

### Causa e efeito, hipóteses sobre o mundo físico

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI01ET02 | Explorar relações de causa e efeito (transbordar, tingir, misturar, mover e remover etc.) na interação com o mundo físico. | p. 51 | [VERIFICADO] |
| EI02ET02 | Observar, relatar e descrever incidentes do cotidiano e fenômenos naturais (luz solar, vento, chuva etc.). | p. 51 | [VERIFICADO] |
| EI03ET02 | Observar e descrever mudanças em diferentes materiais, resultantes de ações sobre eles, em experimentos envolvendo fenômenos naturais e artificiais. | p. 51 | [VERIFICADO] |

### Tempo, sequência e contagem

_EI01 não tem objetivo de contagem (ET07/ET08 existem só em EI02 e EI03)._

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI01ET06 | Vivenciar diferentes ritmos, velocidades e fluxos nas interações e brincadeiras (em danças, balanços, escorregadores etc.). | p. 51 | [VERIFICADO] |
| EI02ET06 | Utilizar conceitos básicos de tempo (agora, antes, durante, depois, ontem, hoje, amanhã, lento, rápido, depressa, devagar). | p. 51 | [VERIFICADO] |
| EI02ET07 | Contar oralmente objetos, pessoas, livros etc., em contextos diversos. | p. 52 | [VERIFICADO] |
| EI03ET07 | Relacionar números às suas respectivas quantidades e identificar o antes, o depois e o entre em uma sequência. | p. 52 | [VERIFICADO] |
| EI02ET08 | Registrar com números a quantidade de crianças (meninas e meninos, presentes e ausentes) e a quantidade de objetos da mesma natureza (bonecas, bolas, livros etc.). | p. 52 | [VERIFICADO] |
| EI03ET08 | Expressar medidas (peso, altura etc.), construindo gráficos básicos. | p. 52 | [VERIFICADO] |

### Fontes de informação e registro

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI03ET03 | Identificar e selecionar fontes de informações, para responder a questões sobre a natureza, seus fenômenos, sua conservação. | p. 51 | [VERIFICADO] |
| EI03ET04 | Registrar observações, manipulações e medidas, usando múltiplas linguagens (desenho, registro por números ou escrita espontânea), em diferentes suportes. | p. 51 | [VERIFICADO] |

### Histórias, roteiros e comunicação de instruções

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI01EF04 | Reconhecer elementos das ilustrações de histórias, apontando-os, a pedido do adulto-leitor. | p. 49 | [VERIFICADO] |
| EI02EF04 | Formular e responder perguntas sobre fatos da história narrada, identificando cenários, personagens e principais acontecimentos. | p. 49 | [VERIFICADO] |
| EI03EF04 | Recontar histórias ouvidas e planejar coletivamente roteiros de vídeos e de encenações, definindo os contextos, os personagens, a estrutura da história. | p. 49 | [VERIFICADO] |
| EI01EF06 | Comunicar-se com outras pessoas usando movimentos, gestos, balbucios, fala e outras formas de expressão. | p. 50 | [VERIFICADO] |
| EI02EF06 | Criar e contar histórias oralmente, com base em imagens ou temas sugeridos. | p. 50 | [VERIFICADO] |
| EI03EF06 | Produzir suas próprias histórias orais e escritas (escrita espontânea), em situações com função social significativa. | p. 50 | [VERIFICADO] |
| EI03EF05 | Recontar histórias ouvidas para produção de reconto escrito, tendo o professor como escriba. | p. 49 | [VERIFICADO] |
| EI03EF01 | Expressar ideias, desejos e sentimentos sobre suas vivências, por meio da linguagem oral e escrita (escrita espontânea), de fotos, desenhos e outras formas de expressão. | p. 49 | [VERIFICADO] |

### Ritmo, rima e repetição

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI02EF02 | Identificar e criar diferentes sons e reconhecer rimas e aliterações em cantigas de roda e textos poéticos. | p. 49 | [VERIFICADO] |
| EI03EF02 | Inventar brincadeiras cantadas, poemas e canções, criando rimas, aliterações e ritmos. | p. 49 | [VERIFICADO] |
| EI03TS03 | Reconhecer as qualidades do som (intensidade, duração, altura e timbre), utilizando-as em suas produções sonoras e ao ouvir músicas e sons. | p. 48 | [VERIFICADO] |

### Portadores, tecnologia e suportes (cultura digital)

_Único objetivo da BNCC-EI que cita `tablet` está em EI01EF07. Não há objetivo de EI que nomeie 'computador', 'programação' ou 'algoritmo'._

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI01EF07 | Conhecer e manipular materiais impressos e audiovisuais em diferentes portadores (livro, revista, gibi, jornal, cartaz, CD, tablet etc.). | p. 50 | [VERIFICADO] |
| EI02EF07 | Manusear diferentes portadores textuais, demonstrando reconhecer seus usos sociais. | p. 50 | [VERIFICADO] |
| EI03EF07 | Levantar hipóteses sobre gêneros textuais veiculados em portadores conhecidos, recorrendo a estratégias de observação gráfica e/ou de leitura. | p. 50 | [VERIFICADO] |
| EI01EF09 | Conhecer e manipular diferentes instrumentos e suportes de escrita. | p. 50 | [VERIFICADO] |
| EI02EF09 | Manusear diferentes instrumentos e suportes de escrita para desenhar, traçar letras e outros sinais gráficos. | p. 50 | [VERIFICADO] |
| EI03EF09 | Levantar hipóteses em relação à linguagem escrita, realizando registros de palavras e textos, por meio de escrita espontânea. | p. 50 | [VERIFICADO] |
| EI03TS02 | Expressar-se livremente por meio de desenho, pintura, colagem, dobradura e escultura, criando produções bidimensionais e tridimensionais. | p. 48 | [VERIFICADO] |

### Corpo, movimento e brincar com regras

_Apoio para atividades corporais (robô humano, trilhas no chão) e jogos cooperativos._

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EI03CG01 | Criar com o corpo formas diversificadas de expressão de sentimentos, sensações e emoções, tanto nas situações do cotidiano quanto em brincadeiras, dança, teatro, música. | p. 47 | [VERIFICADO] |
| EI03CG02 | Demonstrar controle e adequação do uso de seu corpo em brincadeiras e jogos, escuta e reconto de histórias, atividades artísticas, entre outras possibilidades. | p. 47 | [VERIFICADO] |
| EI03CG03 | Criar movimentos, gestos, olhares e mímicas em brincadeiras, jogos e atividades artísticas como dança, teatro e música. | p. 47 | [VERIFICADO] |
| EI03CG05 | Coordenar suas habilidades manuais no atendimento adequado a seus interesses e necessidades em situações diversas. | p. 47 | [VERIFICADO] |
| EI03EO03 | Ampliar as relações interpessoais, desenvolvendo atitudes de participação e cooperação. | p. 45 | [VERIFICADO] |
| EI03EO04 | Comunicar suas ideias e sentimentos a pessoas e grupos diversos. | p. 45 | [VERIFICADO] |
| EI03EO07 | Usar estratégias pautadas no respeito mútuo para lidar com conflitos nas interações com crianças e adultos. | p. 46 | [VERIFICADO] |

## 3. Ensino Fundamental: habilidades por área (literais)

### Matemática – Anos Iniciais

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EF01MA01 | Utilizar números naturais como indicador de quantidade ou de ordem em diferentes situações cotidianas e reconhecer situações em que os números não indicam contagem nem ordem, mas sim código de identificação. | p. 279 | [VERIFICADO] |
| EF01MA09 | Organizar e ordenar objetos familiares ou representações por figuras, por meio de atributos, tais como cor, forma e medida. | p. 279 | [VERIFICADO] |
| EF01MA10 | Descrever, após o reconhecimento e a explicitação de um padrão (ou regularidade), os elementos ausentes em sequências recursivas de números naturais, objetos ou figuras. | p. 279 | [VERIFICADO] |
| EF01MA11 | Descrever a localização de pessoas e de objetos no espaço em relação à sua própria posição, utilizando termos como à direita, à esquerda, em frente, atrás. | p. 279 | [VERIFICADO] |
| EF01MA12 | Descrever a localização de pessoas e de objetos no espaço segundo um dado ponto de referência, compreendendo que, para a utilização de termos que se referem à posição, como direita, esquerda, em cima, em baixo, é necessário explicitar-se o referencial. | p. 279 | [VERIFICADO] |
| EF01MA16 | Relatar em linguagem verbal ou não verbal sequência de acontecimentos relativos a um dia, utilizando, quando possível, os horários dos eventos. | p. 281 | [VERIFICADO] |
| EF01MA20 | Classificar eventos envolvendo o acaso, tais como “acontecerá com certeza”, “talvez aconteça” e “é impossível acontecer”, em situações do cotidiano. | p. 281 | [VERIFICADO] |
| EF01MA21 | Ler dados expressos em tabelas e em gráficos de colunas simples. | p. 281 | [VERIFICADO] |
| EF01MA22 | Realizar pesquisa, envolvendo até duas variáveis categóricas de seu interesse e universo de até 30 elementos, e organizar dados por meio de representações pessoais. | p. 281 | [VERIFICADO] |
| EF02MA09 | Construir sequências de números naturais em ordem crescente ou decrescente a partir de um número qualquer, utilizando uma regularidade estabelecida. | p. 283 | [VERIFICADO] |
| EF02MA10 | Descrever um padrão (ou regularidade) de sequências repetitivas e de sequências recursivas, por meio de palavras, símbolos ou desenhos. | p. 283 | [VERIFICADO] |
| EF02MA11 | Descrever os elementos ausentes em sequências repetitivas e em sequências recursivas de números naturais, objetos ou figuras. | p. 283 | [VERIFICADO] |
| EF02MA12 | Identificar e registrar, em linguagem verbal ou não verbal, a localização e os deslocamentos de pessoas e de objetos no espaço, considerando mais de um ponto de referência, e indicar as mudanças de direção e de sentido. | p. 283 | [VERIFICADO] |
| EF02MA13 | Esboçar roteiros a ser seguidos ou plantas de ambientes familiares, assinalando entradas, saídas e alguns pontos de referência. | p. 283 | [VERIFICADO] |
| EF02MA21 | Classificar resultados de eventos cotidianos aleatórios como “pouco prováveis”, “muito prováveis”, “improváveis” e “impossíveis”. | p. 285 | [VERIFICADO] |
| EF02MA23 | Realizar pesquisa em universo de até 30 elementos, escolhendo até três variáveis categóricas de seu interesse, organizando os dados coletados em listas, tabelas e gráficos de colunas simples. | p. 285 | [VERIFICADO] |
| EF03MA10 | Identificar regularidades em sequências ordenadas de números naturais, resultantes da realização de adições ou subtrações sucessivas, por um mesmo número, descrever uma regra de formação da sequência e determinar elementos faltantes ou seguintes. | p. 287 | [VERIFICADO] |
| EF03MA11 | Compreender a ideia de igualdade para escrever diferentes sentenças de adições ou de subtrações de dois números naturais que resultem na mesma soma ou diferença. | p. 287 | [VERIFICADO] |
| EF03MA12 | Descrever e representar, por meio de esboços de trajetos ou utilizando croquis e maquetes, a movimentação de pessoas ou de objetos no espaço, incluindo mudanças de direção e sentido, com base em diferentes pontos de referência. | p. 287 | [VERIFICADO] |
| EF03MA16 | Reconhecer figuras congruentes, usando sobreposição e desenhos em malhas quadriculadas ou triangulares, incluindo o uso de tecnologias digitais. | p. 289 | [VERIFICADO] |
| EF03MA25 | Identificar, em eventos familiares aleatórios, todos os resultados possíveis, estimando os que têm maiores ou menores chances de ocorrência. | p. 289 | [VERIFICADO] |
| EF03MA28 | Realizar pesquisa envolvendo variáveis categóricas em um universo de até 50 elementos, organizar os dados coletados utilizando listas, tabelas simples ou de dupla entrada e representá-los em gráficos de colunas simples, com e sem uso de tecnologias digitais. | p. 289 | [VERIFICADO] |
| EF04MA11 | Identificar regularidades em sequências numéricas compostas por múltiplos de um número natural. | p. 291 | [VERIFICADO] |
| EF04MA14 | Reconhecer e mostrar, por meio de exemplos, que a relação de igualdade existente entre dois termos permanece quando se adiciona ou se subtrai um mesmo número a cada um desses termos. | p. 291 | [VERIFICADO] |
| EF04MA15 | Determinar o número desconhecido que torna verdadeira uma igualdade que envolve as operações fundamentais com números naturais. | p. 291 | [VERIFICADO] |
| EF04MA16 | Descrever deslocamentos e localização de pessoas e de objetos no espaço, por meio de malhas quadriculadas e representações como desenhos, mapas, planta baixa e croquis, empregando termos como direita e esquerda, mudanças de direção e sentido, intersecção, transversais, paralelas e perpendiculares. | p. 293 | [VERIFICADO] |
| EF04MA19 | Reconhecer simetria de reflexão em figuras e em pares de figuras geométricas planas e utilizá-la na construção de figuras congruentes, com o uso de malhas quadriculadas e de softwares de geometria. | p. 293 | [VERIFICADO] |
| EF04MA26 | Identificar, entre eventos aleatórios cotidianos, aqueles que têm maior chance de ocorrência, reconhecendo características de resultados mais prováveis, sem utilizar frações. | p. 293 | [VERIFICADO] |
| EF04MA28 | Realizar pesquisa envolvendo variáveis categóricas e numéricas e organizar dados coletados por meio de tabelas e gráficos de colunas simples ou agrupadas, com e sem uso de tecnologias digitais. | p. 293 | [VERIFICADO] |
| EF05MA09 | Resolver e elaborar problemas simples de contagem envolvendo o princípio multiplicativo, como a determinação do número de agrupamentos possíveis ao se combinar cada elemento de uma coleção com todos os elementos de outra coleção, por meio de diagramas de árvore ou por tabelas. | p. 295 | [VERIFICADO] |
| EF05MA10 | Concluir, por meio de investigações, que a relação de igualdade existente entre dois membros permanece ao adicionar, subtrair, multiplicar ou dividir cada um desses membros por um mesmo número, para construir a noção de equivalência. | p. 295 | [VERIFICADO] |
| EF05MA11 | Resolver e elaborar problemas cuja conversão em sentença matemática seja uma igualdade com uma operação em que um dos termos é desconhecido. | p. 295 | [VERIFICADO] |
| EF05MA14 | Utilizar e compreender diferentes representações para a localização de objetos no plano, como mapas, células em planilhas eletrônicas e coordenadas geográficas, a fim de desenvolver as primeiras noções de coordenadas cartesianas. | p. 297 | [VERIFICADO] |
| EF05MA15 | Interpretar, descrever e representar a localização ou movimentação de objetos no plano cartesiano (1º quadrante), utilizando coordenadas cartesianas, indicando mudanças de direção e de sentido e giros. | p. 297 | [VERIFICADO] |
| EF05MA22 | Apresentar todos os possíveis resultados de um experimento aleatório, estimando se esses resultados são igualmente prováveis ou não. | p. 297 | [VERIFICADO] |
| EF05MA25 | Realizar pesquisa envolvendo variáveis categóricas e numéricas, organizar dados coletados por meio de tabelas, gráficos de colunas, pictóricos e de linhas, com e sem uso de tecnologias digitais, e apresentar texto escrito sobre a finalidade da pesquisa e a síntese dos resultados. | p. 297 | [VERIFICADO] |

### Matemática – Anos Finais

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EF06MA04 | Construir algoritmo em linguagem natural e representá-lo por fluxograma que indique a resolução de um problema simples (por exemplo, se um número natural qualquer é par). | p. 301 | [VERIFICADO] |
| EF06MA16 | Associar pares ordenados de números a pontos do plano cartesiano do 1º quadrante, em situações como a localização dos vértices de um polígono. | p. 303 | [VERIFICADO] |
| EF06MA23 | Construir algoritmo para resolver situações passo a passo (como na construção de dobraduras ou na indicação de deslocamento de um objeto no plano segundo pontos de referência e distâncias fornecidas etc.). | p. 303 | [VERIFICADO] |
| EF06MA34 | Interpretar e desenvolver fluxogramas simples, identificando as relações entre os objetos representados (por exemplo, posição de cidades considerando as estradas que as unem, hierarquia dos funcionários de uma empresa etc.). | p. 305 | [VERIFICADO] |
| EF07MA05 | Resolver um mesmo problema utilizando diferentes algoritmos. | p. 307 | [VERIFICADO] |
| EF07MA06 | Reconhecer que as resoluções de um grupo de problemas que têm a mesma estrutura podem ser obtidas utilizando os mesmos procedimentos. | p. 307 | [VERIFICADO] |
| EF07MA07 | Representar por meio de um fluxograma os passos utilizados para resolver um grupo de problemas. | p. 307 | [VERIFICADO] |
| EF07MA14 | Classificar sequências em recursivas e não recursivas, reconhecendo que o conceito de recursão está presente não apenas na matemática, mas também nas artes e na literatura. | p. 307 | [VERIFICADO] |
| EF07MA15 | Utilizar a simbologia algébrica para expressar regularidades encontradas em sequências numéricas. | p. 307 | [VERIFICADO] |
| EF07MA21 | Reconhecer e construir figuras obtidas por simetrias de translação, rotação e reflexão, usando instrumentos de desenho ou softwares de geometria dinâmica e vincular esse estudo a representações planas de obras de arte, elementos arquitetônicos, entre outros. | p. 309 | [VERIFICADO] |
| EF07MA26 | Descrever, por escrito e por meio de um fluxograma, um algoritmo para a construção de um triângulo qualquer, conhecidas as medidas dos três lados. | p. 309 | [VERIFICADO] |
| EF07MA28 | Descrever, por escrito e por meio de um fluxograma, um algoritmo para a construção de um polígono regular (como quadrado e triângulo equilátero), conhecida a medida de seu lado. | p. 309 | [VERIFICADO] |
| EF07MA34 | Planejar e realizar experimentos aleatórios ou simulações que envolvem cálculo de probabilidades ou estimativas por meio de frequência de ocorrências. | p. 311 | [VERIFICADO] |
| EF08MA10 | Identificar a regularidade de uma sequência numérica ou figural não recursiva e construir um algoritmo por meio de um fluxograma que permita indicar os números ou as figuras seguintes. | p. 313 | [VERIFICADO] |
| EF08MA11 | Identificar a regularidade de uma sequência numérica recursiva e construir um algoritmo por meio de um fluxograma que permita indicar os números seguintes. | p. 313 | [VERIFICADO] |
| EF08MA16 | Descrever, por escrito e por meio de um fluxograma, um algoritmo para a construção de um hexágono regular de qualquer área, a partir da medida do ângulo central e da utilização de esquadros e compasso. | p. 315 | [VERIFICADO] |
| EF08MA18 | Reconhecer e construir figuras obtidas por composições de transformações geométricas (translação, reflexão e rotação), com o uso de instrumentos de desenho ou de softwares de geometria dinâmica. | p. 315 | [VERIFICADO] |
| EF08MA22 | Calcular a probabilidade de eventos, com base na construção do espaço amostral, utilizando o princípio multiplicativo, e reconhecer que a soma das probabilidades de todos os elementos do espaço amostral é igual a 1. | p. 315 | [VERIFICADO] |
| EF09MA15 | Descrever, por escrito e por meio de um fluxograma, um algoritmo para a construção de um polígono regular cuja medida do lado é conhecida, utilizando régua e compasso, como também softwares. | p. 319 | [VERIFICADO] |
| EF09MA16 | Determinar o ponto médio de um segmento de reta e a distância entre dois pontos quaisquer, dadas as coordenadas desses pontos no plano cartesiano, sem o uso de fórmulas, e utilizar esse conhecimento para calcular, por exemplo, medidas de perímetros e áreas de figuras planas construídas no plano. | p. 319 | [VERIFICADO] |
| EF09MA20 | Reconhecer, em experimentos aleatórios, eventos independentes e dependentes e calcular a probabilidade de sua ocorrência, nos dois casos. | p. 319 | [VERIFICADO] |

### Língua Portuguesa (instruções, procedimentos, regras)

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EF15LP05 | Planejar, com a ajuda do professor, o texto que será produzido, considerando a situação comunicativa, os interlocutores (quem escreve/para quem escreve); a finalidade ou o propósito (escrever para quê); a circulação (onde o texto vai circular); o suporte (qual é o portador do texto); a linguagem, organização e forma do texto e seu tema, pesquisando em meios impressos ou digitais, sempre que for preciso, informações necessárias à produção do texto, organizando em tópicos os dados e as fontes pesquisadas. | p. 95 | [VERIFICADO] |
| EF15LP08 | Utilizar software, inclusive programas de edição de texto, para editar e publicar os textos produzidos, explorando os recursos multissemióticos disponíveis. | p. 95 | [VERIFICADO] |
| EF01LP17 | Planejar e produzir, em colaboração com os colegas e com a ajuda do professor, listas, agendas, calendários, avisos, convites, receitas, instruções de montagem e legendas para álbuns, fotos ou ilustrações (digitais ou impressos), dentre outros gêneros do campo da vida cotidiana, considerando a situação comunicativa e o tema/assunto/ finalidade do texto. | p. 103 | [VERIFICADO] |
| EF01LP20 | Identificar e reproduzir, em listas, agendas, calendários, regras, avisos, convites, receitas, instruções de montagem e legendas para álbuns, fotos ou ilustrações (digitais ou impressos), a formatação e diagramação específica de cada um desses gêneros. | p. 105 | [VERIFICADO] |
| EF12LP04 | Ler e compreender, em colaboração com os colegas e com a ajuda do professor ou já com certa autonomia, listas, agendas, calendários, avisos, convites, receitas, instruções de montagem (digitais ou impressos), dentre outros gêneros do campo da vida cotidiana, considerando a situação comunicativa e o tema/assunto do texto e relacionando sua forma de organização à sua finalidade. | p. 103 | [VERIFICADO] |
| EF12LP06 | Planejar e produzir, em colaboração com os colegas e com a ajuda do professor, recados, avisos, convites, receitas, instruções de montagem, dentre outros gêneros do campo da vida cotidiana, que possam ser repassados oralmente por meio de ferramentas digitais, em áudio ou vídeo, considerando a situação comunicativa e o tema/assunto/finalidade do texto. | p. 103 | [VERIFICADO] |
| EF02LP17 | Identificar e reproduzir, em relatos de experiências pessoais, a sequência dos fatos, utilizando expressões que marquem a passagem do tempo (“antes”, “depois”, “ontem”, “hoje”, “amanhã”, “outro dia”, “antigamente”, “há muito tempo” etc.), e o nível de informatividade necessário. | p. 105 | [VERIFICADO] |
| EF03LP11 | Ler e compreender, com autonomia, textos injuntivos instrucionais (receitas, instruções de montagem etc.), com a estrutura própria desses textos (verbos imperativos, indicação de passos a ser seguidos) e mesclando palavras, imagens e recursos gráficovisuais, considerando a situação comunicativa e o tema/assunto do texto. | p. 119 | [VERIFICADO] |
| EF03LP14 | Planejar e produzir textos injuntivos instrucionais, com a estrutura própria desses textos (verbos imperativos, indicação de passos a ser seguidos) e mesclando palavras, imagens e recursos gráfico-visuais, considerando a situação comunicativa e o tema/ assunto do texto. | p. 121 | [VERIFICADO] |
| EF03LP16 | Identificar e reproduzir, em textos injuntivos instrucionais (receitas, instruções de montagem, digitais ou impressos), a formatação própria desses textos (verbos imperativos, indicação de passos a ser seguidos) e a diagramação específica dos textos desses gêneros (lista de ingredientes ou materiais e instruções de execução – "modo de fazer"). | p. 123 | [VERIFICADO] |
| EF04LP12 | Assistir, em vídeo digital, a programa infantil com instruções de montagem, de jogos e brincadeiras e, a partir dele, planejar e produzir tutoriais em áudio ou vídeo. | p. 121 | [VERIFICADO] |
| EF04LP13 | Identificar e reproduzir, em textos injuntivos instrucionais (instruções de jogos digitais ou impressos), a formatação própria desses textos (verbos imperativos, indicação de passos a ser seguidos) e formato específico dos textos orais ou escritos desses gêneros (lista/ apresentação de materiais e instruções/passos de jogo). | p. 123 | [VERIFICADO] |
| EF05LP09 | Ler e compreender, com autonomia, textos instrucional de regras de jogo, dentre outros gêneros do campo da vida cotidiana, de acordo com as convenções do gênero e considerando a situação comunicativa e a finalidade do texto. | p. 119 | [VERIFICADO] |
| EF05LP12 | Planejar e produzir, com autonomia, textos instrucionais de regras de jogo, dentre outros gêneros do campo da vida cotidiana, de acordo com as convenções do gênero e considerando a situação comunicativa e a finalidade do texto. | p. 121 | [VERIFICADO] |

### Geografia (localização, mapas, referenciais)

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EF01GE08 | Criar mapas mentais e desenhos com base em itinerários, contos literários, histórias inventadas e brincadeiras. | p. 371 | [VERIFICADO] |
| EF01GE09 | Elaborar e utilizar mapas simples para localizar elementos do local de vivência, considerando referenciais espaciais (frente e atrás, esquerda e direita, em cima e embaixo, dentro e fora) e tendo o corpo como referência. | p. 371 | [VERIFICADO] |
| EF02GE10 | Aplicar princípios de localização e posição de objetos (referenciais espaciais, como frente e atrás, esquerda e direita, em cima e embaixo, dentro e fora) por meio de representações espaciais da sala de aula e da escola. | p. 373 | [VERIFICADO] |
| EF03GE07 | Reconhecer e elaborar legendas com símbolos de diversos tipos de representações em diferentes escalas cartográficas. | p. 375 | [VERIFICADO] |
| EF04GE09 | Utilizar as direções cardeais na localização de componentes físicos e humanos nas paisagens rurais e urbanas. | p. 377 | [VERIFICADO] |
| EF04GE10 | Comparar tipos variados de mapas, identificando suas características, elaboradores, finalidades, diferenças e semelhanças. | p. 377 | [VERIFICADO] |

### Ciências e História (tecnologia, circuitos, máquinas, comunicação)

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EF04CI09 | Identificar os pontos cardeais, com base no registro de diferentes posições relativas do Sol e da sombra de uma vara (gnômon). | p. 339 | [VERIFICADO] |
| EF05CI13 | Projetar e construir dispositivos para observação à distância (luneta, periscópio etc.), para observação ampliada de objetos (lupas, microscópios) ou para registro de imagens (máquinas fotográficas) e discutir usos sociais desses dispositivos. | p. 341 | [VERIFICADO] |
| EF07CI01 | Discutir a aplicação, ao longo da história, das máquinas simples e propor soluções e invenções para a realização de tarefas mecânicas cotidianas. | p. 347 | [VERIFICADO] |
| EF07CI06 | Discutir e avaliar mudanças econômicas, culturais e sociais, tanto na vida cotidiana quanto no mundo do trabalho, decorrentes do desenvolvimento de novos materiais e tecnologias (como automação e informatização). | p. 347 | [VERIFICADO] |
| EF07CI11 | Analisar historicamente o uso da tecnologia, incluindo a digital, nas diferentes dimensões da vida humana, considerando indicadores ambientais e de qualidade de vida. | p. 347 | [VERIFICADO] |
| EF08CI02 | Construir circuitos elétricos com pilha/bateria, fios e lâmpada ou outros dispositivos e compará-los a circuitos elétricos residenciais. | p. 349 | [VERIFICADO] |
| EF09CI05 | Investigar os principais mecanismos envolvidos na transmissão e recepção de imagem e som que revolucionaram os sistemas de comunicação humana. | p. 351 | [VERIFICADO] |
| EF04HI08 | Identificar as transformações ocorridas nos meios de comunicação (cultura oral, imprensa, rádio, televisão, cinema, internet e demais tecnologias digitais de informação e comunicação) e discutir seus significados para os diferentes grupos ou estratos sociais. | p. 413 | [VERIFICADO] |
| EF05HI06 | Comparar o uso de diferentes linguagens e tecnologias no processo de comunicação e avaliar os significados sociais, políticos e culturais atribuídos a elas. | p. 415 | [VERIFICADO] |
| EF09HI33 | Analisar as transformações nas relações políticas locais e globais geradas pelo desenvolvimento das tecnologias digitais de informação e comunicação. | p. 433 | [VERIFICADO] |

### Arte

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EF15AR16 | Explorar diferentes formas de registro musical não convencional (representação gráfica de sons, partituras criativas etc.), bem como procedimentos e técnicas de registro em áudio e audiovisual, e reconhecer a notação musical convencional. | p. 203 | [VERIFICADO] |
| EF15AR24 | Caracterizar e experimentar brinquedos, brincadeiras, jogos, danças, canções e histórias de diferentes matrizes estéticas e culturais. | p. 203 | [VERIFICADO] |
| EF15AR26 | Explorar diferentes tecnologias e recursos digitais (multimeios, animações, jogos eletrônicos, gravações em áudio e vídeo, fotografia, softwares etc.) nos processos de criação artística. | p. 203 | [VERIFICADO] |
| EF69AR35 | Identificar e manipular diferentes tecnologias e recursos digitais para acessar, apreciar, produzir, registrar e compartilhar práticas e repertórios artísticos, de modo reflexivo, ético e responsável. | p. 211 | [VERIFICADO] |

### Educação Física (jogos, estratégias, jogos eletrônicos)

| Código | Texto literal | Pág. | Status |
|---|---|---|---|
| EF12EF01 | Experimentar, fruir e recriar diferentes brincadeiras e jogos da cultura popular presentes no contexto comunitário e regional, reconhecendo e respeitando as diferenças individuais de desempenho dos colegas. | p. 227 | [VERIFICADO] |
| EF12EF02 | Explicar, por meio de múltiplas linguagens (corporal, visual, oral e escrita), as brincadeiras e os jogos populares do contexto comunitário e regional, reconhecendo e valorizando a importância desses jogos e brincadeiras para suas culturas de origem. | p. 227 | [VERIFICADO] |
| EF12EF03 | Planejar e utilizar estratégias para resolver desafios de brincadeiras e jogos populares do contexto comunitário e regional, com base no reconhecimento das características dessas práticas. | p. 227 | [VERIFICADO] |
| EF35EF01 | Experimentar e fruir brincadeiras e jogos populares do Brasil e do mundo, incluindo aqueles de matriz indígena e africana, e recriá-los, valorizando a importância desse patrimônio histórico cultural. | p. 229 | [VERIFICADO] |
| EF35EF02 | Planejar e utilizar estratégias para possibilitar a participação segura de todos os alunos em brincadeiras e jogos populares do Brasil e de matriz indígena e africana. | p. 229 | [VERIFICADO] |
| EF67EF01 | Experimentar e fruir, na escola e fora dela, jogos eletrônicos diversos, valorizando e respeitando os sentidos e significados atribuídos a eles por diferentes grupos sociais e etários. | p. 233 | [VERIFICADO] |

## 4. Tabela de cruzamentos propostos [PROPOSTA]

Interpretação desta pesquisa: onde cada conceito computacional encontra suporte em códigos reais da BNCC e do CIEB. Os códigos são [VERIFICADOS] quanto à existência (ver seções 2-3 e `cieb-sbc-referenciais.md`); a ASSOCIAÇÃO conceito-código é [PROPOSTA] e deve passar por revisão do `revisor-bncc`. Atenção: a BNCC original não tem habilidade de codificação binária, redes ou segurança; esses temas só se sustentam com BNCC Computação (outro arquivo) ou CIEB.

| Conceito computacional | Pré-escola (EI03/EI02) | Anos Iniciais (EF01-05) | Anos Finais (EF06-09) | CIEB (códigos próprios) |
|---|---|---|---|---|
| Sequenciamento / algoritmo (passo a passo) | EI03ET07, EI03EF04, EI02ET06 | EF01MA16, EF02LP17, EF03LP14, EF04LP13, EF05LP12, EF04MA16 | EF06MA23, EF06MA04, EF07MA07, EF07MA26 | PCEIAL01, PC01AL01, PC02AL02 |
| Padrões / reconhecimento de padrões | EI03ET05, EI03ET01, EI03EF02 | EF01MA10, EF02MA10, EF02MA11, EF03MA10, EF04MA11 | EF07MA14, EF07MA15, EF08MA10, EF08MA11 | PCEIRP01, PC04RP01 |
| Repetição (loops) | EI03EF02, EI03CG03 | EF02MA09, EF02MA10, EF03MA10 | EF08MA10, EF08MA11 | PC02AL01, PC04RP01, PC05AL01 |
| Condicionais / acaso (se… então) | EI03ET02, EI01ET02 | EF01MA20, EF02MA21, EF03MA25, EF04MA26 | EF06MA34, EF07MA34 | PC04AL01, PC06AL01 |
| Decomposição | EI03EF04, EI03ET04 | EF01MA07 (compor/decompor número, só analogia), EF05MA09 | EF07MA06, EF07MA07 | PCEIDE01, PC01DE01 |
| Depuração (testar e corrigir) | EI03ET02, EI03CG02 | EF12EF03, EF35EF08 (estratégias para desafios; analogia fraca) | EF07MA05 | PC06AL02 |
| Abstração / classificação | EI03ET05, EI03ET01, EI03ET03 | EF01MA09, EF02MA15 | EF06MA20, EF07MA06 | PCEIAB01, PC03AB03 |
| Localização e orientação espacial (base de trilhas e robô) | EI02ET04, EI03ET07 | EF01MA11, EF01MA12, EF02MA12, EF02MA13, EF03MA12, EF04MA16, EF05MA14, EF05MA15, EF01GE09, EF02GE10, EF04GE09 | EF06MA16, EF07MA19 | (sem equivalente direto) |
| Lógica / igualdade / valores desconhecidos | EI03ET05 | EF03MA11, EF04MA14, EF04MA15, EF05MA10, EF05MA11 | EF06MA14 | PC02AL03, PC04AL01 |
| Dados, tabelas, código e representação | EI03ET04, EI03ET08 | EF01MA01 (número como código), EF01MA21, EF01MA22, EF02MA23, EF03MA28, EF04MA28 | EF06MA31, EF06MA33 | TDEIRD01, TD01RD01, TD02RD01 |
| Instruções, procedimentos e regras (texto injuntivo) | EI03EF06, EI03EF04 | EF01LP17, EF01LP20, EF12LP06, EF03LP11, EF03LP14, EF04LP12, EF05LP09, EF05LP12 | — | PC01AL01 |
| Corpo, jogo e cooperação (robô humano, trilhas no chão) | EI03CG01, EI03CG02, EI03CG03, EI03EO03, EI03EO07 | EF12EF01, EF12EF03, EF35EF01, EF35EF02 | EF67EF01 | PCEIAL01 |
| Binário, redes, segurança, cidadania digital | (lacuna na BNCC-EI; só EI01EF07 cita tablet) | (lacuna; EF15LP08 usa software de edição) | EF09CI05, EF09HI33, EF07CI11 | TD04RD01, TDEICR01, CD01CD01, CD02CD02, CD05CD01 |

## 5. Cuidados de uso
- Verbos: a habilidade manda no que a criança FAZ. `EF01MA10` pede *descrever elementos ausentes* num padrão; uma folha de 'colorir o padrão' não a cumpre.
- Várias associações de depuração/condicional em anos iniciais são analogias (marcadas acima); preferir a BNCC Computação para esses conceitos.
- Limitação: habilidades que atravessam quebra de página podem ter ficado truncadas; o extrator só aceita texto cujo início bate com o modo raw e avisa se não termina em pontuação (1 aviso no PDF inteiro, EF67LP27, não utilizado).

---
# CIEB, SBC e outros referenciais brasileiros

**Convenções**: [VERIFICADO] = baixado e conferido no texto do PDF (`research/fontes-pdf/cieb-sbc/`); [NÃO VERIFICADO] = só visto em resultado de busca / HEAD HTTP, conteúdo não lido.

## 1. CIEB: Currículo de Referência em Tecnologia e Computação (Educação Infantil ao Ensino Fundamental)

- Documento: RAABE, BRACKMANN, CAMPOS. *Currículo de referência em tecnologia e computação: da educação infantil ao ensino fundamental*. São Paulo: CIEB, 2018 (2ª edição web, nov/2020, 104 p.).
- Obtido via Internet Archive (snapshot 2024-12-02 do link oficial `https://curriculo.cieb.net.br/assets/docs/Curriculo-de-referencia_EI-e-EF_2a-edicao_web.pdf`); o site `curriculo.cieb.net.br` respondeu 503 durante a pesquisa. Cópia idêntica em 104 p. no repositório da UEL (`projetos.uel.br/bibliotecacomum/bc-texto/obras/2021pack1089.pdf`).
- **Licença: CC BY-NC 4.0** (p. 2 do PDF). Uso comercial dos textos das habilidades exige cautela: no produto, citar apenas o código e o nome da habilidade com atribuição, parafrasear, e não reproduzir práticas/avaliações do CIEB em massa. Confirmar com o CIEB antes de uso comercial literal. [ALERTA]
- Estrutura (p. 16-21 do PDF): **3 eixos** (Cultura Digital, Tecnologia Digital, Pensamento Computacional), **10 conceitos**, **147 habilidades**. Conceitos: CD = Letramento Digital (LD), Cidadania Digital (CD), Tecnologia e Sociedade (TS); TD = Representação de Dados (RD), Hardware e Software (HS), Comunicação e Redes (CR); PC = Abstração (AB), Algoritmos (AL), Decomposição (DE), Reconhecimento de Padrões (RP).
- **Códigos próprios** (p. 20 do doc impresso): eixo + ano + conceito + número, ex. `PC03AB01`, `CD07TS02`; Educação Infantil usa `EI` no lugar do ano (ex. `PCEIAL01`). Cada habilidade traz práticas (plugadas e desplugadas), o que observar na criança, níveis de adoção de tecnologia (escola/docente), materiais e **alinhamento com habilidades EI/EF da BNCC e competências gerais** (CG01…CG10).
- O CIEB afirma: "diversas práticas sugeridas são desplugadas" e "todas as práticas desplugadas podem ser realizadas por escolas de nível emergente" (p. 23-24 impresso); o eixo Pensamento Computacional pede muitas vezes docente de nível avançado, o que justifica material de professor autoexplicativo [PROPOSTA].

### 1.1 Educação Infantil (10 habilidades, literais)

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| CDEILD01 | Compreender o conceito de interface | p. 27 | [VERIFICADO] |
| CDEICD01 | Explorar as diferenças do mundo digital e real | p. 27 | [VERIFICADO] |
| CDEITS01 | Reconhecer as diferenças entre os objetos dotados ou não de fonte de energia | p. 27 | [VERIFICADO] |
| TDEIRD01 | Identificar e discutir a presença de códigos em objetos do cotidiano | p. 28 | [VERIFICADO] |
| TDEIHS01 | Compreender o conceito de computador e identificar dispositivos que são computadores | p. 28 | [VERIFICADO] |
| TDEICR01 | Compreender os conceitos de internet e de transmissão de dados entre máquinas | p. 29 | [VERIFICADO] |
| PCEIAB01 | Identificar informações importantes e descartar informações irrelevantes | p. 30 | [VERIFICADO] |
| PCEIAL01 | Compreender o conceito de algoritmo como uma sequência de passos ou instruções, percebendo que existem diferentes algoritmos para resolver um mesmo problema | p. 30 | [VERIFICADO] |
| PCEIDE01 | Compreender o conceito de decomposição utilizando brinquedos | p. 31 | [VERIFICADO] |
| PCEIRP01 | Identificar padrões em um conjunto de objetos ou sons | p. 31 | [VERIFICADO] |

Alinhamentos BNCC-EI declarados pelo CIEB (p. 27-31 do PDF) [VERIFICADO por leitura do layout]: CDEILD01 → EI03ET02, EI03CG05; CDEICD01 → EI03CG05; CDEITS01, TDEIHS01, TDEIRD01, PCEIAB01 → EI03ET01; PCEIAL01 → EI03ET04; PCEIDE01 e PCEIRP01 → EI03ET01, EI03ET05 (TDEICR01 não conferido). Observação [PROPOSTA]: o alinhamento do CIEB para algoritmos na EI é frágil (só EI03ET04); reforçar com EI03ET07, EI03EF04 e a BNCC Computação.

### 1.2 Pensamento Computacional, Anos Iniciais (1º ao 5º)

**1º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC01AB01 | Compreender que os computadores não têm inteligência e apenas realizam o que é programado | p. 35 | [VERIFICADO] |
| PC01AL01 | Compreender o conceito de algoritmo como uma sequência de passos ou instruções identificados por meio de símbolos, sinais ou imagens, e entender que eles são executados e verificados por meio da depuração. | p. 35 | [VERIFICADO] |
| PC01DE01 | Exercitar a decomposição, por meio da quebra de atividades rotineiras em diversos passos ou instruções | p. 36 | [VERIFICADO] |
| PC01RP01 | Identificar os tipos de softwares existentes | p. 36 | [VERIFICADO] |

**2º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC02AB01 | Reconhecer os diferentes tipos de dados | p. 42 | [VERIFICADO] |
| PC02AL01 | Compreender o uso de repetição com número fixo de iterações | p. 42 | [VERIFICADO] |
| PC02AL02 | Escrever algoritmos simples em português estruturado | p. 43 | [VERIFICADO] |
| PC02AL03 | Compreender o que são operações relacionais | p. 43 | [VERIFICADO] |
| PC02DE01 | Decompor, identificar e explicar a função das partes e sensores encontrados em dispositivos digitais e seus usos em algoritmos | p. 44 | [VERIFICADO] |
| PC02RP01 | Identificar, entender e explicar em que situações o computador pode ou não ser utilizado para solucionar um problema | p. 44 | [VERIFICADO] |

**3º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC03AB01 | Compreender a distinção entre dado e informação, representando-os de maneiras alternativas (números, instruções ou imagem) | p. 51 | [VERIFICADO] |
| PC03AB02 | Entender que o computador utiliza números binários para representar todos os dados | p. 51 | [VERIFICADO] |
| PC03AB03 | Criar diagramas/fluxogramas para expressar soluções de um problema ou facilitar sua compreensão | p. 52 | [VERIFICADO] |
| PC03AL01 | Descrever os algoritmos de operações aritméticas simples sua compreensão | p. 52 | [VERIFICADO] |
| PC03AL02 | Compreender o conceito de variável e usar algoritmos para modificar seus valores | p. 53 | [VERIFICADO] |
| PC03DE01 | Decompor um algoritmo em processos menores para representação em diagramas (vide PC03AB03) | p. 53 | [VERIFICADO] |
| PC03RP01 | Identificar e propor novas maneiras de interação ou interface (entrada e saída) em dispositivos computacionais | p. 54 | [VERIFICADO] |
| PC03RP02 | Prever o resultado de algoritmos e identificar padrões de entrada/saída | p. 55 | [VERIFICADO] |

**4º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC04AB01 | Entender que cada letra, número ou símbolo é representado por um padrão de caracteres | p. 61 | [VERIFICADO] |
| PC04AB02 | Compreender que dados podem ser estruturados em tabelas para torná-los úteis e mais fáceis de manipular | p. 61 | [VERIFICADO] |
| PC04AL01 | Executar algoritmos simples, em português estruturado, que contenham decisões que utilizam operadores relacionais e lógicos | p. 61 | [VERIFICADO] |
| PC04AL02 | Compreender o conceito de vetores e matrizes bidimensionais | p. 62 | [VERIFICADO] |
| PC04DE01 | Classificar dispositivos digitais de acordo com suas características, usos ou funcionalidades | p. 62 | [VERIFICADO] |
| PC04RP01 | Identificar semelhanças e diferenças em situações que se repetem e aplicar iteração em um conjunto de passos ou instruções. | p. 62 | [VERIFICADO] |

**5º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC05AB01 | Conhecer representações concretas para listas, filas e pilhas | p. 68 | [VERIFICADO] |
| PC05AB02 | Entender que alguns problemas não podem ser resolvidos com computadores | p. 69 | [VERIFICADO] |
| PC05AL01 | Conhecer e utilizar algoritmos com repetições | p. 69 | [VERIFICADO] |
| PC05DE01 | Identificar e decompor operandos, operações e prioridades em expressões aritmética | p. 70 | [VERIFICADO] |
| PC05RP01 | Reconhecer um padrão em um algoritmo e converter em uma função sem retorno | p. 70 | [VERIFICADO] |

### 1.3 Mundo Digital (TD) e Cultura Digital (CD), Anos Iniciais

**1º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| CD01CD01 | Reconhecer as indicações de faixa etária no meio digital e aprender a proteger sua identidade | p. 32 | [VERIFICADO] |
| CD01LD01 | Reconhecer e explorar tecnologias digitais | p. 32 | [VERIFICADO] |
| CD01TS01 | Identificar a presença da tecnologia no cotidiano | p. 32 | [VERIFICADO] |
| TD01CR01 | Utilizar a internet para acessar informações | p. 34 | [VERIFICADO] |
| TD01HS01 | Compreender os conceitos de hardware e software | p. 33 | [VERIFICADO] |
| TD01RD01 | Classificar objetos que contêm códigos usando diferentes critérios | p. 33 | [VERIFICADO] |

**2º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| CD02CD01 | Reconhecer e analisar a apropriação da tecnologia pela família e pelos alunos no dia a dia | p. 38 | [VERIFICADO] |
| CD02CD02 | Analisar trilhas de impressões em meio digital e reconhecer os riscos do compartilhamento de informações pessoais | p. 38 | [VERIFICADO] |
| CD02LD01 | Interagir com as diferentes mídias | p. 37 | [VERIFICADO] |
| CD02LD02 | Produzir textos curtos em meio digital | p. 37 | [VERIFICADO] |
| CD02TS01 | Realizar pesquisas na internet | p. 39 | [VERIFICADO] |
| TD02CR01 | Compreender o funcionamento de um mecanismo de busca da internet | p. 41 | [VERIFICADO] |
| TD02HS01 | Compreender o conceito de periférico como dispositivo de hardware | p. 40 | [VERIFICADO] |
| TD02HS02 | Compreender o conceito de aplicativos como diferentes tipos de software | p. 40 | [VERIFICADO] |
| TD02RD01 | Construir um sistema de representação de informações | p. 39 | [VERIFICADO] |

**3º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| CD03CD01 | Apresentar julgamento apropriado quando da navegação em sites diversos | p. 46 | [VERIFICADO] |
| CD03CD02 | Compreender as trilhas de impressões deixadas em jogos on-line pelas pessoas, bem como os riscos de crimes virtuais envolvidos nessas experiências | p. 47 | [VERIFICADO] |
| CD03LD01 | Investigar e experimentar novos formatos de leitura da realidade | p. 45 | [VERIFICADO] |
| CD03LD02 | Pesquisar, acessar e reter informações de diferentes fontes digitais para autoria de documentos | p. 45 | [VERIFICADO] |
| CD03LD03 | Usar softwares educacionais e recursos educacionais abertos | p. 46 | [VERIFICADO] |
| CD03TS01 | Relacionar o uso da tecnologia com as questões socioeconômicas, locais e regionais | p. 47 | [VERIFICADO] |
| TD03CR01 | Compreender a diferença entre redes sem fio e cabeadas quanto ao tráfego de informações | p. 50 | [VERIFICADO] |
| TD03CR02 | Compreender noções sobre a formação das URLs (endereços de internet) | p. 50 | [VERIFICADO] |
| TD03HS01 | Identificar os componentes de um dispositivo computacional classificando-os em entrada, processamento e saída | p. 49 | [VERIFICADO] |
| TD03HS02 | Identificar a presença de memória nos dispositivos computacionais | p. 49 | [VERIFICADO] |
| TD03RD01 | Caracterizar diferentes formatos de informação: número, texto, imagem, áudio e vídeo | p. 48 | [VERIFICADO] |
| TD03RD02 | Compreender o conceito de arquivo | p. 48 | [VERIFICADO] |

**4º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| CD04CD01 | Demonstrar uma postura apropriada nas atividades de coleta, transferência, guarda e uso de dados, considerando suas fontes | p. 57 | [VERIFICADO] |
| CD04CD02 | Selecionar e visualizar vídeos disponíveis na internet | p. 58 | [VERIFICADO] |
| CD04LD01 | Agregar diferentes conhecimentos para explorar linguagens midiáticas | p. 56 | [VERIFICADO] |
| CD04LD02 | Usar recursos midiáticos para agrupar informações para apresentações | p. 56 | [VERIFICADO] |
| CD04LD03 | Usar simuladores educacionais | p. 57 | [VERIFICADO] |
| CD04TS01 | Expressar-se usando tecnologias | p. 58 | [VERIFICADO] |
| CD04TS02 | Refletir sobre os direitos autorais | p. 58 | [VERIFICADO] |
| TD04CR01 | Compreender o tráfego de informações e o conceito de largura de banda | p. 60 | [VERIFICADO] |
| TD04HS01 | Identificar componentes fundamentais do computador: Processador e Memória | p. 60 | [VERIFICADO] |
| TD04HS02 | Distinguir memória volátil (RAM) e memória persistente | p. 60 | [VERIFICADO] |
| TD04RD01 | Conhecer o sistema de numeração binário | p. 59 | [VERIFICADO] |
| TD04RD02 | Compreender o conceito de bit e byte | p. 59 | [VERIFICADO] |
| TD04RD03 | Compreender que as informações digtais são representadas em bytes | p. 59 | [VERIFICADO] |

**5º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| CD05CD01 | Distinguir informações verdaderias e falsas, conteúdos bons dos prejudiciais, e conteúdos confiáveis | p. 64 | [VERIFICADO] |
| CD05CD02 | Citar fontes e materiais utilizados, levando em consideração o respeito à privacidade dos usuários e as restrições pertinentes | p. 64 | [VERIFICADO] |
| CD05CD03 | Refletir sobre os jogos on-line e reconhecer os perigos do uso de dados pessoais | p. 64 | [VERIFICADO] |
| CD05LD01 | Utilizar compactadores de arquivos | p. 63 | [VERIFICADO] |
| CD05LD02 | Integrar os diferentes formatos de arquivos | p. 63 | [VERIFICADO] |
| CD05LD03 | Experimentar as mídias digitais e suas convergências | p. 63 | [VERIFICADO] |
| CD05TS01 | Expressar-se crítica e criativamente na compreensão das mudanças tecnológicas no mundo do trabalho e sobre a evolução da sociedade. | p. 65 | [VERIFICADO] |
| TD05CR01 | Realizar pesquisas avançadas na internet | p. 66 | [VERIFICADO] |
| TD05CR02 | Compreender os critérios de ordenação dos resultados de buscadores da internet | p. 67 | [VERIFICADO] |
| TD05HS01 | Conhecer sistemas operacionais | p. 66 | [VERIFICADO] |
| TD05RD01 | Conhecer as medidas usuais de informação digital (byte, Kilobyte, Megabyte, Terabyte) | p. 65 | [VERIFICADO] |

### 1.4 Anos Finais (6º ao 9º): só Pensamento Computacional

**6º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC06AB01 | Interpretar um algoritmo em pseudolinguagem e transpor para uma linguagem de programação visual e vice-versa | p. 76 | [VERIFICADO] |
| PC06AL01 | Experienciar e construir algoritmos com desvios condicionais utilizando uma linguagem de programação visual (blocos) | p. 76 | [VERIFICADO] |
| PC06AL02 | Encontrar e solucionar problemas em programas (depurar) utilizando uma linguagem de programação visual (blocos) | p. 77 | [VERIFICADO] |
| PC06DE01 | Identificar e categorizar elementos que compõem a interface de um ambiente de programação visual (menus, botões, painéis etc.) | p. 77 | [VERIFICADO] |
| PC06RP01 | Identificar padrões de instruções que se repetem em um algoritmo e utilizar um módulo ou função para representar estas instruções | p. 78 | [VERIFICADO] |

**7º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC07AB01 | Conhecer o conceito de grafo e identificar instâncias do mundo real e digital que podem ser representadas por um grafo | p. 83 | [VERIFICADO] |
| PC07AB02 | Identificar o uso da recursão nas diferentes áreas (artes, literatura, matemática etc.) | p. 83 | [VERIFICADO] |
| PC07AL01 | Experienciar e construir diferentes algoritmos com repetições, utilizando uma linguagem de programação textual, identificando as semelhanças com a linguagem de programação visual (blocos) | p. 84 | [VERIFICADO] |
| PC07DE01 | Compreender que a automatização de um problema é composta pela definição dos dados (representação abstrata da realidade) e do processo (algoritmo) | p. 84 | [VERIFICADO] |
| PC07RP01 | Identificar elementos que se repetem em diferentes softwares e compreender a modularização ou reuso de algoritmos | p. 85 | [VERIFICADO] |

**8º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC08AB01 | Interpretar um algoritmo em linguagem natural e convertê-lo em linguagem de programação | p. 91 | [VERIFICADO] |
| PC08AB02 | Conhecer os algoritmos de pesquisa em dados | p. 91 | [VERIFICADO] |
| PC08AL01 | Experimentar a construção de algoritmos de média complexidade utilizando uma linguagem de programação textual | p. 92 | [VERIFICADO] |
| PC08AL02 | Usar e manipular estruturas de dados diversas | p. 92 | [VERIFICADO] |
| PC08DE01 | Compreender o conceito de execução concorrente e paralelela, identificando algoritmos que podem ser executadas simultaneamente | p. 93 | [VERIFICADO] |
| PC08RP01 | Entender a importância da identificação de padões (redundâncias) para a compressão de dados | p. 93 | [VERIFICADO] |

**9º ano**

| Código CIEB | Habilidade (literal) | Pág. PDF | Status |
|---|---|---|---|
| PC09AB01 | Compreender e identificar em um algoritmo a necessidade de utilizar a recursividade para solucionar um problema | p. 98 | [VERIFICADO] |
| PC09AL01 | Desenvolver algoritmos que utilizem recursão, compreendendo os efeitos do escopo de uma variável | p. 98 | [VERIFICADO] |
| PC09DE01 | Compreender o que são programas modulares e por que incentivar sua reusabilidade, inclusive utilizando orientação a objetos | p. 99 | [VERIFICADO] |
| PC09RP01 | Compreender que existem diferentes linguagens de programação e encontrar elementos comuns entre elas | p. 99 | [VERIFICADO] |

As habilidades TD/CD dos anos finais (147 no total) estão em `research/bncc/_dados/cieb_codigos.json`.

## 2. SBC: Diretrizes para ensino de Computação na Educação Básica (2019)
- Fontes baixadas: Relatório Técnico nº 001/2019 (26 p.) `https://books-sol.sbc.org.br/index.php/sbc/catalog/download/60/263/505?inline=1`; versão 'Revisão 1' (jan/2019) `https://www.sbc.org.br/wp-content/uploads/2024/07/DiretrizesSBC-ComputacaoNaEducacaoBasica.pdf`; página oficial `https://www.sbc.org.br/educacao/diretrizes-para-ensino-de-computacao-na-educacao-basica` [NÃO VERIFICADO: página não lida].
- Eixos: Pensamento Computacional, Mundo Digital (pilares codificação, processamento, distribuição) e Cultura Digital. **Não tem códigos de habilidade** e **não cobre Educação Infantil** (a busca por 'infantil' nos dois PDFs retorna zero ocorrências) [VERIFICADO]. Cobre EF (1º-9º) e Ensino Médio. A descrição de Cultura Digital é baseada no CIEB.
- Competências específicas da Computação (5) estão na seção 3 do RT (p. 6 do PDF).

> Nos Anos Iniciais devem ser trabalhados conceitos relacionados às estruturas abstratas necessárias à resolução de problemas no eixo de Pensamento Computacional.
> — [V:SBC p.10]

> Devem dominar as principais operações para a construção de algoritmos (composição sequencial, seleção e repetição) e ter noções de técnicas de decomposição de problemas.
> — [V:SBC p.10]

> O essencial, nesta etapa, é que os conceitos sejam dominados através de experiências concretas, que permitirão ao estudante construir modelos mentais para as abstrações computacionais
> — [V:SBC p.10]

> é muito importante que o Pensamento Computacional seja trabalhado (pelo menos inicialmente) de forma desplugada (sem o uso de computadores) nos Anos Iniciais.
> — [V:SBC p.10]

### 2.1 Habilidades SBC, 1º ao 4º ano (selecionadas, literais, sem código)

**1º ano**

> Organizar objetos concretos de maneira lógica utilizando diferentes características (por exemplo: cor, tamanho, forma, texturas, detalhes, etc.).
> — [V:SBC p.11]

> Compreender a definição de algoritmos resolvendo problemas passo-a-passo (exemplos: construção de origamis, orientação espacial, execução de uma receita, etc.)
> — [V:SBC p.11]

> Representar informação usando símbolos ou códigos escolhidos
> — [V:SBC p.11]

**2º ano**

> Identificar padrões de comportamento (exemplos: jogar jogos, rotinas do dia-a-dia, etc.).
> — [V:SBC p.12]

> Definir e simular algoritmos (descritos em linguagem natural ou pictográfica) construídos como sequências e repetições simples de um conjunto de instruções básicas (avance, vire à direita, vire à esquerda, etc.).
> — [V:SBC p.12]

> Compreender que máquinas executam instruções, criar diferentes conjuntos de instruções e construir programas simples com elas.
> — [V:SBC p.12]

**3º ano**

> Definir e executar algoritmos que incluam sequências, repetições simples (iteração definida) e seleções (descritos em linguagem natural e/ou pictográfica) para realizar uma tarefa, de forma independente e em colaboração.
> — [V:SBC p.13]

> Compreender o conjunto dos valores verdade e as operações básicas sobre eles (operações lógicas).
> — [V:SBC p.13]

**4º ano**

> Simular, analisar e depurar algoritmos incluindo sequências, seleções e repetições, e também algoritmos utilizando estruturas de dados estáticas
> — [V:SBC p.14]

## 3. Outros referenciais
| Referencial | URL | O que acrescenta | Códigos próprios | Status |
|---|---|---|---|---|
| BNCC Computação (Parecer CNE/CEB 2/2022; Resolução CNE/CEB 1/2022) | https://www.gov.br/mec/pt-br/escolas-conectadas/AnexoaoParecerCNECEBn22022BNCCComputao.pdf | Norma oficial; inclui Educação Infantil (códigos `EI03CO..`) e 3 eixos | Sim (`…CO…`) | [NÃO VERIFICADO neste arquivo: HTTP 403 ao baixar; extração é de outro agente] |
| Currículo da Cidade/SP: Tecnologias para Aprendizagem (2017/2024) | https://acervodigital.sme.prefeitura.sp.gov.br/wp-content/uploads/2024/05/TecnologiasAprendizagem_9maio24.pdf | Componente curricular de EF, citado pelo CIEB como uma das bases; EI tem volume separado | Sim (códigos próprios SME-SP, formato não conferido) | [NÃO VERIFICADO: URL responde 200 application/pdf; conteúdo não lido] |
| Currículo de Educação Digital e Pensamento Computacional, São José dos Campos (2025) | https://sjc.sp.gov.br/media/scdbt0d5/currículo-educação-digital-e-pensamento-computacional-50-2.pdf | EI + EF alinhado ao Complemento BNCC-Computação 2022 e ao Currículo Paulista | Não conferido | [NÃO VERIFICADO: URL 200; conteúdo não lido] |
| Pensamento Computacional na Educação Infantil (e-book CAPES/educaPES) | https://educapes.capes.gov.br/bitstream/capes/983985/2/Pensamento%20Computacional%20da%20Educa%c3%a7%c3%a3o%20Infantil.pdf | Atividades desplugadas para EI (candidato a análise de atividades) | Não | [NÃO VERIFICADO: URL 200; conteúdo não lido] |
| Currículo Paulista / Referencial Curricular Gaúcho | (URL não localizada com segurança) | Redes estaduais; a busca não retornou trecho de computação em EI do RCG 2018 (anterior às normas de 2022) | Não conferido | [NÃO VERIFICADO] |
| Documento municipal de Carapicuíba (EI em 3 eixos) | https://www.carapicuiba.sp.gov.br/uploads/secretaria/35646/0cah6peKIsjJwBxfpygUcaQWFMHfRIvh.pdf | Apareceu em busca como organizando objetivos de EI nos eixos PC/MD/CD | Não conferido | [NÃO VERIFICADO: URL retorna 404] |

## 4. Lacunas
- Site do CIEB fora do ar: a navegação online (filtros, busca BNCC↔CIEB) não foi inspecionada; usado o PDF.
- SBC 2019 não cobre Educação Infantil; para EI usar CIEB (10 habilidades) + BNCC Computação.
- Referenciais estaduais/municipais listados não foram lidos; recomenda-se tarefa própria para baixá-los.
---
# As 10 competências gerais da Educação Básica (BNCC): texto literal

**Fontes**: BNCC EI+EF homologada (Resolução CNE/CP nº 2/2017; PDF `BNCC_EI_EF_110518_versaofinal_site.pdf`, baixado de https://basenacionalcomum.mec.gov.br/images/BNCC_EI_EF_110518_versaofinal_site.pdf; texto extraído com pdftotext). Páginas citadas = número impresso no rodapé (página do PDF = impressa + 2). **Método**: texto extraído por `tools/extrair_bncc_original.py` (colunas via -layout) e conferido de forma independente com `pdftotext -raw`; conferência final por `tools/verificar_codigos_md.py`. [VERIFICADO] = código e texto conferidos no PDF oficial. [PROPOSTA] = interpretação desta pesquisa, não consta na BNCC.

> Escopo: a BNCC 2018 **não contém** o componente Computação (códigos `…CO…`). Ele vem do Parecer CNE/CEB nº 2/2022 e da Resolução CNE/CEB nº 1/2022 e é tratado em outro arquivo de pesquisa. Nenhum código `CO` é citado aqui.

Texto: BNCC, Introdução, p. 9 (competências 1-7) e p. 10 (competências 8-10) [VERIFICADO]. Os **títulos curtos** (Conhecimento, Cultura digital…) não estão no corpo do PDF da BNCC; foram conferidos no Quadro 2 do Currículo de Referência CIEB (2020, p. 22), que informa tê-los tomado do Porvir [SECUNDÁRIO].

Introdução oficial (p. 8): "Ao longo da Educação Básica, as aprendizagens essenciais definidas na BNCC devem concorrer para assegurar aos estudantes o desenvolvimento de dez competências gerais, que consubstanciam, no âmbito pedagógico, os direitos de aprendizagem e desenvolvimento." [V:BNCC p.8]

| Nº | Título [SECUNDÁRIO] | Texto literal [VERIFICADO] | Ligação com desplugado [PROPOSTA] |
|---|---|---|---|
| CG01 | Conhecimento | 1. Valorizar e utilizar os conhecimentos historicamente construídos sobre o mundo físico, social, cultural e digital para entender e explicar a realidade, continuar aprendendo e colaborar para a construção de uma sociedade justa, democrática e inclusiva. | Mundo digital/real, curiosidade sobre como as máquinas funcionam. |
| CG02 | Pensamento científico, crítico e criativo | 2. Exercitar a curiosidade intelectual e recorrer à abordagem própria das ciências, incluindo a investigação, a reflexão, a análise crítica, a imaginação e a criatividade, para investigar causas, elaborar e testar hipóteses, formular e resolver problemas e criar soluções (inclusive tecnológicas) com base nos conhecimentos das diferentes áreas. | Investigar, testar hipóteses, resolver problemas e criar soluções (inclusive tecnológicas): núcleo do pensamento computacional e da depuração. |
| CG03 | Repertório cultural | 3. Valorizar e fruir as diversas manifestações artísticas e culturais, das locais às mundiais, e também participar de práticas diversificadas da produção artístico-cultural. | Arte e cultura com meios digitais. |
| CG04 | Comunicação | 4. Utilizar diferentes linguagens – verbal (oral ou visual-motora, como Libras, e escrita), corporal, visual, sonora e digital –, bem como conhecimentos das linguagens artística, matemática e científica, para se expressar e partilhar informações, experiências, ideias e sentimentos em diferentes contextos e produzir sentidos que levem ao entendimento mútuo. | Linguagem digital, símbolos, setas e códigos como linguagens. |
| CG05 | Cultura digital | 5. Compreender, utilizar e criar tecnologias digitais de informação e comunicação de forma crítica, significativa, reflexiva e ética nas diversas práticas sociais (incluindo as escolares) para se comunicar, acessar e disseminar informações, produzir conhecimentos, resolver problemas e exercer protagonismo e autoria na vida pessoal e coletiva. | Compreender, usar e criar tecnologias digitais; base de Mundo Digital e Cultura Digital. |
| CG06 | Trabalho e projeto de vida | 6. Valorizar a diversidade de saberes e vivências culturais e apropriar-se de conhecimentos e experiências que lhe possibilitem entender as relações próprias do mundo do trabalho e fazer escolhas alinhadas ao exercício da cidadania e ao seu projeto de vida, com liberdade, autonomia, consciência crítica e responsabilidade. | Projetos e escolhas conscientes. |
| CG07 | Argumentação | 7. Argumentar com base em fatos, dados e informações confiáveis, para formular, negociar e defender ideias, pontos de vista e decisões comuns que respeitem e promovam os direitos humanos, a consciência socioambiental e o consumo responsável em âmbito local, regional e global, com posicionamento ético em relação ao cuidado de si mesmo, dos outros e do planeta. | Argumentar com dados confiáveis (dados, gráficos, fake news). |
| CG08 | Autoconhecimento e autocuidado | 8. Conhecer-se, apreciar-se e cuidar de sua saúde física e emocional, compreendendo-se na diversidade humana e reconhecendo suas emoções e as dos outros, com autocrítica e capacidade para lidar com elas. | Autoconfiança diante do erro (depurar sem culpa). |
| CG09 | Empatia e cooperação | 9. Exercitar a empatia, o diálogo, a resolução de conflitos e a cooperação, fazendo-se respeitar e promovendo o respeito ao outro e aos direitos humanos, com acolhimento e valorização da diversidade de indivíduos e de grupos sociais, seus saberes, identidades, culturas e potencialidades, sem preconceitos de qualquer natureza. | Trabalho em duplas/grupos: piloto e programador. |
| CG10 | Responsabilidade e cidadania | 10. Agir pessoal e coletivamente com autonomia, responsabilidade, flexibilidade, resiliência e determinação, tomando decisões com base em princípios éticos, democráticos, inclusivos, sustentáveis e solidários. | Uso ético e responsável (cidadania digital, privacidade). |

## Competência 5 (Cultura Digital), texto integral

> Compreender, utilizar e criar tecnologias digitais de informação e comunicação de forma crítica, significativa, reflexiva e ética nas diversas práticas sociais (incluindo as escolares) para se comunicar, acessar e disseminar informações, produzir conhecimentos, resolver problemas e exercer protagonismo e autoria na vida pessoal e coletiva.
> — [V:BNCC p.9]

Observação: o CIEB identifica as competências como `CG01…CG10` nas suas habilidades; esse formato de código é do CIEB, não da BNCC.
