# BNCC Computação — códigos oficiais (texto literal)

Fonte: *Normas sobre Computação na Educação Básica – Complemento à BNCC* (Parecer CNE/CEB nº 2/2022 e Resolução CNE/CEB nº 1/2022), anexo com as habilidades.
Gerado automaticamente de `data/bncc-computacao.json`, validado contra o PDF oficial (141/141 códigos e textos conferidos). **Não edite à mão; para consultar use `scripts/bncc_lookup.py`.**

## Como a BNCC Computação se organiza
- **3 eixos**: Pensamento Computacional · Mundo Digital · Cultura Digital.
- **Educação Infantil TEM códigos próprios de Computação**: `EI03CO01`–`EI03CO11` (crianças pequenas, pré-escola 4–5 anos). Não é preciso depender só de campos de experiência (ver `02-bncc-cruzamentos.md` para os cruzamentos).
- **Ensino Fundamental**: habilidades por ano (`EF01CO..` a `EF09CO..`) e habilidades que valem para um bloco: `EF15CO..` (1º ao 5º ano) e `EF69CO..` (6º ao 9º ano). Ao montar um kit de 3º ano, use as do 3º ano **e** as `EF15`.
- O texto oficial usa verbos como "conhecer/compreender/entender". **Nossos objetivos** de atividade, porém, precisam de verbo observável (ver `data/regras.yaml`).
- Cada habilidade tem, no documento oficial, uma explicação e exemplos para o professor; use `bncc_lookup.py -v` para vê-los.
- Ensino Médio (`EM13CO..`) está nos dados, mas fora do escopo do produto.
- Nota de fidelidade: o PDF oficial imprime `EF05CO011` (p. 36, erro de digitação do documento); normalizamos para `EF05CO11`.


## Educação Infantil — Pré-escola (EI03CO..)


### Pré-escola (códigos EI03: crianças pequenas)

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EI03CO01** | Pensamento Computacional | — | Reconhecer padrão de repetição em sequência de sons, movimentos, desenhos. |
| **EI03CO02** | Pensamento Computacional | — | Expressar as etapas para a realização de uma tarefa de forma clara e ordenada. |
| **EI03CO03** | Pensamento Computacional | — | Experienciar a execução de algoritmos brincando com objetos (des)plugados. |
| **EI03CO04** | Pensamento Computacional | — | Criar e representar algoritmos para resolver problemas. |
| **EI03CO05** | Pensamento Computacional | — | Comparar soluções algorítmicas para resolver um mesmo problema. |
| **EI03CO06** | Pensamento Computacional | — | Compreender decisões em dois estados (verdadeiro ou falso). |
| **EI03CO07** | Mundo Digital | — | Reconhecer dispositivos eletrônicos (e não-eletrônicos), identificando quando estão ligados ou desligados (abertos ou fechados). |
| **EI03CO08** | Mundo Digital | — | Compreender o conceito de interfaces para comunicação com objetos (des)plugados. |
| **EI03CO09** | Mundo Digital | — | Identificar dispositivos computacionais e as diferentes formas de interação. |
| **EI03CO10** | Cultura Digital | — | Utilizar tecnologia digital de maneira segura, consciente e respeitosa. |
| **EI03CO11** | Cultura Digital | — | Adotar hábitos saudáveis de uso de artefatos computacionais, seguindo recomendações de órgãos de saúde competentes. |

## Ensino Fundamental — Anos Iniciais (1º–5º)


### 1º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF01CO01** | Pensamento Computacional | Organização de objetos | Organizar objetos físicos ou digitais considerando diferentes características para esta organização, explicitando semelhanças (padrões) e diferenças. |
| **EF01CO02** | Pensamento Computacional | Conceituação de Algoritmos | Identificar e seguir sequências de passos aplicados no dia a dia para resolver problemas. |
| **EF01CO03** | Pensamento Computacional | Conceituação de Algoritmos | Reorganizar e criar sequências de passos em meios físicos ou digitais, relacionando essas sequências à palavra ‘Algoritmos’. |
| **EF01CO04** | Mundo Digital | Codificação da informação | Reconhecer o que é a informação, que ela pode ser armazenada, transmitida como mensagem por diversos meios e descrita em várias linguagens. |
| **EF01CO05** | Mundo Digital | Codificação da informação | Representar informação usando diferentes codificações. |
| **EF01CO06** | Cultura Digital | Uso de artefatos computacionais | Reconhecer e explorar artefatos computacionais voltados a atender necessidades pessoais ou coletivas. |
| **EF01CO07** | Cultura Digital | Segurança e responsabilidade no uso de tecnologia computacional | Conhecer as possibilidades de uso seguro das tecnologias computacionais para proteção dos dados pessoais e para garantir a própria segurança. |

### 2º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF02CO01** | Pensamento Computacional | Modelagem de objetos | Criar e comparar modelos (representações) de objetos, identificando padrões e atributos essenciais. |
| **EF02CO02** | Pensamento Computacional | Algoritmos com repetições simples | Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, construídos como sequências com repetições simples (iterações definidas) com base em instruções preestabelecidas ou criadas, analisando como a precisão da instrução impacta na execução do algoritmo. |
| **EF02CO03** | Mundo Digital | Instrução de máquina | Identificar que máquinas diferentes executam conjuntos próprios de instruções e que podem ser usadas para definir algoritmos. |
| **EF02CO04** | Mundo Digital | Hardware e software | Diferenciar componentes físicos (hardware) e programas que fornecem as instruções (software) para o hardware. |
| **EF02CO05** | Cultura Digital | Uso de artefatos computacionais | Reconhecer as características e usos das tecnologias computacionais no cotidiano dentro e fora da escola. |
| **EF02CO06** | Cultura Digital | Segurança e responsabilidade no uso de tecnologia computacional | Reconhecer os cuidados com a segurança no uso de dispositivos computacionais. |

### 3º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF03CO01** | Pensamento Computacional | Lógica computacional | Associar os valores 'verdadeiro' e 'falso' a sentenças lógicas que dizem respeito a situações do dia a dia, fazendo uso de termos que indicam negação. |
| **EF03CO02** | Pensamento Computacional | Algoritmos com repetições condicionais simples | Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, que incluam sequências e repetições simples com condição (iterações indefinidas), para resolver problemas de forma independente e em colaboração. |
| **EF03CO03** | Pensamento Computacional | Decomposição | Aplicar a estratégia de decomposição para resolver problemas complexos, dividindo esse problema em partes menores, resolvendo-as e combinando suas soluções. |
| **EF03CO04** | Mundo Digital | Codificação da informação | Relacionar o conceito de informação com o de dado. |
| **EF03CO05** | Mundo Digital | Codificação da informação | Compreender que dados são estruturados em formatos específicos dependendo da informação armazenada. |
| **EF03CO06** | Mundo Digital | Interface física | Reconhecer que, para um computador realizar tarefas, ele se comunica com o mundo exterior com o uso de interfaces físicas (dispositivos de entrada e saída). |
| **EF03CO07** | Cultura Digital | Uso de tecnologias computacionais | Utilizar diferentes navegadores e ferramentas de busca para pesquisar e acessar informações. |
| **EF03CO08** | Cultura Digital | Uso de tecnologias computacionais | Usar ferramentas computacionais em situações didáticas para se expressar em diferentes formatos digitais. |
| **EF03CO09** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia | Reconhecer o potencial impacto do compartilhamento de informações pessoais ou de seus pares em meio digital. |

### 4º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF04CO01** | Pensamento Computacional | Matrizes e registros | Reconhecer objetos do mundo real e/ou digital que podem ser representados através de matrizes que estabelecem uma organização na qual cada componente está em uma posição definida por coordenadas, fazendo manipulações simples sobre estas representações. |
| **EF04CO02** | Pensamento Computacional | Matrizes e registros | Reconhecer objetos do mundo real e/ou digital que podem ser representados através de registros que estabelecem uma organização na qual cada componente é identificado por um nome, fazendo manipulações sobre estas representações. |
| **EF04CO03** | Pensamento Computacional | Algoritmos com repetições simples e aninhadas | Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, que incluam sequências e repetições simples e aninhadas (iterações definidas e indefinidas), para resolver problemas de forma independente e em colaboração. |
| **EF04CO04** | Mundo Digital | Codificação da informação | Entender que para guardar, manipular e transmitir dados deve-se codificá-los de alguma forma que seja compreendida pela máquina (formato digital). |
| **EF04CO05** | Mundo Digital | Codificação da informação | Codificar diferentes informações para representação em computador (binária, ASCII, atributos de pixel, como RGB etc.). |
| **EF04CO06** | Cultura Digital | Uso de tecnologias computacionais | Usar diferentes ferramentas computacionais para criação de conteúdo (textos, apresentações, vídeos etc.). |
| **EF04CO07** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia | Demonstrar postura ética nas atividades de coleta, transferência, guarda e uso de dados. |
| **EF04CO08** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia | Reconhecer a importância de verificar a confiabilidade das fontes de informações obtidas na Internet. |

### 5º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF05CO01** | Pensamento Computacional | Listas e grafos | Reconhecer objetos do mundo real e/ou digital que podem ser representados através de listas que estabelecem uma organização na qual há um número variável de itens dispostos em sequência, fazendo manipulações simples sobre estas representações. |
| **EF05CO02** | Pensamento Computacional | Listas e grafos | Reconhecer objetos do mundo real e digital que podem ser representados através de grafos que estabelecem uma organização com uma quantidade variável de vértices conectados por arestas, fazendo manipulações simples sobre estas representações. |
| **EF05CO03** | Pensamento Computacional | Lógica computacional | Realizar operações de negação, conjunção e disjunção sobre sentenças lógicas e valores 'verdadeiro' e 'falso'. |
| **EF05CO04** | Pensamento Computacional | Algoritmos com seleção condicional | Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, que incluam sequências, repetições e seleções condicionais para resolver problemas de forma independente e em colaboração. |
| **EF05CO05** | Mundo Digital | Arquitetura de computadores | Identificar os componentes principais de um computador (dispositivos de entrada/saída, processadores e armazenamento). |
| **EF05CO06** | Mundo Digital | Armazenamento de dados | Reconhecer que os dados podem ser armazenados em um dispositivo local ou remoto. |
| **EF05CO07** | Mundo Digital | Sistema operacional | Reconhecer a necessidade de um sistema operacional para a execução de programas e gerenciamento do hardware. |
| **EF05CO08** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia | Acessar as informações na Internet de forma crítica para distinguir os conteúdos confiáveis de não confiáveis. |
| **EF05CO09** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia | Usar informações considerando aplicações e limites dos direitos autorais em diferentes mídias digitais. |
| **EF05CO10** | Cultura Digital | Uso de tecnologias computacionais | Expressar-se crítica e criativamente na compreensão das mudanças tecnológicas no mundo do trabalho e sobre a evolução da sociedade. |
| **EF05CO011** | Cultura Digital | Uso de tecnologias computacionais | Identificar a adequação de diferentes tecnologias computacionais na resolução de problemas. |

### 1º ao 5º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF15CO01** | Pensamento Computacional | Organização e representação da informação | Identificar as principais formas de organizar e representar a informação de maneira estruturada (matrizes, registros, listas e grafos) ou não estruturada (números, palavras, valores verdade). |
| **EF15CO02** | Pensamento Computacional | Algoritmos | Construir e simular algoritmos, de forma independente ou em colaboração, que resolvam problemas simples e do cotidiano com uso de sequências, seleções condicionais e repetições de instruções. |
| **EF15CO03** | Pensamento Computacional | Lógica computacional | Realizar operações de negação, conjunção e disjunção sobre sentenças lógicas e valores 'verdadeiro' e 'falso'. |
| **EF15CO04** | Pensamento Computacional | Decomposição | Aplicar a estratégia de decomposição para resolver problemas complexos, dividindo esse problema em partes menores, resolvendo-as e combinando suas soluções. |
| **EF15CO05** | Mundo Digital | Codificação da informação | Codificar a informação de diferentes formas, entendendo a importância desta codificação para o armazenamento, manipulação e transmissão em dispositivos computacionais. |
| **EF15CO06** | Mundo Digital | Funcionamento de dispositivos computacionais | Conhecer os componentes básicos de dispositivos computacionais, entendendo os princípios de seu funcionamento. |
| **EF15CO07** | Mundo Digital | Sistema Operacional | Conhecer o conceito de Sistema Operacional e sua importância na integração entre software e hardware. |
| **EF15CO08** | Cultura Digital | Uso de artefatos computacionais | Reconhecer e utilizar tecnologias computacionais para pesquisar e acessar informações, expressar-se crítica e criativamente e resolver problemas. |
| **EF15CO09** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia computacional | Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes. |

## Ensino Fundamental — Anos Finais (6º–9º)


### 6º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF06CO01** | Pensamento Computacional | Programação > Tipos de dados | Classificar informações, agrupando-as em coleções (conjuntos) e associando cada coleção a um ‘tipo de dados’ |
| **EF06CO02** | Pensamento Computacional | Programação > Linguagem de programação | Elaborar algoritmos que envolvam instruções sequenciais, de repetição e de seleção usando uma linguagem de programação. |
| **EF06CO03** | Pensamento Computacional | Programação > Linguagem de programação | Descrever com precisão a solução de um problema, construindo o programa que implementa a solução descrita. |
| **EF06CO04** | Pensamento Computacional | Estratégias de solução de problemas > Decomposição | Construir soluções de problemas usando a técnica de decomposição e automatizar tais soluções usando uma linguagem de programação. |
| **EF06CO05** | Pensamento Computacional | Estratégias de solução de problemas > Generalização | Identificar os recursos ou insumos necessários (entradas) para a resolução de problemas, bem como os resultados esperados (saídas), determinando os respectivos tipos de dados, e estabelecendo a definição de problema como uma relação entre entrada e saída. |
| **EF06CO06** | Pensamento Computacional | Estratégias de solução de problemas > Generalização | Comparar diferentes casos particulares (instâncias) de um mesmo problema, identificando as semelhanças e diferenças entre eles, e criar um algoritmo para resolver todos, fazendo uso de variáveis (parâmetros) para permitir o tratamento de todos os casos de forma genérica. |
| **EF06CO07** | Mundo Digital | Armazenamento e Transmissão de dados > Fundamentos de transmissão de dados | Entender o processo de transmissão de dados, como a informação é quebrada em pedaços, transmitida em pacotes através de múltiplos equipamentos, e reconstruída no destino. |
| **EF06CO08** | Mundo Digital | Armazenamento e Transmissão de dados > Gestão de dados | Compreender e utilizar diferentes formas de armazenar, manipular, compactar e recuperar arquivos, documentos e metadados. |
| **EF06CO09** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade | Apresentar conduta e linguagem apropriadas ao se comunicar em ambiente digital, considerando a ética e o respeito. |
| **EF06CO10** | Cultura Digital | Uso de tecnologias computacionais > Tecnologia digital e sustentabilidade | Analisar o consumo de tecnologia na sociedade, compreendendo criticamente o caminho da produção dos recursos bem como aspectos ligados à obsolescência e a sustentabilidade. |

### 7º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF07CO01** | Pensamento Computacional | Programação > Programação usando registros e matrizes | Criar soluções de problemas para os quais seja adequado o uso de registros e matrizes unidimensionais para descrever suas informações e automatizá-las usando uma linguagem de programação. |
| **EF07CO02** | Pensamento Computacional | Programação > Análise de programas | Analisar programas para detectar e remover erros, ampliando a confiança na sua correção. |
| **EF07CO03** | Pensamento Computacional | Programação > Projetos com programação | Construir soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual e colaborativa, selecionando as estruturas de dados e técnicas adequadas, aperfeiçoando e articulando saberes escolares. |
| **EF07CO04** | Pensamento Computacional | Programação > Propriedades de grafos | Explorar propriedades básicas de grafos. |
| **EF07CO05** | Pensamento Computacional | Estratégias de solução de problemas > Reúso | Criar algoritmos fazendo uso da decomposição e do reúso no processo de solução de forma colaborativa e cooperativa e automatizá-los usando uma linguagem de programação. |
| **EF07CO06** | Mundo Digital | Armazenamento e Transmissão de dados > Protocolos de comunicação em redes | Compreender o papel de protocolos para a transmissão de dados. |
| **EF07CO07** | Mundo Digital | Armazenamento e Transmissão de dados > Fundamentos de Segurança Cibernética | Identificar problemas de segurança cibernética e experimentar formas de proteção. |
| **EF07CO08** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Cyberbullying | Demonstrar empatia sobre opiniões divergentes na web. |
| **EF07CO09** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Cyberbullying | Reconhecer e debater sobre cyberbullying. |
| **EF07CO10** | Cultura Digital | Uso de tecnologias computacionais > Impactos da tecnologia digital | Identificar os impactos ambientais do descarte de peças de computadores e eletrônicos, bem como sua relação com a sustentabilidade. |
| **EF07CO11** | Cultura Digital | Uso de tecnologias computacionais > Produção Digital | Criar, documentar e publicar, de forma individual ou colaborativa, produtos (vídeos, podcasts, web sites) usando recursos de tecnologia. |

### 8º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF08CO01** | Pensamento Computacional | Programação > Programação com listas e recursão | Construir soluções de problemas usando a técnica de recursão e automatizar tais soluções usando uma linguagem de programação. |
| **EF08CO02** | Pensamento Computacional | Programação > Programação com listas e recursão | Criar soluções de problemas para os quais seja adequado o uso de listas para descrever suas informações e automatizá-las usando uma linguagem de programação, empregando ou não a recursão como uma técnica de resolver o problema. |
| **EF08CO03** | Pensamento Computacional | Programação > Algoritmos clássicos | Utilizar algoritmos clássicos de manipulação sobre listas. |
| **EF08CO04** | Pensamento Computacional | Programação > Projetos com programação | Construir soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual e colaborativa, selecionando as estruturas de dados e técnicas adequadas, aperfeiçoando e articulando saberes escolares. |
| **EF08CO05** | Mundo Digital | Sistemas distribuídos e internet > Fundamentos de sistemas distribuídos | Compreender os conceitos de paralelismo, concorrência e armazenamento/ processamento distribuídos. |
| **EF08CO06** | Mundo Digital | Sistemas distribuídos e internet > Internet | Entender como é a estrutura e funcionamento da internet. |
| **EF08CO07** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Redes sociais e segurança da informação | Compartilhar informações por meio de redes sociais, compreendendo a sua dinâmica de funcionamento, de forma responsável e avaliando sua confiabilidade, considerando o respeito e a ética. |
| **EF08CO08** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Redes sociais e segurança da informação | Distinguir os tipos de dados pessoais que são solicitados em espaços digitais e os riscos associados. |
| **EF08CO09** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Redes sociais e segurança da informação | Analisar criticamente as políticas de termos de uso das redes sociais e demais plataformas. |
| **EF08CO10** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Segurança em ambientes virtuais | Discutir questões sobre segurança e privacidade relacionadas ao uso dos ambientes virtuais. |
| **EF08CO11** | Cultura Digital | Uso de tecnologias computacionais > Uso crítico das mídias digitais | Avaliar a precisão, relevância, adequação, abrangência e vieses que ocorrem em fontes de informação eletrônica. |

### 9º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF09CO01** | Pensamento Computacional | Programação > Programação usando grafos e árvores | Criar soluções de problemas para os quais seja adequado o uso de árvores e grafos para descrever suas informações e automatizá-las usando uma linguagem de programação. |
| **EF09CO02** | Pensamento Computacional | Programação > Projetos com programação | Construir soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual e colaborativa, selecionando as estruturas de dados e técnicas adequadas, aperfeiçoando e articulando saberes escolares. |
| **EF09CO03** | Pensamento Computacional | Programação > Autômatos e linguagens baseadas em eventos | Usar autômatos para descrever comportamentos de forma abstrata automatizando-os através de uma linguagem de programação baseada em eventos. |
| **EF09CO04** | Mundo Digital | Sistemas distribuídos e internet > Segurança cibernética | Compreender o funcionamento de malwares e outros ataques cibernéticos. |
| **EF09CO05** | Mundo Digital | Sistemas distribuídos e internet > Segurança cibernética | Analisar técnicas de criptografia para armazenamento e transmissão de dados. |
| **EF09CO06** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade | Analisar problemas sociais de sua cidade e estado a partir de ambientes digitais, propondo soluções. |
| **EF09CO07** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade | Avaliar aplicações e implicações políticas, socioambientais e culturais das tecnologias digitais para propor alternativas aos desafios do mundo contemporâneo, incluindo aqueles relativos ao mundo do trabalho. |
| **EF09CO08** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade | Discutir como a distribuição desigual de recursos de computação em uma economia global levanta questões de equidade, acesso e poder. |
| **EF09CO09** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Autoria em meio digital | Criar ou utilizar conteúdo em meio digital, compreendendo questões éticas relacionadas a direitos autorais e de uso de imagem. |
| **EF09CO10** | Cultura Digital | Uso de tecnologias computacionais > Qualidade da informação | Avaliar a veracidade, credibilidade e relevância da informação em seus diferentes formatos, sendo capaz de identificar o propósito pelo qual foi disseminada. |

### 6º ao 9º ano

| código | eixo | objeto de conhecimento | habilidade (literal) |
|---|---|---|---|
| **EF69CO01** | Pensamento Computacional | Programação > Tipos de dados | Classificar informações, agrupando-as em coleções (conjuntos) e associando cada coleção a um ‘tipo de dado’. |
| **EF69CO02** | Pensamento Computacional | Programação > Linguagem de Programação | Elaborar algoritmos que envolvam instruções sequenciais, de repetição e de seleção usando uma linguagem de programação. |
| **EF69CO03** | Pensamento Computacional | Programação > Linguagem de Programação | Descrever com precisão a solução de um problema, construindo o programa que implementa a solução descrita. |
| **EF69CO04** | Pensamento Computacional | Estratégias de solução de problemas > Decomposição | Construir soluções de problemas usando a técnica de decomposição e automatizar tais soluções usando uma linguagem de programação. |
| **EF69CO05** | Pensamento Computacional | Estratégias de solução de problemas > Generalização | Identificar os recursos ou insumos necessários (entradas) para a resolução de problemas, bem como os resultados esperados (saídas), determinando os respectivos tipos de dados, e estabelecendo a definição de problema como uma relação entre entrada e saída. |
| **EF69CO06** | Pensamento Computacional | Estratégias de solução de problemas > Generalização | Comparar diferentes casos particulares (instâncias) de um mesmo problema, identificando as semelhanças e diferenças entre eles, e criar um algoritmo para resolver todos, fazendo uso de variáveis (parâmetros) para permitir o tratamento de todos os casos de forma genérica. |
| **EF69CO07** | Mundo Digital | Armazenamento e Transmissão de dados > Fundamentos de transmissão de dados | Entender o processo de transmissão de dados, como a informação é quebrada em pedaços, transmitida em pacotes através de múltiplos equipamentos, e reconstruída no destino. |
| **EF69CO08** | Mundo Digital | Armazenamento e Transmissão de dados > Gestão de dados | Compreender e utilizar diferentes formas de armazenar, manipular, compactar e recuperar arquivos, documentos e metadados. |
| **EF69CO09** | Mundo Digital | Sistemas distribuídos e internet > Fundamentos de sistemas distribuídos | Compreender os conceitos de paralelismo, concorrência e armazenamento/ processamento distribuídos. |
| **EF69CO10** | Mundo Digital | Sistemas distribuídos e internet > Internet | Entender como é a estrutura e funcionamento da internet. |
| **EF69CO11** | Cultura Digital | Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade | Apresentar conduta e linguagem apropriadas ao se comunicar em ambiente digital, considerando a ética e o respeito. |
| **EF69CO12** | Cultura Digital | Uso de tecnologias computacionais > Tecnologia digital e sustentabilidade | Analisar o consumo de tecnologia na sociedade, compreendendo criticamente o caminho da produção dos recursos bem como aspectos ligados à obsolescência e a sustentabilidade. |

## Normas vigentes que sustentam o produto (trechos literais, verificados no texto oficial)
**Resolução CNE/CEB nº 2/2025 (Educação Digital e Midiática)** — não altera os códigos acima; reforça o uso no currículo. Fonte e texto completo em `research/bncc/computacao-oficial.md` §7.
- **Art. 32, §1º**: "A construção do currículo da educação infantil deverá incluir: I - a prioridade à experiência e exploração do mundo; II - a integração da família para conscientização sobre o uso equilibrado de dispositivos digitais; e **III - a computação desplugada**."
- **Art. 32, §2º**: "A vocação da educação digital e midiática na Educação Infantil é de estimular e servir de apoio ao desenvolvimento da criança, devendo as habilidades estar integradas aos campos de experiências."
- **Art. 33, parágrafo único** (Anos Iniciais): inclui "o pensamento computacional para consolidar conhecimentos matemáticos e lógicos" e "a promoção da segurança e dos direitos digitais".
- **Art. 34, parágrafo único** (Anos Finais): inclui "o desenvolvimento do pensamento complexo e da programação" e "a reflexão sobre cidadania digital e participação social".
- **Art. 29, V**: "a cidadania digital deve ser considerada como dimensão estruturante das competências e habilidades relacionadas à educação digital e midiática".
- **Art. 36**: implementação obrigatória dos novos currículos "a partir do ano de 2026".
Uso permitido em venda: "alinhado à BNCC Computação (Parecer CNE/CEB 2/2022)" e "em linha com a Resolução CNE/CEB 2/2025, que inclui a computação desplugada no currículo da Educação Infantil (Art. 32, §1º, III)". NÃO afirmar "obrigatório por lei" além do que o Art. 36 diz (a implementação cabe às redes de ensino).

Texto integral dos eixos, pilares, glossário e explicações/exemplos oficiais: `research/bncc/computacao-oficial.md` (§2–§5). Atenção: o anexo traz tabelas por ano E tabelas por bloco (EF15, EF69) — não some as duas contagens.

