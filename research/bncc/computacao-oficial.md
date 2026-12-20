# BNCC Computação — extração oficial (texto literal)

> Arquivo gerado por `tools/gerar_md_bncc_computacao.py` a partir de `research/bncc/computacao-codigos.json` e dos PDFs oficiais em `research/fontes-pdf/bncc-computacao/`. Não editar à mão: regenerar. Todo texto oficial é copiado do PDF por marcadores; comentários do autor aparecem apenas em blocos marcados "Nota:".

## 0. Resultado da validação (topo, conforme exigido)

Script: `python3 -I tools/validar_bncc_computacao.py <anexo.pdf> research/bncc/computacao-codigos.json research/bncc/computacao-validacao.txt` (saída completa em `research/bncc/computacao-validacao.txt`).

```text
(a) Contagem de codigos por prefixo (PDF entre parenteses | JSON):
    EF01: PDF=  7 JSON=  7  OK
    EF02: PDF=  6 JSON=  6  OK
    EF03: PDF=  9 JSON=  9  OK
    EF04: PDF=  8 JSON=  8  OK
    EF05: PDF= 11 JSON= 11  OK
    EF06: PDF= 10 JSON= 10  OK
    EF07: PDF= 11 JSON= 11  OK
    EF08: PDF= 11 JSON= 11  OK
    EF09: PDF= 10 JSON= 10  OK
    EF15: PDF=  9 JSON=  9  OK
    EF69: PDF= 12 JSON= 12  OK
    EI03: PDF= 11 JSON= 11  OK
    EM13: PDF= 26 JSON= 26  OK
    total PDF=141 JSON=141
(b) codigos do JSON ausentes no texto do PDF: nenhum
(c) codigos do PDF ausentes no JSON: nenhum
    ocorrencias de codigos fora de parenteses no PDF (referencias cruzadas): nenhuma
(d) habilidades cujo texto literal NAO foi achado na pagina indicada: nenhuma (141/141 conferidas)
(e) rotulos de eixo/objeto nao achados na pagina: nenhum
(f) codigos duplicados no JSON: nenhum
    anomalias de numeracao/formato (codigo impresso != padrao de 8 caracteres): nenhuma
    NOTA: EF05CO011 (como impresso no PDF, p.36) normalizado -> EF05CO11
(g) textos de explicacao/exemplos nao achados na pagina indicada: nenhum (271/271 conferidos)
RESULTADO GERAL: PASSOU em todas as verificacoes
```

Resumo: (a) contagem por ano confere com o texto do PDF; (b) todo código do JSON aparece no texto do PDF; (c) nenhum código do PDF ficou fora do JSON; (d) o texto literal de cada uma das 141 habilidades (e (g) dos 271 textos de explicação/exemplos) foi reencontrado na página indicada, lido por um segundo método (`pdftotext -raw`) independente da leitura geométrica usada para extrair.

Legenda: **[VERIFICADO]** = conferido contra o PDF oficial baixado. **[SECUNDÁRIO]** = só vem de site/documento não oficial (com URL). Numeração de página: "PDF p.N" é a página do arquivo; "impressa N" é o número no rodapé do Anexo (PDF p. − 4).

## 1. Fontes utilizadas

| # | Documento | Status | Onde está no repositório | URL |
|---|---|---|---|---|
| 1 | **Anexo ao Parecer CNE/CEB nº 2/2022** — "Computação na Educação Básica – Complemento à BNCC" (75 pp.; tabelas de competências e habilidades) | [VERIFICADO] fonte principal | `research/fontes-pdf/bncc-computacao/05-anexo-gov-escolas-conectadas/anexo.pdf` | https://www.gov.br/mec/pt-br/escolas-conectadas/AnexoaoParecerCNECEBn22022BNCCComputao.pdf |
| 2 | **Parecer CNE/CEB nº 2/2022** (aprovado 17/2/2022; homologado, DOU 3/10/2022, Seção 1, p. 55) — 34 pp. | [VERIFICADO] | `.../04-parecer-gov/parecer.pdf` | https://www.gov.br/mec/pt-br/cne/pdf/bncc-ensino-medio/parecer-cne-ceb-no-2-2022-aprovado-em-17-de-fevereiro-de-2022 |
| 3 | **Resolução CNE/CEB nº 1, de 4/10/2022** (DOU 6/10/2022, Seção 1, p. 33) | [VERIFICADO] texto do DOU (cópia hospedada pela ABMES) | `.../02-resolucao-abmes/resolucao.pdf` | https://abmes.org.br/public/arquivos/legislacoes/Resolucao-CNE-CEB-001-2022-10-04.pdf |
| 4 | **Resolução CNE/CEB nº 2/2025** (21/3/2025; DOU 24/3/2025, p. 34) — Educação Digital e Midiática | [VERIFICADO] | `.../07-resolucao-2025-gov/rceb002_25.pdf` | https://www.gov.br/mec/pt-br/cne/2025/marco/rceb002_25.pdf |
| 5 | Parecer CNE/CEB nº 4/2025 (base da Resolução 2/2025), 63 pp. | baixado; não detalhado aqui | `.../06-parecer-2025-gov/pceb004_25.pdf` | https://www.gov.br/mec/pt-br/cne/2025/Fevereiro%202025/pceb004_25.pdf |
| 6 | BNCC Educação Infantil e Ensino Fundamental (MEC) — só para conferir a faixa etária do código EI03 | [VERIFICADO] | `.../09-bncc-ei-ef-mec-retry/BNCC_EI_EF.pdf` (PDF com xref danificado; lido via Ghostscript) | http://basenacionalcomum.mec.gov.br/images/BNCC_EI_EF_110518_versaofinal_site.pdf |
| 7 | Referencial Curricular de Canoas/RS — Computação (cópia adaptada das habilidades) | [SECUNDÁRIO] usado só como checagem cruzada, **não** como fonte | `.../10-secundario-canoas/RCC-COMPUTACAO.pdf` | https://www.canoas.rs.gov.br/wp-content/uploads/2024/12/RCC-COMPUTACAO.pdf |
| 8 | Diretrizes complementares para a implementação da educação digital e computação (SME São Paulo, 6 pp.) | [SECUNDÁRIO] baixado, não usado como fonte | `.../11-secundario-sp-diretrizes/diretrizes-sp.pdf` | https://acervodigital.sme.prefeitura.sp.gov.br/wp-content/uploads/2025/11/Diretrizes-complementares-para-a-implementacao-da-educacao-digital-e-computacao.pdf |

Hashes SHA-256 dos arquivos principais (para rastreabilidade): ver seção 9.

> Nota: o link antigo do portal do MEC (`portal.mec.gov.br/docman/fevereiro-2022-pdf/236791-anexo-ao-parecer-cneceb-n-2-2022-bncc-computacao/file`) não respondeu a `curl` (sem resposta/timeout) e a URL gov.br retorna 404 para `curl` simples, mas foi obtida via WebFetch (mesmo arquivo, metadados: título "Computação na Educação Básica - Complemento à BNCC", Affinity Publisher, criado em 13/04/2022). Não foi possível comparar byte a byte com a cópia do portal.mec.gov.br; ver Lacunas (seção 8).

## 2. Estrutura do documento oficial

### 2.1 Os atos normativos

**Resolução CNE/CEB nº 1/2022 — texto integral dos artigos** (PDF pp.1-2 da cópia do DOU) [VERIFICADO]:

> Art. 1º A presente Resolução define normas sobre Computação na Educação Básica, em complemento à Base Nacional Comum Curricular (BNCC) na seguinte conformidade:
> 
> § 1º Processos e aprendizagens referentes à Computação na Educação Básica devem ser implementados considerando a BNCC, o disposto na legislação, nas normas educacionais e no aqui disposto.
> 
> § 2º O desenvolvimento e formulação dos currículos deve considerar as tabelas de competências e habilidades anexas.
> 
> § 3º A formação inicial e continuada de professores deve considerar o aqui disposto.
> 
> Art. 2º Observados os arts. 12, 13, 14 e 15 da Lei de Diretrizes e Bases da Educação Nacional (LDB), cabe aos Estados, Municípios e o Distrito Federal estabelecerem parâmetros e abordagens pedagógicas de implementação da Computação na Educação Básica.
> 
> Art. 3º Cabe aos Estados, aos Municípios e ao Distrito Federal iniciar a implementação desta diretriz até 1 (um) ano após a homologação.
> 
> Art. 4º Conforme os incisos III e IV do art. 9º da LDB, em conjunto com Estados, Municípios e o Distrito Federal, o Ministério da Educação (MEC) definirá política para os seguintes itens:
> 
> § 1º Formação nacional para o desenvolvimento dos saberes docentes para o ensino de Computação na Educação Básica.
> 
> § 2º Apoio ao desenvolvimento de currículos considerando as tabelas de competências e habilidades anexas.
> 
> § 3º Apoio ao desenvolvimento de recursos didáticos compatíveis com as tabelas de competências e habilidades anexas.
> 
> Art. 5º O Ministério da Educação definirá:
> 
> § 1º Política de avaliação para o Ensino de Computação na Educação Básica.
> 
> § 2º Assessoramento aos sistemas e redes de ensino para a implementação e continuidade do Ensino de Computação na Educação Básica.
> 
> Art. 6º Esta Resolução entra em vigor em 1º de novembro de 2022.

> Nota: o art. 1º, § 2º diz que "o desenvolvimento e formulação dos currículos deve considerar as tabelas de competências e habilidades anexas" — ou seja, as tabelas do Anexo (extraídas aqui) são o conteúdo normativo para currículos e materiais.

### 2.2 Organização do Anexo (sumário real do PDF)

| Seção do Anexo | Páginas impressas | Páginas PDF | Códigos |
|---|---|---|---|
| A etapa da Educação Infantil (premissas + tabelas) | 1 e 2–10 | 5–14 | EI03CO01–EI03CO11 (11) |
| A etapa do Ensino Fundamental (competências) | 11 | 15 | — |
| 1º ano | 12–15 | 16–19 | EF01CO01–07 (7) |
| 2º ano | 16–17 | 20–21 | EF02CO01–06 (6) |
| 3º ano | 18–23 | 22–27 | EF03CO01–09 (9) |
| 4º ano | 24–27 | 28–31 | EF04CO01–08 (8) |
| 5º ano | 28–33 | 32–37 | EF05CO01–10 e "EF05CO011" (11) |
| **Por etapa — 1º ao 5º ano** | 34–37 | 38–41 | EF15CO01–09 (9) |
| 6º ano | 38–41 | 42–45 | EF06CO01–10 (10) |
| 7º ano | 42–47 | 46–51 | EF07CO01–11 (11) |
| 8º ano | 48–51 | 52–55 | EF08CO01–11 (11) |
| 9º ano | 52–55 | 56–59 | EF09CO01–10 (10) |
| **Por etapa — 6º ao 9º ano** | 56–59 | 60–63 | EF69CO01–12 (12) |
| A etapa do Ensino Médio (competências + tabelas) | 61–… | 65–75 | EM13CO01–26 (26) — fora do escopo do produto |

> Nota: o Anexo traz **duas tabelas paralelas** para o Ensino Fundamental: (i) habilidades **ano a ano** (EF01…EF09) e (ii) habilidades **por etapa** (EF15CO.. para 1º–5º e EF69CO.. para 6º–9º), que são versões agregadas/sintéticas das mesmas ideias. Não somar as duas tabelas ao contar "quantas habilidades existem". Contagem por tabela: Anos Iniciais por ano = 41 (7+6+9+8+11), por etapa (EF15) = 9; Anos Finais por ano = 42 (10+11+11+10), por etapa (EF69) = 12; Educação Infantil = 11; Ensino Médio = 26; total de códigos no Anexo = 141.

Colunas de cada tabela, como impressas: Educação Infantil = **EIXO | OBJETIVO DE APRENDIZAGEM**; 1º–5º ano e "por etapa" 1º–5º = **EIXO | OBJETO DE CONHECIMENTO | HABILIDADE**; 6º–9º e "por etapa" 6º–9º = **EIXO | OBJETO DE CONHECIMENTO (dois níveis: organizador e objeto) | HABILIDADE (uma coluna de habilidade geral + a habilidade com código)**. Cada tabela é seguida de uma página **EXPLICAÇÃO DA HABILIDADE | EXEMPLOS** (EI: só EXEMPLOS), reproduzida abaixo.

### 2.3 Os 3 eixos (definição oficial, citada no Parecer)

Parecer CNE/CEB 2/2022, PDF p.14 [VERIFICADO] (o Parecer cita aqui as Diretrizes da SBC):

> A área é organizada em 3 (três) eixos, conforme abaixo:
> [...]
> 
> 1. Pensamento Computacional: refere-se à habilidade de compreender, analisar definir, modelar, resolver, comparar e automatizar problemas e suas soluções de forma metódica e sistemática, através do desenvolvimento da capacidade de criar e adaptar algoritmos, aplicando fundamentos da computação para alavancar e aprimorar a aprendizagem e o pensamento criativo e crítico nas diversas áreas do conhecimento.
> 
> 2. Mundo Digital: envolve aprendizagens sobre artefatos digitais, compreendendo tanto elementos físicos (computadores, celulares, tabletes) e virtuais (internet, redes sociais e nuvens de dados). Compreender o mundo contemporâneo requer conhecimento sobre o poder da informação e a importância de armazená-la e protegê-la, entendendo os códigos utilizados para a sua representação em diferentes tipologias informacionais, bem como as formas de processamento, transmissão e distribuição segura e confiável.
> 
> 3. Cultura Digital: envolve aprendizagens voltadas à participação consciente e democrática por meio das tecnologias digitais, o que pressupõe compreensão dos impactos da revolução digital e seus avanços na sociedade contemporânea; bem como a construção de atitude crítica, ética e responsável em relação à multiplicidade de ofertas midiáticas e digitais, e os diferentes usos das tecnologias e dos conteúdos veiculados; assim como fluência no uso da tecnologia digital para proposição de soluções e manifestações culturais contextualizadas e críticas.

**Conceitos/pilares de cada eixo** — Parecer, PDF p.15, "Figura 2 – Eixos da Computação" (mapa mental; imagem, lida visualmente) [VERIFICADO na figura]:

| Eixo | Conceitos/pilares da Figura 2 |
|---|---|
| Pensamento Computacional | Análise · Abstração · Automação |
| Mundo Digital | Codificação · Processamento · Distribuição |
| Cultura Digital | Tecnologia e Sociedade · Cidadania Digital · Letramento Digital |

Definições do Glossário oficial (Parecer, Anexo – Glossário) [VERIFICADO]:

- (PDF p.33) Pensamento Computacional: Conjunto de habilidades necessárias para compreender, analisar, definir, modelar, resolver, comparar e automatizar problemas e soluções de forma metódica e sistemática através do desenvolvimento da capacidade de criar e adaptar algoritmos. Utiliza-se de fundamentos da computação para alavancar e aprimorar a aprendizagem e o pensamento criativo e crítico em diversas áreas do conhecimento.
- (PDF p.33) Mundo Digital: Compreende artefatos digitais – físicos (computadores, celulares, tablets) e virtuais (internet, redes sociais, programas, nuvens de dados). Mundo digital diz respeito à informação, armazenamento, proteção, e uso de códigos para representar diferentes tipos de informação, formas de processar, transmitir e distribuí-la de maneira segura e confiável.
- (PDF p.33) Cultura Digital: Diz respeito à compreensão dos impactos da revolução digital e dos avanços do mundo digital na sociedade contemporânea, à construção de atitude crítica, ética e responsável em relação à multiplicidade de ofertas midiáticas e digitais. Também quanto aos usos das diferentes tecnologias digitais e aos conteúdos veiculados. Refere-se, ainda, à fluência no uso da tecnologia digital de forma eficiente, contextualizada e crítica.
- (PDF p.33) Linguagem Digital: Refere-se às formas de comunicação utilizadas no mundo digital. Pode ocorrer entre pessoas, entre pessoas e computadores, ou entre computadores. Linguagem digital é um conjunto de várias formas de expressão – emojis, símbolos, linguagens de programação, hipertextos, imagens, sons, vídeos, fluxogramas, e outras linguagens visuais para descrever processos, visualização e manipulação de dados.
- (PDF p.33) Fluência Digital: Habilidade de encontrar, avaliar, produzir e comunicar informação usando plataformas digitais (com diferentes dispositivos de hardware e de software). Refere-se ao uso de computadores, aplicativos, software para formatar textos, produzir apresentações, buscar informações e insumos na internet.

### 2.4 Competências específicas de Computação para o Ensino Fundamental (Anexo, impressa p.11)

[VERIFICADO] Anexo, PDF p.15 — "A ETAPA DO ENSINO FUNDAMENTAL — COMPETÊNCIAS":

> 1. Compreender a Computação como uma área de conhecimento que contribui para explicar o mundo atual e ser um agente ativo e consciente de transformação capaz de analisar criticamente seus impactos sociais, ambientais, culturais, econômicos, científicos, tecnológicos, legais e éticos.
> 
> 2. Reconhecer o impacto dos artefatos computacionais e os respectivos desafios para os indivíduos na sociedade, discutindo questões socioambientais, culturais, científicas, políticas e econômicas.
> 
> 3. Expressar e partilhar informações, ideias, sentimentos e soluções computacionais utilizando diferentes linguagens e tecnologias da Computação de forma criativa, crítica, significativa, reflexiva e ética.
> 
> 4. Aplicar os princípios e técnicas da Computação e suas tecnologias para identificar problemas e criar soluções computacionais, preferencialmente de forma cooperativa, bem como alicerçar descobertas em diversas áreas do conhecimento seguindo uma abordagem científica e inovadora, considerando os impactos sob diferentes contextos.
> 
> 5. Avaliar as soluções e os processos envolvidos na resolução computacional de problemas de diversas áreas do conhecimento, sendo capaz de construir argumentações coerentes e consistentes, utilizando conhecimentos da Computação para argumentar em diferentes contextos com base em fatos e informações confiáveis com respeito à diversidade de opiniões, saberes, identidades e culturas.
> 
> 6. Desenvolver projetos, baseados em problemas, desafios e oportunidades que façam sentido ao contexto ou interesse do estudante, de maneira individual e/ou cooperativa, fazendo uso da Computação e suas tecnologias, utilizando conceitos, técnicas e ferramentas computacionais que possibilitem automatizar processos em diversas áreas do conhecimento com base em princípios éticos, democráticos, sustentáveis e solidários, valorizando a diversidade de indivíduos e de grupos sociais, de maneira inclusiva.
> 
> 7. Agir pessoal e coletivamente com respeito, autonomia, responsabilidade, flexibilidade, resiliência e determinação, identificando e reconhecendo seus direitos e deveres, recorrendo aos conhecimentos da Computação e suas tecnologias para tomar decisões frente às questões de diferentes naturezas.

> Nota: o Ensino Médio tem sete competências próprias (Anexo PDF p.65), com texto diferente; a Educação Infantil **não** tem "competências", tem "premissas" e "objetivos de aprendizagem" (seção 3). As habilidades do Ensino Fundamental **não** vêm numeradas por competência no Anexo: a ligação habilidade ↔ competência é interpretativa e deve ser tratada como tal.

### 2.5 Como o Parecer orienta as etapas (trechos literais úteis)

Parecer, PDF pp.29-30, seção "3. Competências Específicas de Computação para a Educação Básica" [VERIFICADO]:

> A Computação permite vivenciar e explorar o mundo por meio de múltiplas formas, tendo em vista diferentes dispositivos tecnológicos. Interação, amplificação, redução e contraste, são muitas as possibilidades educativas partindo da ludicidade estabelecida na BNCC para a infância. Considerando o disposto nas normas referidas, as competências e habilidades aqui dispostas apresentam um contínuo de complexidade e abordagens correlatas às etapas de desenvolvimento, tendo por base premissas como:
> 
> 1) Desenvolvimento e reconhecimento de padrões básicos de objetos (Educação Infantil);
> 
> 2) Compreensão da Computação e seus modos de explicação de experiências, artefatos e impactos na realidade social, no meio ambiente, na economia, na ciência, nas artes (Ensino Fundamental); e
> 
> 3) Compreensão das potencialidades da Computação para resolução de problemas (Ensino Médio).

Parecer, PDF p.30 [VERIFICADO]:

> Os Anos Iniciais sugerem conceitos relacionados ao desenvolvimento de aspectos que paulatinamente propiciem a compreensão de estruturas abstratas que serão utilizadas para interação e manipulação de dados, informações e resolução de problemas. As práticas nacionais indicam diferentes possibilidades de fazê-lo, seja por meio de uso mais frequente de artefatos digitais e computadores, seja por meio de atividades lúdicas, computação desplugada, construção de games. O desenvolvimento gradual e consistente deve favorecer noções básicas de algoritmo e manipulação de dados usando diferentes linguagens, inclusive visual. Espera-se que o domínio técnico de construção de algoritmos (composição sequencial, seleção e repetição) e noções de decomposição de problemas ocorram entre o Ensino Fundamental (Anos Finais) e Ensino Médio. Nos Anos Iniciais da Educação Básica, é fundamental que experiências concretas permitam a construção de modelos mentais para as abstrações computacionais que serão formalizadas nos Anos Finais, sobretudo com linguagens de programação. Por isso é importante que o Pensamento Computacional ocorra, mesmo que de forma desplugada (sem uso de computadores) nos Anos Iniciais.

Parecer, PDF p.17, seção "5. Implementação da Computação na Educação Básica" [VERIFICADO]:

> É necessário reiterar o disposto na BNCC quanto às competências e habilidades estabelecidas para a Educação Infantil, Ensino Fundamental (Anos Iniciais e Anos Finais), e Ensino Médio. Argumentos comuns para se iniciar a Computação na Educação Infantil frequentemente incluem o aproveitamento das habilidades de aprender em tenra idade e aos achados positivos da literatura sobre os ganhos auferidos pela exposição das crianças aos conceitos fundamentais e aos valores do século XXI. Com base na Competência Geral nº 5 da BNCC “Cultura Digital”, eis algumas possibilidades:
> 
> 1) Interação entre dispositivos;
> 
> 2) Observação comparativa e contextualização de fenômenos digitais e analógicos;
> 
> 3) Uso de jogos, códigos, linguagens, objetos para reconhecimento de padrões e similaridades;
> 
> 4) Computação desplugada;
> 
> 5) Entendendo a internet;
> 
> 6) Segurança online;
> 
> 7) Sustentabilidade;
> 
> 8) Inteligência Artificial; e
> 
> 9) Arte, imaginação e artefatos digitais.
> 
> No Ensino Fundamental, as políticas institucionais vão depender dos recursos existentes (docentes; recursos materiais; definição de estratégia e metas), em observância às tabelas de competências e habilidades em anexo. Uma opção recomendável seria implementar a oferta em todo o segmento dos Anos Iniciais (1º ao 5º ano), mas considerando as especificidades do foco na alfabetização (1º ao 3º ano) e a ampliação de tópicos no contexto dos anos seguintes (4º e 5º ano), conforme disposto na BNCC e nas DCNs. Os Anos Finais (6º ao 9º ano) podem exigir mais, daí a sugestão de eventual implementação gradual, ano a ano.

## 3. Educação Infantil (Pré-escola)

**Resposta direta:** a Educação Infantil **tem códigos próprios de Computação** no Anexo: **EI03CO01 a EI03CO11 (11 objetivos de aprendizagem)**, todos no padrão EI03 (grupo etário "03 = Crianças pequenas (4 anos a 5 anos e 11 meses)", ou seja, a **Pré-escola**). **Não existem** códigos EI01CO.. (bebês) nem EI02CO.. (crianças bem pequenas) no Anexo — conferido por busca no texto do PDF (validação (c) acima: só aparece o prefixo EI03).

Conferência da faixa etária do código "EI03" na BNCC oficial (arquivo MEC da BNCC EI/EF, PDF p.28, lido via Ghostscript; marcadores conferidos pelo script) [VERIFICADO]: o primeiro par de números do código indica o grupo por faixa etária — "01 = Bebês (zero a 1 ano e 6 meses)", "02 = Crianças bem pequenas (1 ano e 7 meses a 3 anos e 11 meses)", "03 = Crianças pequenas (4 anos a 5 anos e 11 meses)".

**Premissas oficiais da etapa** — Anexo, PDF p.5 (impressa p.1), "A ETAPA DA EDUCAÇÃO INFANTIL — PREMISSAS" [VERIFICADO]:

> A Computação permite explorar e vivenciar experiências, sempre movidas pela ludicidade por meio da interação com seus pares. Estas experiências se relacionam com diversos dos campos de experiência da Educação Infantil e devem considerar as seguintes premissas.
> 
> 1. Desenvolver o reconhecimento e a identificação de padrões, construindo conjuntos de objetos com base em diferentes critérios como: quantidade, forma, tamanho, cor e comportamento.
> 
> 2. Vivenciar e identificar diferentes formas de interação mediadas por artefatos computacionais.
> 
> 3. Criar e testar algoritmos brincando com objetos do ambiente e com movimentos do corpo de maneira individual ou em grupo.
> 
> 4. Solucionar problemas decompondo-os em partes menores identificando passos, etapas ou ciclos que se repetem e que podem ser generalizadas ou reutilizadas para outros problemas.

**Relação com os campos de experiência** (texto oficial, acima): "Estas experiências se relacionam com diversos dos campos de experiência da Educação Infantil e devem considerar as seguintes premissas." O Anexo **não** atribui cada objetivo a um campo de experiência específico (a tabela da EI tem só duas colunas: EIXO e OBJETIVO DE APRENDIZAGEM) e **não** tem a coluna "objeto de conhecimento".

Reforço normativo posterior — Resolução CNE/CEB 2/2025, PDF pp.10-11 [VERIFICADO]:

> Art. 32. Na Educação Infantil devem ser assegurados os direitos de aprendizagem e desenvolvimento, para que as crianças tenham condições de aprender e se desenvolver, atentando às diferentes fases do seu desenvolvimento, introduzindo a educação digital e midiática com alguns elementos de brincadeiras e jogos que podem ajudar na construção de conceitos iniciais.
> 
> § 1º A construção do currículo da educação infantil deverá incluir:
> 
> I - a prioridade à experiência e exploração do mundo;
> 
> II - a integração da família para conscientização sobre o uso equilibrado de dispositivos digitais; e
> 
> III - a computação desplugada.
> 
> § 2º A vocação da educação digital e midiática na Educação Infantil é de estimular e servir de apoio ao desenvolvimento da criança, devendo as habilidades estar integradas aos campos de experiências.

> Nota: (1) "CO" no código EI03CO01 é a sigla de Computação; **não** é um dos cinco campos de experiência da BNCC (EO, CG, TS, EF, ET — BNCC, mesma página 28), então para referenciar a Pré-escola use o código EI03CO.. + o eixo, e, se quiser indicar campo(s) de experiência, trate como escolha pedagógica sua (o Anexo diz apenas "diversos dos campos"). (2) O Anexo não diz explicitamente "Pré-escola"; a equivalência EI03 = crianças pequenas de 4 anos a 5 anos e 11 meses vem da BNCC (acima). (3) O EI03CO03 diz literalmente "brincando com objetos (des)plugados" e os exemplos oficiais de todos os onze objetivos trazem variante "desplugada" (ou "(des)plugada"): o Anexo prevê expressamente atividades desplugadas na Pré-escola.

#### EI03CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO01) Reconhecer padrão de repetição em sequência de sons, movimentos, desenhos.
- **Página:** PDF p.6 (impressa 2); exemplos oficiais: PDF p.7 (impressa 3)
- **Exemplos oficiais (literal):** Computação plugada: 1) Criar padrões de repetição em sequência com formas e cores diferentes: (i) por meio de editor de desenho; (ii) por meio de ferramenta online (Pattern Shapes: https://apps.mathlearningcenter.org/pattern-shapes/). 2) Completar a sequência de figuras de acordo com o padrão estabelecido por meio de jogo online: (i) Shape Pattern (https://www.topmarks.co.uk/ordering-and-sequencing/shape-patterns); (ii) Chicken Dance (https://pbskids.org/peg/games/chicken-dance). Computação desplugada: 1) Perceber, por meio de tarefas de sua rotina, a repetição de movimentos: (i) comer um sanduíche (morder, mastigar, engolir); (ii) respirar (inspirar, expirar). 2) Reconhecer padrão por meio de sons do próprio corpo: (i) Perguntar às crianças se sabem o que é um padrão; (ii) Escolher uma música produzida com sons do corpo; (iii) E, após ouvir, fazer questionamentos como: Alguma coisa nessa música repete? O quê? Qual padrão você conseguiu observar? Você consegue reproduzir? 3) Criar uma sequência a partir de um padrão de cores ou formas semelhantes, indicando a quantidade de repetições por meio de blocos de montar ou outros materiais

#### EI03CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO02) Expressar as etapas para a realização de uma tarefa de forma clara e ordenada.
- **Página:** PDF p.6 (impressa 2); exemplos oficiais: PDF p.7 (impressa 3)
- **Exemplos oficiais (literal):** Computação plugada: 1) Experienciar as etapas de execução de tarefas, discutindo como as tarefas são divididas em etapas a partir de jogos digitais como: (i) Cookie Monsters Foodie Truck (https://pbskids.org/sesame/games/cookie-monsters-foodie-truck/); (ii) Ready Set Grow (https://pbskids.org/sesame/games/ready-set-grow/). Computação desplugada: 1) Expressar as etapas de realização de tarefas diárias por meio de desenhos ou de forma oral; 2) Ordenar uma sequência de imagens que representam as etapas de uma tarefa diária. Exemplo de uma tarefa diária - Hora de dormir: (i) tomar banho, (ii) colocar pijama, (iii) escovar os dentes, (iv) ouvir uma história, (v) dormir.

#### EI03CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO03) Experienciar a execução de algoritmos brincando com objetos (des)plugados.
- **Página:** PDF p.6 (impressa 2); exemplos oficiais: PDF p.7 (impressa 3)
- **Exemplos oficiais (literal):** Computação plugada: 1) Experienciar a execução de algoritmos por meio de (i) jogos digitais (e.g. Follow the Code: https://www.mathplayground.com/follow_the_code.html); (ii) brinquedos robóticos (e.g. Rope: http://smartfunbrasil.com/). Computação desplugada: 1) Experienciar a execução de algoritmos por meio de percursos realizados a partir de desenhos no chão (ou maquetes) como, por exemplo: (i) jogos de labirinto; (ii) amarelinha; (iii) sequências de números; (iv) sequências de cores; 2) Experienciar a execução de algoritmos por meio de atividades manuais (e.g. dobraduras, bordado, costura). Exemplo: Executar o seguinte algoritmo Passo (1) - Pegar uma folha de papel sulfite; Passo (2) - Dobrar esta folha ao meio; Passo (3) - Dobrar novamente ao meio; Passo (4) - Dobrar novamente ao meio; Avaliar o resultado refletindo sobre: (a) Quantas vezes pode-se repetir este passo? e (b) Existem formas diferentes de dobrar o papel ao meio?

#### EI03CO04 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO04) Criar e representar algoritmos para resolver problemas.
- **Página:** PDF p.8 (impressa 4); exemplos oficiais: PDF p.9 (impressa 5)
- **Exemplos oficiais (literal):** Computação Plugada: 1) Explorar jogos digitais, puzzles e jogos de programar que permitem representar uma sequência lógica para resolver problemas. Como exemplos de recursos, temos: (i) Jogos de sequência lógica (https://www.smartkids.com.br/jogos-educativos/c/jogos-sequencia-logica); (ii) LightBot (https://lightbot.com/); (iii) Scratch Jr. (https://www.scratchjr.org/). Computação Desplugada: 1) Preparar uma receita (e.g. bolo, sorvete) com as crianças, evidenciando os passos para o preparo (algoritmo). Dialogar com elas sobre a ordem das etapas. Como sugestão de material de apoio pedagógico, temos a "Minha Fábrica de Comida" (https://lifes.dc.ufscar.br/computar/minha-fabrica-de-comida/). 2) Criar percursos, de uma origem até um destino, em um tabuleiro (e.g. papel, chão), representando os passos do trajeto. Como sugestão de material de apoio pedagógico, temos o “AlgoCards” (http:// www.computacional.com.br/) e "Segue o Trilho" (https://lifes.dc.ufscar.br/computar/segue-o-trilho/).

#### EI03CO05 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO05) Comparar soluções algorítmicas para resolver um mesmo problema.
- **Página:** PDF p.8 (impressa 4); exemplos oficiais: PDF p.9 (impressa 5)
- **Exemplos oficiais (literal):** Computação Plugada: 1) Comparar diferentes rotas executadas pelas crianças a partir de um jogo digital de labirinto. Computação Desplugada: 1) Comparar diferentes rotas executadas pelas crianças a partir de um labirinto marcado no chão; 2) Comparar diferentes formas de se realizar tarefas diárias como: (i) escovar os dentes, (ii) tomar banho, (iii) colocar roupa.

#### EI03CO06 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO06) Compreender decisões em dois estados (verdadeiro ou falso).
- **Página:** PDF p.8 (impressa 4); exemplos oficiais: PDF p.9 (impressa 5)
- **Exemplos oficiais (literal):** Computação plugada: 1) Criar um jogo digital a partir de um conjunto de perguntas com base em uma história, personagens ou tema de interesse da turma e avaliar as perguntas respondendo verdadeiro ou falso. Como sugestão de ferramentas para criação da atividade, temos: (i) Wordwall (https://wordwall.net/pt), e (ii) Jamboard (https://jamboard.google.com/). Computação desplugada: 1) Criar um conjunto de perguntas com base em uma história, personagens ou tema de interesse da turma. Cada criança recebe duas cartas, uma verde (verdadeiro) e uma vermelha (falso). Para cada pergunta, a criança apresenta o resultado da sua avaliação e, em conjunto, discutem os erros e acertos. 2) Realizar a brincadeira popular de “morto e vivo” (e suas variações) em que, ao invés de morto e vivo, sejam utilizadas frases passíveis de ser julgadas como verdadeiras (vivo) ou falsas (morto). 3) “Verdadeiro ou Falso” / “Isso no meu mundo” (https://lifes.dc.ufscar.br/computar/verdadeiro-ou-falso/)."

#### EI03CO07 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO07) Reconhecer dispositivos eletrônicos (e não-eletrônicos), identificando quando estão ligados ou desligados (abertos ou fechados).
- **Página:** PDF p.10 (impressa 6); exemplos oficiais: PDF p.11 (impressa 7)
- **Exemplos oficiais (literal):** Computação (Des)plugada: 1) Propor atividades de visualização ou exploração de dispositivos eletrônicos (e.g. lanterna, calculadora, televisão, celular, rádio, tablets) de forma a: (i) possibilitar que as crianças possam ligar e desligar os aparelhos, (ii) reconhecer quando estão ligados ou desligados, e (iii) diferenciar dos dispositivos não-eletrônicos. 2) Participar de brincadeiras que demonstrem dois estados (ligado e desligado). Como brincadeiras de exemplo: (i) Seu Mestre Mandou; (ii) Pega-gelo / Pega-congelou; (iii) Estátua.

#### EI03CO08 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO08) Compreender o conceito de interfaces para comunicação com objetos (des)plugados.
- **Página:** PDF p.10 (impressa 6); exemplos oficiais: PDF p.11 (impressa 7)
- **Exemplos oficiais (literal):** Computação Plugada 1) Reconhecer as diferentes interfaces de aparelhos (e.g. micro-ondas, computador, projetor, controle remoto etc.) e suas partes, diferenciando as formas de comunicar ações. 2) Representar, por meio de editores gráficos (e.g. Paint), as diferentes interfaces de aparelhos e suas partes. Computação Desplugada 1) Brincar de "telefone sem fio" (brincadeira popular), dialogando sobre o conceito de interface; 2) Criar desenhos representando diferentes formas de interface dos aparelhos e suas partes (e.g. criar as teclas de um telefone).

#### EI03CO09 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO09) Identificar dispositivos computacionais e as diferentes formas de interação.
- **Página:** PDF p.10 (impressa 6); exemplos oficiais: PDF p.11 (impressa 7)
- **Exemplos oficiais (literal):** Computação Plugada: 1) Brincar com dispositivos (e.g. tablets, mesas e telas interativas, computador, dispositivos robóticos, tecnologias assistivas) por meio de jogos educacionais ou situações de aprendizagem, a fim de que as crianças possam verificar as diferentes formas de utilização de cada uma delas, como: (i) toque de tela em tablets, (ii) uso do mouse no computador, (iii) manipulação de um robô, (iv) comando por voz, (v) reconhecimento facial, (vi) reconhecimento de gestos. Computação Desplugada: 1) Simular um jogo de perguntas e respostas ou adivinhação usando imagens que representam as diferentes formas de interação entre os dispositivos; 2) Representar as diferentes formas de interação (e.g. narrativas, storyboards) com dispositivos por meio de atividades manuais (e.g. desenhos, maquetes, colagem, modelagem).

#### EI03CO10 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO10) Utilizar tecnologia digital de maneira segura, consciente e respeitosa.
- **Página:** PDF p.12 (impressa 8); exemplos oficiais: PDF p.13 (impressa 9)
- **Exemplos oficiais (literal):** Computação plugada: 1) Propor um caça ao tesouro (e.g. escape room) com desafios que retratam situações reais de uso de tecnologia, segurança e ética. É possível criar ambientes como esse gratuitamente pelo Google Forms, Escape Factory ou Genial.ly; 2) Adaptar o caça ao tesouro para ser jogado de forma cooperativa ou competitiva, individual ou em grupo, podendo ser online, híbrido ou presencial. 3) Produzir um portfólio com dicas para manter-se seguro ao assistir vídeos, jogar online, registrar vídeos e fotos e compartilhar informações na internet. O portfólio deve ser produzido pelas crianças e pode incluir vídeos, imagens, desenhos e escrita espontânea. Como opções para produzir um portfólio online, tem-se: Book Creator, Flipgrid, Canva, entre outros. Computação desplugada: 1) Propor um caça ao tesouro onde as pistas são situações reais de uso de tecnologia, segurança e ética. Para avançar para a próxima pista, as crianças devem demonstrar ou oralizar o que fariam em cada situação. 2) Produzir um portfólio físico a partir da mesma realidade apresentada no exemplo plugado. Situações de exemplo (caça ao tesouro): (i) você está jogando e aparece uma propaganda que deixa você com medo. O que você deve fazer? (ii) Você está participando de uma interação na internet. Alguém que você não conhece pergunta onde você mora. Você conta? (iii) Todo jogo pode ser jogado por crianças da sua idade? Como você descobre se ele será legal ou não?

#### EI03CO11 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** não há (a tabela da Educação Infantil não tem essa coluna)
- **Objetivo de aprendizagem (literal):** (EI03CO11) Adotar hábitos saudáveis de uso de artefatos computacionais, seguindo recomendações de órgãos de saúde competentes.
- **Página:** PDF p.12 (impressa 8); exemplos oficiais: PDF p.13 (impressa 9)
- **Exemplos oficiais (literal):** Computação plugada: 1) Compreender a importância do tempo de exposição à tela por meio de um óculos sem grau: (i) Utilizar um óculos usado e sem grau; (ii) Pedir que as crianças visualizem alguns objetos na tela do computador; (iii) Depois que todos visualizaram, utilizar tampões de tamanhos diferentes, aumentando o grau de dificuldade da visualização; (iv) Quando todos visualizaram com o último tampão (o mais fechado), explicar que o grau de dificuldade simboliza o tempo de permanência na frente da tela, de forma que quanto maior o tempo, maior a dificuldade de visualizar nitidamente. 2) Compreender os potenciais efeitos do uso prolongado de jogos digitais. Como por exemplo: i) Fazer um levantamento sobre os jogos que as crianças jogam; ii) Acessar um jogo em um dispositivo ilustrando-o para as crianças; iii) Dialogar sobre características que tornam os jogos estimulantes (visual, sons gráficos etc.); iv) Dialogar sobre estratégias usadas para manter o usuário envolvido com o jogo o maior tempo possível (recompensas, fases, bônus etc.); v) Dialogar sobre a sensação que esses jogos geram nas crianças. Computação desplugada: 1) Utilizar a mesma estratégia plugada (1), substituindo a tela do computador por um painel de fantoches.

## 4. Ensino Fundamental — Anos Iniciais (1º ao 5º ano)

### 1º ano (7 habilidades)

#### EF01CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Organização de objetos
- **Habilidade (literal):** (EF01CO01) Organizar objetos físicos ou digitais considerando diferentes características para esta organização, explicitando semelhanças (padrões) e diferenças.
- **Página:** PDF p.16 (impressa 12); explicação/exemplos: PDF p.17 (impressa 13)
- **Explicação da habilidade (literal):** Objetos de um mesmo conjunto podem ser organizados e agrupados de diferentes maneiras, enfatizando as características desejadas. A organização adequada pode facilitar a busca por um objeto específico dentro deste conjunto.
- **Exemplos (literal):** O professor pode pedir que os alunos organizem um conjunto de personagens por gênero, cor dos olhos, idade, tamanho, nacionalidade etc. Também pode sugerir que os alunos organizem um conjunto de figuras geométricas por cor, por tipo de figura, por tamanho das figuras etc.

#### EF01CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Conceituação de Algoritmos
- **Habilidade (literal):** (EF01CO02) Identificar e seguir sequências de passos aplicados no dia a dia para resolver problemas.
- **Página:** PDF p.16 (impressa 12); explicação/exemplos: PDF p.17 (impressa 13)
- **Explicação da habilidade (literal):** O objetivo é que os alunos possam identificar passos que fazem parte da execução de uma tarefa, bem como seguir uma sequência de passos para realizar uma tarefa (resolver um problema).
- **Exemplos (literal):** O professor pode fornecer sequências de passos para resolver problemas como construir origamis simples, seguir caminhos, executar uma receita, construir figuras com Tangram, entre outros, e solicitar que os alunos as executem.

#### EF01CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Conceituação de Algoritmos
- **Habilidade (literal):** (EF01CO03) Reorganizar e criar sequências de passos em meios físicos ou digitais, relacionando essas sequências à palavra ‘Algoritmos’.
- **Página:** PDF p.16 (impressa 12); explicação/exemplos: PDF p.17 (impressa 13)
- **Explicação da habilidade (literal):** Ao explicar para alguém como realizar uma tarefa (resolver um problema), se está criando um algoritmo. Esses algoritmos podem ser construídos a partir de um conjunto de passos desordenados, onde o aluno deve identificar a sequência em que esses passos devem ser executados, ou podem ser construídos partindo do zero, na qual esses passos também devem ser determinados, além da sequência desses. Pode-se usar linguagem textual, oral ou pictográfica para descrever os passos de um algoritmo.
- **Exemplos (literal):** O professor pode fornecer imagens que descrevem os passos para construir um objeto usando peças do tipo 'Lego' e solicitar que os alunos as organizem em uma sequência que permita construir o objeto. Ou ainda, o professor pode solicitar que os alunos expliquem, oralmente ou através de sequências de desenhos, como se joga esconde-esconde ou qualquer outro tipo de jogo.

#### EF01CO04 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Codificação da informação
- **Habilidade (literal):** (EF01CO04) Reconhecer o que é a informação, que ela pode ser armazenada, transmitida como mensagem por diversos meios e descrita em várias linguagens.
- **Página:** PDF p.16 (impressa 12); explicação/exemplos: PDF p.17 (impressa 13)
- **Explicação da habilidade (literal):** O objetivo é fazer com que o aluno compreenda o conceito de informação, que uma mesma informação pode ser descrita de diversas formas (usando linguagem oral, imagens, sons etc.) e que tal descrição pode ser armazenada e transmitida. Por exemplo, a informação sobre a existência de um cachorro pode ser representada como uma imagem ou como o som de seu latido, que pode ser transmitida repassando a folha com a imagem para outra pessoa ou reproduzindo o som para outra pessoa (como na brincadeira telefone sem fio) e depois pode ser armazenada em uma pasta ou gravação.
- **Exemplos (literal):** Transmitir uma palavra por ‘telefone sem fio’, enviar um desenho para um colega, gravar uma mensagem de áudio e reproduzi-la para um colega, entre outros.

#### EF01CO05 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Codificação da informação
- **Habilidade (literal):** (EF01CO05) Representar informação usando diferentes codificações.
- **Página:** PDF p.16 (impressa 12); explicação/exemplos: PDF p.17 (impressa 13)
- **Explicação da habilidade (literal):** Compreender o conceito de representação é um passo importante para a compreensão de como computadores representam as informações e simulam comportamentos, além de ser habilidade importante para o desenvolvimento e uso de abstrações. Um algoritmo executado por um computador opera dados representados de maneira simbólica. Por exemplo, uma imagem pode ser representada por uma grade formada por pequenos quadrados (pixels), cada qual com um número que representa sua cor (por exemplo, 0 branco e 1 preto). Sons podem ser representados por notas musicais etc.
- **Exemplos (literal):** Mostrar que ao pintar as áreas de uma imagem com cores pré-definidas (codificação) uma imagem é recuperada (informação) ou mostrar a relação de uma música com suas notas musicais.

#### EF01CO06 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Uso de artefatos computacionais
- **Habilidade (literal):** (EF01CO06) Reconhecer e explorar artefatos computacionais voltados a atender necessidades pessoais ou coletivas.
- **Página:** PDF p.18 (impressa 14); explicação/exemplos: PDF p.19 (impressa 15)
- **Explicação da habilidade (literal):** Esta habilidade tem como proposta a identificação e exploração de tecnologias físicas ou digitais, como por exemplo computador, tablets, brinquedos eletrônicos, ferramentas do cotidiano (martelo, alavancas, rampa).
- **Exemplos (literal):** O professor poderá utilizar um jogo educacional em ferramentas como computador, tablet, mesas interativas, celular, em que os alunos possam experimentar seus recursos.

#### EF01CO07 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Segurança e responsabilidade no uso de tecnologia computacional
- **Habilidade (literal):** (EF01CO07) Conhecer as possibilidades de uso seguro das tecnologias computacionais para proteção dos dados pessoais e para garantir a própria segurança.
- **Página:** PDF p.18 (impressa 14); explicação/exemplos: PDF p.19 (impressa 15)
- **Explicação da habilidade (literal):** Esta habilidade propõe que o aluno possa refletir sobre a importância de resguardar dados pessoais como nome, endereço, idade, onde estuda, quando da utilização de tecnologias como celular, tablets, em que não se pode compartilhar essas informações com qualquer pessoa.
- **Exemplos (literal):** Professor poderá fazer um jogo de imagens de dispositivos como celular, tablet, computador dentre outros em que os alunos precisam apresentar o que as pessoas fazem com essas tecnologias. Assim, o professor poderá destacar os cuidados quando usamos esses dispositivos.

### 2º ano (6 habilidades)

#### EF02CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Modelagem de objetos
- **Habilidade (literal):** (EF02CO01) Criar e comparar modelos (representações) de objetos, identificando padrões e atributos essenciais.
- **Página:** PDF p.20 (impressa 16); explicação/exemplos: PDF p.21 (impressa 17)
- **Explicação da habilidade (literal):** Um modelo é construído ao se identificar características essenciais de objetos. Modelos são importantes para classificar objetos e a escolha das características define os agrupamentos.
- **Exemplos (literal):** O professor pode distribuir um conjunto de imagens de veículos como motos, bicicletas, automóveis, trens, aviões, caminhões, helicópteros, jet-skis, barcos a vela, lanchas etc., e solicitar que os alunos agrupem as imagens dos veículos que voam ou que possuem rodas, ou ainda os que possuem motor, entre outras características. Chamar a atenção de que diferentes características podem gerar diferentes agrupamentos.

#### EF02CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Algoritmos com repetições simples
- **Habilidade (literal):** (EF02CO02) Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, construídos como sequências com repetições simples (iterações definidas) com base em instruções preestabelecidas ou criadas, analisando como a precisão da instrução impacta na execução do algoritmo.
- **Página:** PDF p.20 (impressa 16); explicação/exemplos: PDF p.21 (impressa 17)
- **Explicação da habilidade (literal):** Usar linguagem oral, textual ou pictográfica para descrever algoritmos, percebendo a importância de descrevê-los com precisão para que possam ser executados por outras pessoas (ou máquinas). Os algoritmos aqui devem ser descritos através de sequências de instruções (preestabelecidas ou criadas pelos alunos) que podem ser repetidas um determinado número de vezes. Os ciclos de repetição devem ser simples, isto é, não devem conter outros ciclos.
- **Exemplos (literal):** Os alunos podem construir algoritmos com conjuntos de instruções pré-definidas, como ações para avançar, virar à direita, virar à esquerda, bem como definir seus próprios conjuntos de instruções. Para descrever a tarefa de andar 10 passos, virar a esquerda e andar mais 5 passos, pode-se definir o seguinte algoritmo: 'Ande um passo 10 vezes; vire à esquerda; e ande um passo 5 vezes'

#### EF02CO03 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Instrução de máquina
- **Habilidade (literal):** (EF02CO03) Identificar que máquinas diferentes executam conjuntos próprios de instruções e que podem ser usadas para definir algoritmos.
- **Página:** PDF p.20 (impressa 16); explicação/exemplos: PDF p.21 (impressa 17)
- **Explicação da habilidade (literal):** Para compreender o funcionamento dos computadores, é importante entender que uma máquina disponibiliza um conjunto de instruções (as operações) que, se realizadas em uma dada sequência (algoritmo), produzem algum resultado.
- **Exemplos (literal):** Nesta etapa, o aluno poderia começar a identificar que alguns conjuntos de instruções bem definidos (operações aritméticas simples de uma calculadora, operações de dobradura etc.) podem ser usados em sequências bem definidas para produzir coisas (o cálculo de uma expressão simples, um origami etc.).

#### EF02CO04 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Hardware e software
- **Habilidade (literal):** (EF02CO04) Diferenciar componentes físicos (hardware) e programas que fornecem as instruções (software) para o hardware.
- **Página:** PDF p.20 (impressa 16); explicação/exemplos: PDF p.21 (impressa 17)
- **Explicação da habilidade (literal):** O objetivo da habilidade é mostrar aos alunos que em seu cotidiano existem dispositivos físicos (celulares, computadores, calculadoras, máquinas de costura etc.) que são controlados por algo que segue uma sequência de passos lógicos (um App do celular, uma pessoa com a calculadora, uma costureira) etc.
- **Exemplos (literal):** Pode-se utilizar dispositivos do cotidiano do aluno para diferenciar o dispositivo físico (hardware) daquilo que o controla (software).

#### EF02CO05 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Uso de artefatos computacionais
- **Habilidade (literal):** (EF02CO05) Reconhecer as características e usos das tecnologias computacionais no cotidiano dentro e fora da escola.
- **Página:** PDF p.20 (impressa 16); explicação/exemplos: PDF p.21 (impressa 17)
- **Explicação da habilidade (literal):** A proposta nessa habilidade é que o aluno verifique as diferentes características das tecnologias de informação e comunicação, identificando como funcionam, principais aspectos, bem como reconhecendo os diferentes usos no dia a dia das pessoas dentro e fora da escola.
- **Exemplos (literal):** O professor pode apresentar imagens de diferentes tecnologias (celular, tablets, computador, dentre outros) destacando características de cada uma delas como tamanho, tipos, bem como diferentes usos do no seu cotidiano, celular para ligações, acessar informações, computador para trabalhar com documentos, produzir conteúdo, dentre outros. Criar um portfólio de tecnologias com imagens de tecnologias;

#### EF02CO06 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Segurança e responsabilidade no uso de tecnologia computacional
- **Habilidade (literal):** (EF02CO06) Reconhecer os cuidados com a segurança no uso de dispositivos computacionais.
- **Página:** PDF p.20 (impressa 16); explicação/exemplos: PDF p.21 (impressa 17)
- **Explicação da habilidade (literal):** Nesta habilidade temos a perspectiva de trazer um panorama sobre os cuidados com a segurança ao usar dispositivos como celular, tablets, computadores dentre outros (roubo de dados em dispositivos físicos, rastro de dados online quando da utilização de jogos por exemplo etc.).
- **Exemplos (literal):** O professor poderá criar um portfólio com alguns cuidados ao jogar nos dispositivos como celular, tablets.

### 3º ano (9 habilidades)

#### EF03CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Lógica computacional
- **Habilidade (literal):** (EF03CO01) Associar os valores 'verdadeiro' e 'falso' a sentenças lógicas que dizem respeito a situações do dia a dia, fazendo uso de termos que indicam negação.
- **Página:** PDF p.22 (impressa 18); explicação/exemplos: PDF p.23 (impressa 19)
- **Explicação da habilidade (literal):** As sentenças lógicas são sentenças declarativas que representam a constatação de um fato pelo emissor, podendo ser afirmativas ou negativas. Quando se faz uma declaração, ela pode ser "verdadeira" ou "falsa". Esses termos definem os possíveis valores (verdade) para as sentenças lógicas. Comparações de tamanho, peso ou cor de objetos tem como resultado um valor lógico ("verdadeiro" ou "falso"). O valor de uma sentença lógica pode ser modificado usando a operação de negação, indicada por termos como NÃO e NÃO É VERDADE QUE.
- **Exemplos (literal):** O professor pode apresentar diferentes sentenças lógicas e solicitar que os alunos determinem seus valores verdade, como por exemplo: Cinco é maior que seis. (Falso) Cinco NÃO é maior que seis. (Verdadeiro) A raiz é uma das partes de uma planta. (Verdadeiro) A raiz NÃO é uma das partes de uma planta. (Falso)

#### EF03CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Algoritmos com repetições condicionais simples
- **Habilidade (literal):** (EF03CO02) Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, que incluam sequências e repetições simples com condição (iterações indefinidas), para resolver problemas de forma independente e em colaboração.
- **Página:** PDF p.22 (impressa 18); explicação/exemplos: PDF p.23 (impressa 19)
- **Explicação da habilidade (literal):** Os algoritmos aqui devem ser descritos através de sequências de instruções que podem ser repetidas um número de vezes que não é conhecido de antemão. Nestes casos, esta repetição é controlada por alguma condição (sentença lógica). Os ciclos de repetição devem ser simples, isto é, não devem conter outros ciclos.
- **Exemplos (literal):** Os alunos podem construir algoritmos com conjuntos de instruções como ações para avançar, virar à direita, virar à esquerda. Para descrever a tarefa de andar em um tabuleiro até encontrar um obstáculo, pode-se definir o seguinte algoritmo: "Enquanto a próxima posição estiver vazia, ande um passo". Nesse exemplo, o número de vezes em que a ação "andar um passo" será repetida é determinado pelo valor lógico da sentença "a próxima posição está vazia". Caso o valor seja "verdadeiro", o ciclo de repetição continua, caso contrário ele será interrompido.

#### EF03CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Decomposição
- **Habilidade (literal):** (EF03CO03) Aplicar a estratégia de decomposição para resolver problemas complexos, dividindo esse problema em partes menores, resolvendo-as e combinando suas soluções.
- **Página:** PDF p.22 (impressa 18); explicação/exemplos: PDF p.23 (impressa 19)
- **Explicação da habilidade (literal):** Decomposição é uma das principais técnicas de resolução de problemas, na qual um problema é dividido em subproblemas, os quais são resolvidos independentemente, e cujas soluções são combinadas para construir a solução do problema original. Algumas vantagens da decomposição são: - permitir uma melhor organização e visualização do problema e da solução; - facilitar o trabalho em grupo; - permitir que possamos reutilizar as soluções dos subproblemas em outros problemas.
- **Exemplos (literal):** Criar uma receita (algoritmo) que descreva a tarefa (problema) de preparar o café da manhã, pode-se dividir essa tarefa em duas etapas (subproblemas): preparar o café e fazer um sanduíche. Cada etapa pode ser descrita por receitas independentes, criadas pela mesma pessoa ou pessoas diferentes. A solução do problema inicial é obtida combinando as duas receitas (algoritmos). Uma possível combinação é realizar todos os passos da receita do sanduíche e depois todos os passos da receita do café. Outra combinação poderia intercalar os passos das duas receitas, podendo, por exemplo, iniciar aquecendo a água para o café, após preparar o sanduíche e por fim terminar o café.

#### EF03CO04 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Codificação da informação
- **Habilidade (literal):** (EF03CO04) Relacionar o conceito de informação com o de dado.
- **Página:** PDF p.24 (impressa 20); explicação/exemplos: PDF p.25 (impressa 21)
- **Explicação da habilidade (literal):** Para que um computador possa armazenar, transmitir ou manipular uma informação é preciso processá-la e representá-la como um conjunto de dados (símbolos). A habilidade trabalha a diferença entre esses dois conceitos.
- **Exemplos (literal):** Pode-se mostrar exemplos de dados que individualmente não possuem significado relevante, mas que, em conjunto, definem alguma informação. Por exemplo, cada um dos dados de um endereço (tipo e nome do logradouro, CEP, município etc.), em conjunto, definem a informação de um endereço específico, os dados de dia, mês e ano definem uma data específica, as cores de cada pixel, juntas, definem uma imagem etc.

#### EF03CO05 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Codificação da informação
- **Habilidade (literal):** (EF03CO05) Compreender que dados são estruturados em formatos específicos dependendo da informação armazenada.
- **Página:** PDF p.24 (impressa 20); explicação/exemplos: PDF p.25 (impressa 21)
- **Explicação da habilidade (literal):** A Computação emprega diferentes técnicas para organizar dados de forma estruturada para representar informação. Cada tipo de informação possui uma estratégia de representação. Textos podem ser representados como uma sequência de números decimais, onde cada número representa um caractere (como é feito com o uso da tabela ASCII), uma imagem pode ser representada como uma sequência de números decimais que definem a cor de cada elemento de um reticulado uniforme que divide a imagem (pixel) etc.
- **Exemplos (literal):** Mostrar que para representar informação às vezes é necessário combinar diferentes tipos de dados. A informação sobre uma data pode ser recuperada pelo processamento de uma composição de dados de um dia, de um mês e de um ano em uma determinada ordem. Imagens podem ser representados por composições de cores em determinados pontos (pixels) etc.

#### EF03CO06 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Interface física
- **Habilidade (literal):** (EF03CO06) Reconhecer que, para um computador realizar tarefas, ele se comunica com o mundo exterior com o uso de interfaces físicas (dispositivos de entrada e saída).
- **Página:** PDF p.24 (impressa 20); explicação/exemplos: PDF p.25 (impressa 21)
- **Explicação da habilidade (literal):** É importante entender que o computador se comunica com o mundo exterior com dispositivos físicos próprios. Alguns dos dispositivos permitem fornecer informações para os computadores, os dispositivos de entrada (teclado, mouse, microfone, sensores, antena etc.), enquanto outros permitem que o computador transmita informações para o mundo exterior, os dispositivos de saída (monitor, alto-falante, impressora etc.).
- **Exemplos (literal):** Exemplificar os diferentes tipos de dispositivos de entrada (teclado, mouse, microfone, sensores, antena etc.) e de dispositivos de saída (monitor, alto-falante, impressora etc.)

#### EF03CO07 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Uso de tecnologias computacionais
- **Habilidade (literal):** (EF03CO07) Utilizar diferentes navegadores e ferramentas de busca para pesquisar e acessar informações.
- **Página:** PDF p.26 (impressa 22); explicação/exemplos: PDF p.27 (impressa 23)
- **Explicação da habilidade (literal):** Nesta habilidade temos a perspectiva que o aluno possa explorar diferentes navegadores e buscadores, conhecendo aspectos gerais das ferramentas de busca como associação de palavras, as abas em cada um deles, filtros, dentre outros. Além disso, por meio das pesquisas apresentar os cuidados na busca das informações desejadas.
- **Exemplos (literal):** O professor pode solicitar uma pesquisa simples em algum site de escolha do docente, sobre temas como um personagem de desenho animado por exemplo, em que os alunos poderão verificar os diferentes resultados da busca, verificando filtros de pesquisa, testando novas palavras associadas a escolhida primeiramente e assim os diferentes tipos de informação sobre um mesmo assunto.

#### EF03CO08 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Uso de tecnologias computacionais
- **Habilidade (literal):** (EF03CO08) Usar ferramentas computacionais em situações didáticas para se expressar em diferentes formatos digitais.
- **Página:** PDF p.26 (impressa 22); explicação/exemplos: PDF p.27 (impressa 23)
- **Explicação da habilidade (literal):** O objetivo desta habilidade é que o aluno possa explorar diversas ferramentas computacionais como jogos educacionais, programas de animação, ferramentas de desenho dentre outros, expressar ideias.
- **Exemplos (literal):** O professor poderá utilizar uma ferramenta de desenho para os alunos criarem uma figura que represente suas férias ou algum evento importante.

#### EF03CO09 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Segurança e responsabilidade no uso da tecnologia
- **Habilidade (literal):** (EF03CO09) Reconhecer o potencial impacto do compartilhamento de informações pessoais ou de seus pares em meio digital.
- **Página:** PDF p.26 (impressa 22); explicação/exemplos: PDF p.27 (impressa 23)
- **Explicação da habilidade (literal):** A proposta nesta habilidade é que o aluno possa identificar alguns dos principais impactos de compartilhar informações pessoais com colegas ou pessoas em meio digital, como por exemplo endereço, nomes das pessoas da família, onde estuda, onde mora. Essas informações podem ser utilizadas por pessoas de forma mal-intencionadas, quando os alunos trocam informações online por celular, computador ou até mesmo quando estão jogando na internet.
- **Exemplos (literal):** O professor poderá apresentar um caso em que foram utilizados dados roubados de pessoas, solicitando aos alunos que destaquem o que pode ter acontecido para que os dados pudessem ter sido roubados. Poderá ainda, a partir do que foi levantado pelos alunos, criar um painel com imagens dos dispositivos computacionais como tablets, celular, computador, apontando em cada um os impactos de acordo com o que mais se utiliza nesses dispositivos.

### 4º ano (8 habilidades)

#### EF04CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Matrizes e registros
- **Habilidade (literal):** (EF04CO01) Reconhecer objetos do mundo real e/ou digital que podem ser representados através de matrizes que estabelecem uma organização na qual cada componente está em uma posição definida por coordenadas, fazendo manipulações simples sobre estas representações.
- **Página:** PDF p.28 (impressa 24); explicação/exemplos: PDF p.29 (impressa 25)
- **Explicação da habilidade (literal):** Informações podem ser organizadas em estruturas, denominadas estruturas de dados. Essas estruturas permitem uma melhor compreensão e também facilitam a manipulação das informações. Uma estrutura de dados esconde a particularidade de diferentes informações, permitindo que sejam vistas como objetos únicos, ou seja, é uma forma de abstração. Matrizes são um tipo de estrutura de dados organizadas em linhas e colunas assim como as tabelas. As matrizes possuem um tamanho pré-definido e todos os dados que fazem parte da estrutura são do mesmo tipo. Um dado específico é acessado em uma matriz através de coordenadas (x,y) que indicam a linha e a coluna em que esse se localiza. Matrizes compostas de uma única linha são denominadas vetores. A ideia aqui é que os alunos consigam identificar objetos estruturados no mundo real que possam ser caracterizados como matrizes e usem algum tipo de representação (podendo ser visual) para ilustrá-los. Além disso, devem realizar manipulações simples sobre essas representações como recuperar e alterar informações nas matrizes. Exemplos de objetos que podem ser caracterizados como matrizes: tabuleiro de batalha naval, tabuleiro de xadrez, caixa de ovos, organização de classes em uma sala, janelas na fachada de um prédio etc.
- **Exemplos (literal):** O professor pode solicitar que os alunos construam o tabuleiro (usando uma matriz) e joguem a batalha naval, onde os tiros são dados informando as coordenadas no tabuleiro. Outra atividade que pode ser feita é apresentar diferentes fachadas de prédios e solicitar que os alunos representem a distribuição das janelas por matrizes, registrando nas correspondentes coordenadas as características de cada janela (por exemplo, aberta ou fechada, com cortina ou não, com persiana ou não). Com essas representações, os alunos podem fazer um jogo estilo "cara a cara" onde cada jogador escolhe secretamente uma janela (por exemplo 2ª janela do 3º andar) e o adversário deve descobrir a janela escolhida. Para isso, os jogadores devem fazer perguntas, sobre as características das janelas, que permitam ir descartando janelas até descobrir a janela escolhida pelo adversário. O registro das janelas descartadas deve ser feito na matriz que representa a fachada do prédio.

#### EF04CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Matrizes e registros
- **Habilidade (literal):** (EF04CO02) Reconhecer objetos do mundo real e/ou digital que podem ser representados através de registros que estabelecem uma organização na qual cada componente é identificado por um nome, fazendo manipulações sobre estas representações.
- **Página:** PDF p.28 (impressa 24); explicação/exemplos: PDF p.29 (impressa 25)
- **Explicação da habilidade (literal):** Informações podem ser organizadas em estruturas, denominadas estruturas de dados. Essas estruturas permitem uma melhor compreensão e também facilitam a manipulação das informações. Uma estrutura de dados esconde a particularidade de diferentes informações, permitindo que sejam vistas como objetos únicos, ou seja, é uma forma de abstração. Registros, que são agrupamentos de informações, são um tipo de estrutura de dados que possui um tamanho pré-definido e os dados agrupados podem ser de diferentes tipos. Uma informação específica de um registro é acessada através de um identificador (ou nome) associado a ela. A ideia aqui é que os alunos consigam identificar objetos estruturados no mundo real que possam ser caracterizados como registros e usem algum tipo de representação (podendo ser visual) para ilustrá-los. Além disso, devem realizar manipulações simples sobre essas representações como recuperar e alterar informações nos registros. Exemplos de objetos que podem ser caracterizados como registros: carteira de estudante, boletim, ficha de cadastro de aluno, descrição de qualquer objeto/pessoa (escolhendo um conjunto de atributos) etc.
- **Exemplos (literal):** O professor pode distribuir imagens de documentos de identidade de pessoas fictícias e solicitar que os alunos identifiquem quais informações estão disponíveis nos documentos, como por exemplo nome, registro geral, filiação, naturalidade, data de nascimento etc. Pedir que os alunos separem os documentos cujas pessoas tenham nascido em um determinado ano ou tenham nascido em uma determinada cidade. O docente pode ainda solicitar que identifiquem qual é a cidade em que a maioria das pessoas nasceu. Outra atividade que pode ser feita é solicitar que os alunos, em grupos, criem um formulário para coletar informações anônimas sobre os colegas como características físicas, gostos sobre comida, time de futebol, jogo/brincadeira, filmes etc. Após distribuir aos colegas de grupos diferentes para que completem e devolvam ao grupo. De posse dos formulários preenchidos, os grupos devem identificar qual o colega que preencheu cada formulário.

#### EF04CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Algoritmos com repetições simples e aninhadas
- **Habilidade (literal):** (EF04CO03) Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, que incluam sequências e repetições simples e aninhadas (iterações definidas e indefinidas), para resolver problemas de forma independente e em colaboração.
- **Página:** PDF p.30 (impressa 26); explicação/exemplos: PDF p.31 (impressa 27)
- **Explicação da habilidade (literal):** Os algoritmos aqui devem ser descritos através de sequências de instruções que podem ser repetidas. As repetições, aqui, podem ser aninhadas, isto é, um ciclo de repetição pode conter outro.
- **Exemplos (literal):** Imaginando que alguém quer lavar as janelas de um prédio com 10 andares e 20 janelas por andar. A pessoas pode lavar as 20 janelas de um andar, e depois ir para o próximo andar (até chegar ao último andar). Este é um algoritmo que envolve uma repetição aninhada: A pessoa vai repetir 10 vezes a tarefa de lavar 20 janelas, que por sua vez, repete 20 vezes a tarefa de lavar uma janela.

#### EF04CO04 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Codificação da informação
- **Habilidade (literal):** (EF04CO04) Entender que para guardar, manipular e transmitir dados deve-se codificá-los de alguma forma que seja compreendida pela máquina (formato digital).
- **Página:** PDF p.30 (impressa 26); explicação/exemplos: PDF p.31 (impressa 27)
- **Explicação da habilidade (literal):** Um processador é formado por circuitos eletrônicos que operam apenas em dois níveis de tensão. Por isso, o sistema binário (0 e 1) é o sistema de numeração usado para codificação em formato digital. Isso implica que para que um computador possa guardar, manipular e transmitir dados, precisamos codificá-los utilizando diferentes estratégias.
- **Exemplos (literal):** Pode-se utilizar a tabela ASCII de codificação de caracteres. Por exemplo, quando se utiliza a tabela ASCII de codificação, a letra "A" é representada pelo número decimal 65, que é codificado em binário como 1000001.

#### EF04CO05 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Codificação da informação
- **Habilidade (literal):** (EF04CO05) Codificar diferentes informações para representação em computador (binária, ASCII, atributos de pixel, como RGB etc.).
- **Página:** PDF p.30 (impressa 26); explicação/exemplos: PDF p.31 (impressa 27)
- **Explicação da habilidade (literal):** Existem diferentes estratégias de representação em formato digital para diferentes tipos de informação. Conhecê-las é um passo importante para o desenvolvimento de algoritmos que trabalhem com tipos diferentes de informação.
- **Exemplos (literal):** Pode-se utilizar como exemplos a tabela ASCII, que especifica como codificar caracteres em formato digital, ou os formatos de imagem 'Portable BitMap' e 'Portable GrayMap', que codificam uma imagem de forma simples usando uma matriz de 0 e 1 (branco e preto) ou com uma matriz com valores entre 0 e 255 (tons de cinza), respectivamente.

#### EF04CO06 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Uso de tecnologias computacionais
- **Habilidade (literal):** (EF04CO06) Usar diferentes ferramentas computacionais para criação de conteúdo (textos, apresentações, vídeos etc.).
- **Página:** PDF p.30 (impressa 26); explicação/exemplos: PDF p.31 (impressa 27)
- **Explicação da habilidade (literal):** O objetivo desta habilidade é que o aluno possa explorar diversas ferramentas computacionais como editor de texto, editor de imagem, editor de apresentações, programa de história em quadrinhos, animação dentre outros, para produzir conteúdo em projetos, atividades diversas.
- **Exemplos (literal):** O professor poderá propor um projeto de criação de uma história digital ou um vídeo de curta duração, em que os alunos experimentam os recursos de um editor de texto ou de vídeo.

#### EF04CO07 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Segurança e responsabilidade no uso da tecnologia
- **Habilidade (literal):** (EF04CO07) Demonstrar postura ética nas atividades de coleta, transferência, guarda e uso de dados.
- **Página:** PDF p.30 (impressa 26); explicação/exemplos: PDF p.31 (impressa 27)
- **Explicação da habilidade (literal):** Propõe-se que o aluno reflita sobre aspectos éticos relacionados a manipulação de dados, como por exemplo quando assiste e faz download, compartilha uma imagem, dentre outros.
- **Exemplos (literal):** Construção de um painel, a partir das imagens de tecnologias como o celular e computador, em que os alunos poderão destacar ações importantes de quando se manipula um dado como imagem, música, vídeo, informação, como verificar as permissões, autoria, dentre outros.

#### EF04CO08 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Segurança e responsabilidade no uso da tecnologia
- **Habilidade (literal):** (EF04CO08) Reconhecer a importância de verificar a confiabilidade das fontes de informações obtidas na Internet.
- **Página:** PDF p.30 (impressa 26); explicação/exemplos: PDF p.31 (impressa 27)
- **Explicação da habilidade (literal):** Nesta habilidade espera-se que os alunos possam reconhecer que, ao se obter informações na Internet, é preciso identificar as suas fontes e se elas são seguras e a informação é confiável.
- **Exemplos (literal):** O professor poderá organizar casos em que se precisa de determinadas informações e ao se deparar com elas, se verifica que muitas dessas informações estão equivocadas, comparando páginas que tratam do mesmo tema, mas com informações diferentes como por exemplo em uma biografia.

### 5º ano (11 habilidades)

#### EF05CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Listas e grafos
- **Habilidade (literal):** (EF05CO01) Reconhecer objetos do mundo real e/ou digital que podem ser representados através de listas que estabelecem uma organização na qual há um número variável de itens dispostos em sequência, fazendo manipulações simples sobre estas representações.
- **Página:** PDF p.32 (impressa 28); explicação/exemplos: PDF p.33 (impressa 29)
- **Explicação da habilidade (literal):** Listas são estruturas de dados que agrupam itens organizados (logicamente) um depois do outro. As listas não têm um tamanho pré-definido, o que permite a resolução de problemas que tratam argumentos de diferentes tamanhos (um algoritmo que descreve como gerenciar uma fila de pessoas em um caixa é o mesmo, independentemente do tamanho da fila). A ideia aqui é que os alunos consigam identificar objetos estruturados no mundo real que possam ser caracterizados como listas e usem algum tipo de representação (podendo ser visual) para ilustrá-los. Além disso, devem realizar manipulações simples sobre essas representações como recuperar, alterar e inserir informações nas listas. Exemplos de objetos que podem ser representados usando listas: filas de pessoas, pilhas de cartas, lista de itens, pilha de pratos, lista de alunos de uma turma, lista de notas musicais etc.
- **Exemplos (literal):** O professor pode fornecer um monte de cartas agrupadas por naipes e em cada naipe as cartas estão ordenadas por seus valores. Fornecer novas cartas, solicitar que os alunos as incluam no baralho mantendo a ordem e registrem as cartas vizinhas. O professor também pode solicitar que todas as cartas de um determinado valor sejam substituídas por cartas curingas ou retiradas do monte. Outra tarefa que pode ser dada é fazer a busca por uma carta específica que pode ou não estar no monte de cartas.

#### EF05CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Listas e grafos
- **Habilidade (literal):** (EF05CO02) Reconhecer objetos do mundo real e digital que podem ser representados através de grafos que estabelecem uma organização com uma quantidade variável de vértices conectados por arestas, fazendo manipulações simples sobre estas representações.
- **Página:** PDF p.32 (impressa 28); explicação/exemplos: PDF p.33 (impressa 29)
- **Explicação da habilidade (literal):** Grafos são um tipo de estrutura usada para representar relações entre objetos. Eles são descritos por vértices (objetos) e arestas (relações). Os grafos também não têm um tamanho pré-definido, o que permite a resolução de problemas que tratam argumentos de diferentes tamanhos (Um algoritmo que encontra um caminho em um mapa pode ter como entrada tanto um mapa de uma região como um mapa de um país.). A ideia aqui é que os alunos consigam identificar objetos estruturados no mundo real que possam ser caracterizados como grafos e usem algum tipo de representação (podendo ser visual) para ilustrá-los. Além disso, devem realizar manipulações simples sobre essas representações como recuperar informações ou encontrar caminhos nos grafos. Exemplos de objetos que podem ser representados usando grafos: mapas, redes sociais, internet, redes de computadores, árvores genealógicas, chaveamento de times em um campeonato etc.
- **Exemplos (literal):** O professor pode distribuir, para diferentes grupos os alunos, mapas do bairro onde alguns prédios estão marcados. Pedir que eles tracem linhas ligando esses prédios sempre que houver um caminho entre eles sem passar na frente de outro (dentre os marcados). Marcar na linha traçada o número de quadras de cada caminho considerado. Pedir que os grupos comparem seus grafos para verificar se todos tem as mesmas arestas ou não e qual o número de quadras dos caminhos encontrados. Depois pode-se construir conjuntamente a representação do grafo, considerando os menores caminhos encontrados dentre os resultados de cada grupo. Com a representação única pedir que tracem rotas passando por determinados prédios, calculando o número de quadras que se deve andar para chegar no destino. Voltar ao mapa e traçar as rotas identificadas no grafo, nas ruas do bairro. O professor pode distribuir os perfis fictícios de diferentes pessoas em alguma rede social, indicando amigos comuns entre os donos dos perfis. Pedir que representem a relação de amizade através de um grafo, no qual as pessoas são representadas por vértices e a amizade pelas arestas. Depois fazer perguntas sobre amigos comuns, "distância" de amizades etc.

#### EF05CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Lógica computacional
- **Habilidade (literal):** (EF05CO03) Realizar operações de negação, conjunção e disjunção sobre sentenças lógicas e valores 'verdadeiro' e 'falso'.
- **Página:** PDF p.32 (impressa 28); explicação/exemplos: PDF p.33 (impressa 29)
- **Explicação da habilidade (literal):** Os valores de sentenças lógicas podem ser modificados ou combinados usando operações lógicas como negação (NÃO), conjunção (E) e disjunção (OU). A operação da negação modifica o valor da sentença lógica invertendo seu valor, isto é, uma sentença verdadeira torna-se falsa quando aplicada a operação de negação e vice-versa.
- **Exemplos (literal):** O professor pode apresentar diferentes sentenças lógicas e solicitar que os alunos determinem seus valores verdade, como por exemplo: Cinco é maior que seis. (Falso) Cinco NÃO é maior que seis. (Verdadeiro) Cinco é maior que seis E maior que dois. (Falso) Cinco é maior que seis OU maior que dez. (Falso) Cinco é maior que seis OU maior que dois. (Verdadeiro)

#### EF05CO04 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Algoritmos com seleção condicional
- **Habilidade (literal):** (EF05CO04) Criar e simular algoritmos representados em linguagem oral, escrita ou pictográfica, que incluam sequências, repetições e seleções condicionais para resolver problemas de forma independente e em colaboração.
- **Página:** PDF p.34 (impressa 30); explicação/exemplos: PDF p.35 (impressa 31)
- **Explicação da habilidade (literal):** Além de construir algoritmos com sequências de instruções, repetidas ou não, muitas vezes é necessário fazer escolhas sobre qual ação a ser executada a seguir. Escolhas são feitas a partir de situações (condições definidas por sentenças lógicas), como, por exemplo, ao chegar em um semáforo, dependendo de sua cor, a ação a ser realizada é diferente.
- **Exemplos (literal):** O professor pode solicitar que os alunos simulem um algoritmo que descreve o que fazer para atravessar uma rua com semáforo usando a instrução de seleção condicional: um trecho deste algoritmo poderia ser: "se o semáforo estiver vermelho OU amarelo, aguardar na calçada, caso contrário, atravessar a rua". Além disso, pode solicitar que os alunos determinem os passos de um algoritmo que faça uso da seleção condicional, como por exemplo, definir as ações que devem ser realizadas ao chegar em algum local caso este esteja aberto ou fechado.

#### EF05CO05 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Arquitetura de computadores
- **Habilidade (literal):** (EF05CO05) Identificar os componentes principais de um computador (dispositivos de entrada/saída, processadores e armazenamento).
- **Página:** PDF p.34 (impressa 30); explicação/exemplos: PDF p.35 (impressa 31)
- **Explicação da habilidade (literal):** O objetivo é começar a ensinar ao aluno os elementos principais que compõem a arquitetura de um computador: dispositivos de entrada/saída, processadores e dispositivos de armazenamento temporários (ex: memória RAM) e persistentes (ex: disco rígido).
- **Exemplos (literal):** Explicar os componentes básicos dos computadores e suas funções: processador, memória, e exemplos de diferentes dispositivos de entrada e saída.

#### EF05CO06 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Armazenamento de dados
- **Habilidade (literal):** (EF05CO06) Reconhecer que os dados podem ser armazenados em um dispositivo local ou remoto.
- **Página:** PDF p.34 (impressa 30); explicação/exemplos: PDF p.35 (impressa 31)
- **Explicação da habilidade (literal):** Os dispositivos físicos de um computador são gerenciados por um software que denominamos Sistema Operacional. O objetivo da habilidade é explicitar a existência desse software e mostrar que é ele o responsável por gerenciar os recursos de um computador (define qual programa pode utilizar o processador, gerencia os dispositivos físicos da máquina etc.)
- **Exemplos (literal):** Os dispositivos físicos que compõem um computador não funcionam sozinhos. É preciso mostrar que a operação desses dispositivos é controlada por um software que denominamos Sistema Operacional. É possível falar sobre algumas das funções de um sistema operacional (gerenciamento da memória, de sistemas de arquivos, de dispositivos de entrada e saída como teclado, mouse, monitores, impressoras etc.). Também é possível mostrar que existem vários Sistemas Operacionais diferentes (Windows, Linux, macOS etc.)

#### EF05CO07 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Sistema operacional
- **Habilidade (literal):** (EF05CO07) Reconhecer a necessidade de um sistema operacional para a execução de programas e gerenciamento do hardware.
- **Página:** PDF p.34 (impressa 30); explicação/exemplos: PDF p.35 (impressa 31)
- **Explicação da habilidade (literal):** Os dados de um usuário podem ser armazenados em um dispositivo de armazenamento acoplado ao computador utilizado (disco rígido, disco SSD etc.), em dispositivos removíveis (pen drives, discos rígidos etc.) ou serem transmitidos e armazenados em outros computadores ligados à Internet (armazenamento na nuvem). Reconhecer a necessidade de armazenar dados em dispositivos de armazenamento permitirá a compreensão do conceito de sistemas de arquivos.
- **Exemplos (literal):** Pode-se exemplificar os diferentes dispositivos de armazenamento de dados existentes, mostrar que os arquivos são organizados de forma diferentes neles e, para cada dispositivo, mostrar claramente se o dispositivo é local (acoplado permanentemente ao computador do usuário) ou remoto (removível ou dispositivo de armazenamento na Internet).

#### EF05CO08 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Segurança e responsabilidade no uso da tecnologia
- **Habilidade (literal):** (EF05CO08) Acessar as informações na Internet de forma crítica para distinguir os conteúdos confiáveis de não confiáveis.
- **Página:** PDF p.36 (impressa 32); explicação/exemplos: PDF p.37 (impressa 33)
- **Explicação da habilidade (literal):** Nesta habilidade é importante que os alunos possam refletir e acessar informações em buscas na Internet criticamente, identificando características de conteúdos prejudiciais, informações confiáveis, notícias falsas.
- **Exemplos (literal):** O professor pode propor um estudo comparativo entre sites de jornais oficiais e blogs para falar sobre as fontes de informação, considerando sua confiabilidade.

#### EF05CO09 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Segurança e responsabilidade no uso da tecnologia
- **Habilidade (literal):** (EF05CO09) Usar informações considerando aplicações e limites dos direitos autorais em diferentes mídias digitais.
- **Página:** PDF p.36 (impressa 32); explicação/exemplos: PDF p.37 (impressa 33)
- **Explicação da habilidade (literal):** O objetivo desta habilidade é que o aluno possa utilizar informações e dados na Internet reconhecendo os direitos autorais, como por exemplo de uma música, um filme, um livro, e os cuidados em seu compartilhamento e uso pessoal.
- **Exemplos (literal):** O aluno poderá criar um portfólio com imagens de personagens de desenhos animados em que ele poderá citar as fontes e propor um formato em que considera todos os direitos autorais

#### EF05CO10 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Uso de tecnologias computacionais
- **Habilidade (literal):** (EF05CO10) Expressar-se crítica e criativamente na compreensão das mudanças tecnológicas no mundo do trabalho e sobre a evolução da sociedade.
- **Página:** PDF p.36 (impressa 32); explicação/exemplos: PDF p.37 (impressa 33)
- **Explicação da habilidade (literal):** Espera-se que o aluno possa expressar-se crítica e criativamente por meio de dispositivos computacionais ou não, demonstrando compreensão das mudanças que as tecnologias trazem ao cotidiano, incluindo mundo do trabalho.
- **Exemplos (literal):** Nessa habilidade, o aluno poderá criar uma animação em computador ou papel sobre alguma impressão que ele tenha sobre um impacto da tecnologia na sociedade, como por exemplo uso do celular para mandar mensagem de áudio ao invés de uma chamada, comum no cotidiano das pessoas.

#### EF05CO011 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Uso de tecnologias computacionais
- **Habilidade (literal):** (EF05CO011) Identificar a adequação de diferentes tecnologias computacionais na resolução de problemas.
- **Página:** PDF p.36 (impressa 32); explicação/exemplos: PDF p.37 (impressa 33)
- **Explicação da habilidade (literal):** Nesta habilidade propõe-se que os alunos possam compreender diferentes necessidades de uso das tecnologias computacionais, como por exemplo porque usamos um computador para criar uma história em quadrinhos e usamos um celular para fazer uma ligação telefônica.
- **Exemplos (literal):** O professor pode propor um jogo em que apresenta alguns problemas que precisam de solução usando diferentes tecnologias e os alunos individualmente ou em grupos buscam a solução escolhendo a melhor tecnologia considerando diferentes critérios.
- Nota: o PDF imprime este código como "EF05CO011" (3 dígitos). Por sequência (EF05CO01–10 + este), o código pretendido é EF05CO11; use o literal "EF05CO011" ao citar o documento e a forma normalizada só em buscas.

### 1º ao 5º ano — tabela "POR ETAPA" (9 habilidades)

#### EF15CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Organização e representação da informação
- **Habilidade (literal):** (EF15CO01) Identificar as principais formas de organizar e representar a informação de maneira estruturada (matrizes, registros, listas e grafos) ou não estruturada (números, palavras, valores verdade).
- **Página:** PDF p.38 (impressa 34); explicação/exemplos: PDF p.39 (impressa 35)
- **Explicação da habilidade (literal):** Objetos de um mesmo conjunto podem ser organizados e agrupados de diferentes maneiras, enfatizando as características desejadas. A organização adequada pode facilitar a busca por um objeto específico dentro deste conjunto.
- **Exemplos (literal):** O professor pode pedir que os alunos organizem um conjunto de personagens por gênero, cor dos olhos, idade, tamanho, nacionalidade etc. Também pode sugerir que os alunos organizem um conjunto de figuras geométricas por cor, por tipo de figura, por tamanho das figuras etc.

#### EF15CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Algoritmos
- **Habilidade (literal):** (EF15CO02) Construir e simular algoritmos, de forma independente ou em colaboração, que resolvam problemas simples e do cotidiano com uso de sequências, seleções condicionais e repetições de instruções.
- **Página:** PDF p.38 (impressa 34); explicação/exemplos: PDF p.39 (impressa 35)
- **Explicação da habilidade (literal):** Ao explicar para alguém como realizar uma tarefa (resolver um problema), se está criando um algoritmo. Esses algoritmos podem ser construídos a partir de um conjunto de passos desordenados, onde o aluno deve identificar a sequência em que esses passos devem ser executados, ou podem ser construídos partindo do zero, na qual esses passos também devem ser determinados, além da sequência desses. Pode-se usar linguagem textual, oral ou pictográfica para descrever os passos de um algoritmo.
- **Exemplos (literal):** O professor pode fornecer imagens que descrevem os passos para construir um objeto usando peças do tipo 'Lego' e solicitar que os alunos as organizem em uma sequência que permita construir o objeto. Ou ainda, o professor pode solicitar que os alunos expliquem, oralmente ou através de sequências de desenhos, como se joga esconde-esconde ou qualquer outro tipo de jogo.

#### EF15CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Lógica computacional
- **Habilidade (literal):** (EF15CO03) Realizar operações de negação, conjunção e disjunção sobre sentenças lógicas e valores 'verdadeiro' e 'falso'.
- **Página:** PDF p.38 (impressa 34); explicação/exemplos: PDF p.39 (impressa 35)
- **Explicação da habilidade (literal):** As sentenças lógicas são sentenças declarativas que representam a constatação de um fato pelo emissor, podendo ser afirmativas ou negativas. Quando se faz uma declaração, ela pode ser "verdadeira" ou "falsa". Esses termos definem os possíveis valores (verdade) para as sentenças lógicas. Comparações de tamanho, peso ou cor de objetos tem como resultado um valor lógico ("verdadeiro" ou "falso"). O valor de uma sentença lógica pode ser modificado usando a operação de negação, indicada por termos como NÃO e NÃO É VERDADE QUE.
- **Exemplos (literal):** O professor pode apresentar diferentes sentenças lógicas e solicitar que os alunos determinem seus valores verdade, como por exemplo: • Cinco é maior que seis. (Falso) • Cinco NÃO é maior que seis. (Verdadeiro) • A raiz é uma das partes de uma planta. (Verdadeiro) • A raiz NÃO é uma das partes de uma planta. (Falso)

#### EF15CO04 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento:** Decomposição
- **Habilidade (literal):** (EF15CO04) Aplicar a estratégia de decomposição para resolver problemas complexos, dividindo esse problema em partes menores, resolvendo-as e combinando suas soluções.
- **Página:** PDF p.38 (impressa 34); explicação/exemplos: PDF p.39 (impressa 35)
- **Explicação da habilidade (literal):** Decomposição é uma das principais técnicas de resolução de problemas, na qual um problema é dividido em subproblemas, os quais são resolvidos independentemente, e cujas soluções são combinadas para construir a solução do problema original. Algumas vantagens da decomposição são: - permitir uma melhor organização e visualização do problema e da solução; - facilitar o trabalho em grupo; - permitir que possamos reutilizar as soluções dos subproblemas em outros problemas.
- **Exemplos (literal):** Criar uma receita (algoritmo) que descreva a tarefa (problema) de preparar o café da manhã, pode-se dividir essa tarefa em duas etapas (subproblemas): preparar o café e fazer um sanduíche. Cada etapa pode ser descrita por receitas independentes, criadas pela mesma pessoa ou pessoas diferentes. A solução do problema inicial é obtida combinando as duas receitas (algoritmos). Uma possível combinação é realizar todos os passos da receita do sanduíche e depois todos os passos da receita do café. Outra combinação poderia intercalar os passos das duas receitas, podendo, por exemplo, iniciar aquecendo a água para o café, após preparar o sanduíche e por fim terminar o café.

#### EF15CO05 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Codificação da informação
- **Habilidade (literal):** (EF15CO05) Codificar a informação de diferentes formas, entendendo a importância desta codificação para o armazenamento, manipulação e transmissão em dispositivos computacionais.
- **Página:** PDF p.40 (impressa 36); explicação/exemplos: PDF p.41 (impressa 37)
- **Explicação da habilidade (literal):** A Computação emprega diferentes técnicas para organizar dados de forma estruturada para representar informação. Cada tipo de informação possui uma estratégia de representação. Textos podem ser representados como uma sequência de números decimais, onde cada número representa um caractere (como é feito com o uso da tabela ASCII), uma imagem pode ser representada como uma sequência de números decimais que definem a cor de cada elemento de um reticulado uniforme que divide a imagem (pixel) etc.
- **Exemplos (literal):** Mostrar que para representar informação às vezes é necessário combinar diferentes tipos de dados. A informação sobre uma data pode ser recuperada pelo processamento de uma composição de dados de um dia, de um mês e de um ano em uma determinada ordem. Imagens podem ser representados por composições de cores em determinados pontos (pixels) etc.

#### EF15CO06 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Funcionamento de dispositivos computacionais
- **Habilidade (literal):** (EF15CO06) Conhecer os componentes básicos de dispositivos computacionais, entendendo os princípios de seu funcionamento.
- **Página:** PDF p.40 (impressa 36); explicação/exemplos: PDF p.41 (impressa 37)
- **Explicação da habilidade (literal):** Para compreender o funcionamento dos computadores, é importante entender que uma máquina disponibiliza um conjunto de instruções (as operações) que, se realizadas em uma dada sequência (algoritmo), produzem algum resultado.
- **Exemplos (literal):** Nesta etapa, o aluno poderia começar a identificar que alguns conjuntos de instruções bem definidos (operações aritméticas simples de uma calculadora, operações de dobradura etc.) podem ser usados em sequências bem definidas para produzir coisas (o cálculo de uma expressão simples, um origami etc.).

#### EF15CO07 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento:** Sistema Operacional
- **Habilidade (literal):** (EF15CO07) Conhecer o conceito de Sistema Operacional e sua importância na integração entre software e hardware.
- **Página:** PDF p.40 (impressa 36); explicação/exemplos: PDF p.41 (impressa 37)
- **Explicação da habilidade (literal):** O objetivo da habilidade é mostrar aos alunos que em seu cotidiano existem dispositivos físicos (celulares, computadores, calculadoras, máquinas de costura etc.) que são controlados por algo que segue uma sequência de passos lógicos (um app do celular, uma pessoa com a calculadora, uma costureira) etc.
- **Exemplos (literal):** Utilizar dispositivos do cotidiano do aluno para diferenciar o dispositivo físico (hardware) daquilo que o controla (software).

#### EF15CO08 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Uso de artefatos computacionais
- **Habilidade (literal):** (EF15CO08) Reconhecer e utilizar tecnologias computacionais para pesquisar e acessar informações, expressar-se crítica e criativamente e resolver problemas.
- **Página:** PDF p.40 (impressa 36); explicação/exemplos: PDF p.41 (impressa 37)
- **Explicação da habilidade (literal):** A proposta nessa habilidade é que o aluno verifique as diferentes características das tecnologias de informação e comunicação, identificando como funcionam, principais aspectos, bem como reconhecendo os diferentes usos no dia a dia das pessoas dentro e fora da escola.
- **Exemplos (literal):** Apresentar imagens de diferentes tecnologias (celular, tablets, computador, dentre outros) destacando características de cada uma delas como tamanho, tipos, bem como diferentes usos do no seu cotidiano, celular para ligações, acessar informações, computador para trabalhar com documentos, produzir conteúdo, dentre outros. Criar um portfólio de tecnologias com imagens de tecnologias;

#### EF15CO09 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento:** Segurança e responsabilidade no uso da tecnologia computacional
- **Habilidade (literal):** (EF15CO09) Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Página:** PDF p.40 (impressa 36); explicação/exemplos: PDF p.41 (impressa 37)
- **Explicação da habilidade (literal):** Nesta habilidade temos a perspectiva de trazer um panorama sobre os cuidados com a segurança ao usar dispositivos como celular, tablets, computadores dentre outros (roubo de dados em dispositivos físicos, rastro de dados online quando da utilização de jogos por exemplo etc.). Temos também a perspectiva da responsabilidade ao usar as tecnologias, principalmente quanto aos direitos e deveres como cuidado com propriedade intelectual dentre outros.
- **Exemplos (literal):** O professor poderá propor atividades de comparação entre a segurança que temos em nossas casas como fechaduras, nos carros com os alarmes, nos cuidados com nossos itens pessoais, comparando com a necessidade de cuidados quando estamos na internet, ao conversar com pessoas desconhecidas, fornecendo informação pessoais. Além disso, é possível trabalhar com atividades de criação de pinturas ou desenhos que demonstrem de quem é cada um deles, apresentando os princípios de direitos autorias e da propriedade intelectual.


> Nota (EF15): na tabela "POR ETAPA – 1º ao 5º ANO", os códigos são EF15CO01–09 ("15" = 1º ao 5º ano). São habilidades agregadas; vários textos de exemplos dessa tabela coincidem literalmente com os de habilidades de anos específicos (conferido por comparação: ex.: EF15CO01 = EF01CO01; EF15CO02 = EF01CO03; EF15CO04 = EF03CO03; EF15CO05 = EF03CO05; EF15CO06 = EF02CO03).

## 5. Ensino Fundamental — Anos Finais (6º ao 9º ano)

### 6º ano (10 habilidades)

#### EF06CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Tipos de dados
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF06CO01) Classificar informações, agrupando-as em coleções (conjuntos) e associando cada coleção a um ‘tipo de dados’
- **Página:** PDF p.42 (impressa 38); explicação/exemplos: PDF p.43 (impressa 39)
- **Explicação da habilidade (literal):** As informações são armazenadas de diferentes maneiras, dependendo do tipo de dado que ela representa. Basicamente existem três tipos primitivos de dados: inteiros, real e string.
- **Exemplos (literal):** Encontrar um Ás em um baralho, precisa-se de um baralho (lista de cartas) e, o resultado é uma carta; para calcular a média das provas dos alunos de uma turma, precisa-se da lista de provas dos alunos, e o resultado é um número.

#### EF06CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Linguagem de programação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF06CO02) Elaborar algoritmos que envolvam instruções sequenciais, de repetição e de seleção usando uma linguagem de programação.
- **Página:** PDF p.42 (impressa 38); explicação/exemplos: PDF p.43 (impressa 39)
- **Explicação da habilidade (literal):** Existem diferentes linguagens de programação que podem ser usadas para descrever algoritmos em diferentes níveis de abstração, como linguagens visuais, orientadas a objetos, funcionais, entre outras. Uma ou mais linguagens podem ser escolhidas para serem adotadas.
- **Exemplos (literal):** Calcular a média de notas de uma turma em uma dada disciplina e informar se o resultado está acima da média do colégio.

#### EF06CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Linguagem de programação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF06CO03) Descrever com precisão a solução de um problema, construindo o programa que implementa a solução descrita.
- **Página:** PDF p.42 (impressa 38); explicação/exemplos: PDF p.43 (impressa 39)
- **Explicação da habilidade (literal):** É importante que se consiga expressar a solução do problema (algoritmo) em português, compreendendo que o programa é apenas uma descrição deste algoritmo em uma linguagem de programação. O aluno precisa entender que o mais importante é a construção do algoritmo. Notem que a ideia aqui não é apenas descrever as linhas de código em português, mas sim descrever em um alto nível de abstração como o problema é resolvido.
- **Exemplos (literal):** Desenvolver um programa que: (1) "Se o ponteiro do mouse tocar no animal então o animal andará 10 passos, 10 vezes seguidas." (2) "Dada uma pilha de cartas, se a pilha estiver vazia, dizer que não há ás; se a primeira carta for um ás, dizer que há ás na pilha, senão, remover a primeira carta e verificar se há ás no resto da pilha."

#### EF06CO04 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Estratégias de solução de problemas > Decomposição
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Empregar diferentes estratégias da Computação (decomposição, generalização e reúso) para construir a solução de problemas.
- **Habilidade (literal):** (EF06CO04) Construir soluções de problemas usando a técnica de decomposição e automatizar tais soluções usando uma linguagem de programação.
- **Página:** PDF p.42 (impressa 38); explicação/exemplos: PDF p.43 (impressa 39)
- **Explicação da habilidade (literal):** Decomposição é uma das principais técnicas de resolução de problemas, onde um problema é dividido em subproblemas, os quais são resolvidos independentemente, e cujas soluções são combinadas para construir a solução do problema original. Algumas vantagens da decomposição são: permitir uma melhor organização e visualização do problema e da solução; facilitar o trabalho em grupo; permitir que possamos reutilizar as soluções dos subproblemas em outros problemas.
- **Exemplos (literal):** Decompor o problema de desenhar imagens em subproblemas de desenhar formas básicas, compondo as subsoluções por meio de operações sobre imagens (sobrepor, posicionar ao lado etc.). Decompor o problema de desenhar uma casa em subproblemas de desenhar polígonos regulares (retângulos, quadrados, triângulos), compondo essas formas com as operações sobre imagens (rotação, sobreposição etc.).

#### EF06CO05 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Estratégias de solução de problemas > Generalização
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Empregar diferentes estratégias da Computação (decomposição, generalização e reúso) para construir a solução de problemas.
- **Habilidade (literal):** (EF06CO05) Identificar os recursos ou insumos necessários (entradas) para a resolução de problemas, bem como os resultados esperados (saídas), determinando os respectivos tipos de dados, e estabelecendo a definição de problema como uma relação entre entrada e saída.
- **Página:** PDF p.42 (impressa 38); explicação/exemplos: PDF p.43 (impressa 39)
- **Explicação da habilidade (literal):** Definir problemas é uma habilidade muito importante, pois é o primeiro passo da solução. A definição de um problema se dá identificando quais são os tipos de entradas necessárias (insumos/ informações) e qual o tipo da saída. Como a solução (algoritmo) deve ser genérica, se define um problema em termos dos tipos das entradas e saída. O objetivo aqui NÃO é propor soluções de problemas, e sim definir o que é necessário para resolvê-los e qual será o resultado esperado.
- **Exemplos (literal):** Encontrar um Ás em um baralho, precisa-se de um baralho (lista de cartas) e, o resultado é uma carta; para calcular a média das provas dos alunos de uma turma, precisa-se da lista de provas dos alunos, e o resultado é um número.

#### EF06CO06 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Estratégias de solução de problemas > Generalização
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Empregar diferentes estratégias da Computação (decomposição, generalização e reúso) para construir a solução de problemas.
- **Habilidade (literal):** (EF06CO06) Comparar diferentes casos particulares (instâncias) de um mesmo problema, identificando as semelhanças e diferenças entre eles, e criar um algoritmo para resolver todos, fazendo uso de variáveis (parâmetros) para permitir o tratamento de todos os casos de forma genérica.
- **Página:** PDF p.42 (impressa 38); explicação/exemplos: PDF p.43 (impressa 39)
- **Explicação da habilidade (literal):** Idealmente, um algoritmo é uma solução genérica: ele resolve várias instâncias de um problema. Por exemplo, um algoritmo que calcula a média aritmética de 2 números resolve este problema para qualquer par de números (que são as instâncias do problema). Para descrever um algoritmo de forma genérica, é necessário dar nomes às entradas do algoritmo. Esses nomes são chamados de variáveis ou parâmetros do algoritmo.
- **Exemplos (literal):** Comparar diferentes instâncias do problema de calcular a área de um retângulo, identificando que o que varia entre elas são as medidas da base e da altura e, por fim, criar um algoritmo para calcular a área de qualquer retângulo.

#### EF06CO07 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Armazenamento e Transmissão de dados > Fundamentos de transmissão de dados
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender como os dados são armazenados, processados e transmitidos usando dispositivos computacionais, considerando aspectos da segurança cibernética.
- **Habilidade (literal):** (EF06CO07) Entender o processo de transmissão de dados, como a informação é quebrada em pedaços, transmitida em pacotes através de múltiplos equipamentos, e reconstruída no destino.
- **Página:** PDF p.44 (impressa 40); explicação/exemplos: PDF p.45 (impressa 41)
- **Explicação da habilidade (literal):** O processo de transmissão de dados envolve em dividir a informação em pedaços para que ela seja mais facilmente enviada através da rede de comunicação. Esses pedaços são transmitidos através de caminhos compostos por diferentes equipamentos. Finalmente, a informação é remontada no destino. Ao ser dividida, problemas que ocorram na transmissão em alguns pedaços da informação podem ser solucionados pelo reenvio de pedaços faltantes, corrompidos, ou fora de ordem.
- **Exemplos (literal):** Utilizar os alunos como equipamentos de transmissão, passar uma frase em pedaços de papel e orientar alguns deles inicialmente a entregarem sempre seu pedaço de papel e em um segundo momento a não entregar o pedaço. Depois pode ser avaliado como a mensagem chega no destino nestas diferentes condições.

#### EF06CO08 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Armazenamento e Transmissão de dados > Gestão de dados
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender como os dados são armazenados, processados e transmitidos usando dispositivos computacionais, considerando aspectos da segurança cibernética.
- **Habilidade (literal):** (EF06CO08) Compreender e utilizar diferentes formas de armazenar, manipular, compactar e recuperar arquivos, documentos e metadados.
- **Página:** PDF p.44 (impressa 40); explicação/exemplos: PDF p.45 (impressa 41)
- **Explicação da habilidade (literal):** O gerenciamento de dados é frequentemente realizado através do conceito de arquivo. Neste contexto, os arquivos são criados considerando alguma lógica interna e armazenados em memória secundária. Posteriormente, esses arquivos podem ser recarregados a fim de seus dados serem utilizados ou mesmo editados. Finalmente, os arquivos podem ser compactados para diminuir o espaço ocupado na memória secundária.
- **Exemplos (literal):** Utilizar um arquivo físico para simular um sistema de arquivos e realizar ações de manipulações das diversas pastas, realizando analogias com os arquivos.

#### EF06CO09 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF06CO09) Apresentar conduta e linguagem apropriadas ao se comunicar em ambiente digital, considerando a ética e o respeito.
- **Página:** PDF p.44 (impressa 40); explicação/exemplos: PDF p.45 (impressa 41)
- **Explicação da habilidade (literal):** Nesta habilidade é importante que os alunos possam vivenciar, discutir e refletir sobre o comportamento ao se comunicar em ambiente digital, principalmente na internet mas não limitada a ela(por exemplo também em aplicativos de conversa).
- **Exemplos (literal):** Identificando e refletindo sobre conduta on-line, por exemplo, propondo regras de conduta que colaborem para o debate de questões éticas em evidência.

#### EF06CO10 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Uso de tecnologias computacionais > Tecnologia digital e sustentabilidade
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Selecionar e utilizar tecnologias computacionais para se expressar e resolver problemas, analisando criticamente os diferentes impactos na sociedade.
- **Habilidade (literal):** (EF06CO10) Analisar o consumo de tecnologia na sociedade, compreendendo criticamente o caminho da produção dos recursos bem como aspectos ligados à obsolescência e a sustentabilidade.
- **Página:** PDF p.44 (impressa 40); explicação/exemplos: PDF p.45 (impressa 41)
- **Explicação da habilidade (literal):** Importante nesta habilidade considerar a reflexão sobre as perspectivas do ser humano e o consumo de tecnologia, como quando compramos novos celulares em substituição a aparelhos mais antigos, ou uma televisão, dentre outros, ou seja, nossos hábitos. Quantos recursos são necessários para se produzir uma tecnologia?
- **Exemplos (literal):** Refletindo e discutindo sobre sustentabilidade e tecnologia, por exemplo, identificando formas de economizar energia e outros recursos, como desligando os dispositivos ou deixando-os em modo de economia de energia.

### 7º ano (11 habilidades)

#### EF07CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Programação usando registros e matrizes
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF07CO01) Criar soluções de problemas para os quais seja adequado o uso de registros e matrizes unidimensionais para descrever suas informações e automatizá-las usando uma linguagem de programação.
- **Página:** PDF p.46 (impressa 42); explicação/exemplos: PDF p.47 (impressa 43)
- **Explicação da habilidade (literal):** Para automatizar a solução de um problema através da construção de um programa de computador, normalmente é necessário definir as estruturas de dados que serão usadas para representar a informação relacionada ao problema, e depois descrever o algoritmo usando as construções disponíveis na linguagem de programação escolhida. Uma das estruturas mais usadas é o registro, que permite descrever objetos identificando atributos destes objetos, permitindo assim que se trabalhe em um nível de abstração maior: ao invés de receber vários dados de um aluno separados, um programa pode receber o 'registro' de um aluno ( que seria um dado que engloba as várias informações sobre um aluno)
- **Exemplos (literal):** Desenvolver um programa que leia os dados de um documento de identidade, calcule a idade e mostre todas as informações na tela. Ou um programa que armazene um cadastro de grupos de pessoas com os seguintes dados: nome, telefone e data de nascimento (dia, mês, ano) e realize consultas (como pessoas que fazem aniversário em um determinado mês).

#### EF07CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Análise de programas
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF07CO02) Analisar programas para detectar e remover erros, ampliando a confiança na sua correção.
- **Página:** PDF p.46 (impressa 42); explicação/exemplos: PDF p.47 (impressa 43)
- **Explicação da habilidade (literal):** Deve-se estimular a análise crítica do programa construído. Uma das formas é através da depuração, que consiste em uma análise detalhada do código e realização de testes para identificar erros. Depuração é uma das formas de desenvolver a habilidade do pensamento crítico.
- **Exemplos (literal):** Usar aplicativos disponíveis que permitem ao programador monitorar a execução de um programa, pará-lo e reiniciá-lo, ativar pontos de parada, entre outros.

#### EF07CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Projetos com programação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF07CO03) Construir soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual e colaborativa, selecionando as estruturas de dados e técnicas adequadas, aperfeiçoando e articulando saberes escolares.
- **Página:** PDF p.46 (impressa 42); explicação/exemplos: PDF p.47 (impressa 43)
- **Explicação da habilidade (literal):** Uma estrutura de dados em ciência da computação, é uma coleção tanto de valores (e seus relacionamentos) quanto de operações (sobre os valores e estruturas decorrentes). É uma implementação concreta de um tipo abstrato de dado ou um tipo de dado básico ou primitivo.
- **Exemplos (literal):** Analisar a proposição e os requisitos de um programa e identificar qual a estrutura de dados adequada a ser empregada: um programa que manipula imagens pode manipular os pixels dessa imagem a partir de um vetor ou uma matriz, um jogo no Scratch pode armazenar a pontuação dos usuários numa lista e salvar esses dados na nuvem, dentre outros.

#### EF07CO04 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Propriedades de grafos
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF07CO04) Explorar propriedades básicas de grafos.
- **Página:** PDF p.46 (impressa 42); explicação/exemplos: PDF p.47 (impressa 43)
- **Explicação da habilidade (literal):** Grafos possuem muitas propriedades que podem ser úteis para a descoberta de conhecimento. Por exemplo, comunidades virtuais são caracterizadas por uma propriedade que se chama clique de um grafo. Algumas propriedades de grafos são: coloração, cliques, graus de vértices, diâmetro, pontes.
- **Exemplos (literal):** Analisar a estrutura de conexão entre os usuários de uma rede social ou solucionar um problema de entregas de mercadorias num mapa de cidade.

#### EF07CO05 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Estratégias de solução de problemas > Reúso
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Empregar diferentes estratégias da Computação (decomposição, generalização e reúso) para construir a solução de problemas.
- **Habilidade (literal):** (EF07CO05) Criar algoritmos fazendo uso da decomposição e do reúso no processo de solução de forma colaborativa e cooperativa e automatizá-los usando uma linguagem de programação.
- **Página:** PDF p.48 (impressa 44); explicação/exemplos: PDF p.49 (impressa 45)
- **Explicação da habilidade (literal):** A decomposição facilita o trabalho cooperativo, pois auxilia na identificação clara de cada subtarefa (subproblema), que pode ser realizada por diferentes equipes, bem como da forma como os resultados das tarefas devem ser combinados. A identificação precisa das interfaces das tarefas (entradas e saídas) é essencial para viabilizar a combinação das soluções dessas tarefas, bem como o reúso das mesmas.
- **Exemplos (literal):** Criar um algoritmo para organizar um baralho por naipe e numeração, seguindo as etapas: (1) Coletivamente, dividir o problema em separar os naipes, ordenar as cartas de cada um dos naipes e juntar os naipes ordenados. (2) Identificar que o subproblema de ordenar é comum aos 4 naipes. (3) Estabelecer a seguinte forma de interação entre os subproblemas (interfaces): (a) o subproblema de separar os naipes tem como entrada o baralho inteiro (vetor de 52 posições) e como resultado quatro montes (vetores de 13 posições) do baralho, um para cada naipe; (b) os subproblemas de ordenar os naipes recebem como entrada um monte de cartas do mesmo naipe e retorna como saída esse monte ordenado; (c) o subproblema de juntar nos naipes ordenados tem como entrada 4 montes de cartas e como saída o baralho organizado. (4) Dividir a equipe em três grupos menores, atribuindo a cada uma um dos subproblemas distintos (separação dos naipes, ordenação de um monte do mesmo naipe e junção dos montes). (5) Coletivamente, compor as soluções dos subproblemas de modo a obter o baralho organizado.

#### EF07CO06 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Armazenamento e Transmissão de dados > Protocolos de comunicação em redes
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender como os dados são armazenados, processados e transmitidos usando dispositivos computacionais, considerando aspectos da segurança cibernética.
- **Habilidade (literal):** (EF07CO06) Compreender o papel de protocolos para a transmissão de dados.
- **Página:** PDF p.48 (impressa 44); explicação/exemplos: PDF p.49 (impressa 45)
- **Explicação da habilidade (literal):** A transmissão de dados precisa ser realizada considerando um conjunto de regras para sua execução correta. Esse conjunto de regras é chamado de protocolo e permite que a transmissão de dados seja realizada de forma consistente por diferentes equipamentos.
- **Exemplos (literal):** É possível definir regras de encaminhamento de mensagens entre os alunos em uma brincadeira do tipo "telefone sem fio". Em um segundo momento, alguns alunos podem ser instruídos a não cumprir tais regras a fim de ressaltar a importância de protocolos.

#### EF07CO07 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Armazenamento e Transmissão de dados > Fundamentos de Segurança Cibernética
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender como os dados são armazenados, processados e transmitidos usando dispositivos computacionais, considerando aspectos da segurança cibernética.
- **Habilidade (literal):** (EF07CO07) Identificar problemas de segurança cibernética e experimentar formas de proteção.
- **Página:** PDF p.48 (impressa 44); explicação/exemplos: PDF p.49 (impressa 45)
- **Explicação da habilidade (literal):** A utilização de sistemas e redes de computadores precisa respeitar algumas propriedades fundamentos da segurança da informação, como confidencialidade, integridade e disponibilidade. No entanto, essas propriedades podem ser ameaçadas por eventos maliciosos ou não-maliciosos. A fim de diminuir a ocorrência desses eventos, mecanismos de proteção podem ser empregados
- **Exemplos (literal):** Histórias como "Todo melhor amigo tem um melhor amigo também" podem ser utilizadas para demonstrar como segredos compartilhados podem ser espalhados. Esquemas de criptografia através de um dicionário de códigos também podem ser utilizados.

#### EF07CO08 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Cyberbullying
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF07CO08) Demonstrar empatia sobre opiniões divergentes na web.
- **Página:** PDF p.50 (impressa 46); explicação/exemplos: PDF p.51 (impressa 47)
- **Explicação da habilidade (literal):** Nesta habilidade considera-se a discussão e reflexão de colocar-se em posição do outro e respeito em relação as opiniões divergentes na internet, como opiniões de estilos de música, de filmes, de roupas, dentre outros. Espera-se que o aluno possa ser capaz de reconhecer a importância de respeitar as opiniões diferentes da sua.
- **Exemplos (literal):** Demonstrando respeito a diferentes opiniões, por exemplo, em um debate sobre escolhas musicais, política, dentre outros

#### EF07CO09 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Cyberbullying
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF07CO09) Reconhecer e debater sobre cyberbullying.
- **Página:** PDF p.50 (impressa 46); explicação/exemplos: PDF p.51 (impressa 47)
- **Explicação da habilidade (literal):** O contexto desta habilidade é a de proporcionar ao aluno a reflexão e discussão sobre cyberbullying, trazendo sua definição. Além disso, espera-se que o aluno reflita sobre a importância de se combater o cyberbullying (essa prática de intimidação, humilhação, exposição, dentre outros em meio digital)
- **Exemplos (literal):** Abordando e refletindo sobre as características do cyberbullying, por exemplo, em um debate a partir de um estudo de caso real, e propondo ações para solucionar o problema

#### EF07CO10 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Uso de tecnologias computacionais > Impactos da tecnologia digital
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Selecionar e utilizar tecnologias computacionais para se expressar e resolver problemas, analisando criticamente os diferentes impactos na sociedade.
- **Habilidade (literal):** (EF07CO10) Identificar os impactos ambientais do descarte de peças de computadores e eletrônicos, bem como sua relação com a sustentabilidade.
- **Página:** PDF p.50 (impressa 46); explicação/exemplos: PDF p.51 (impressa 47)
- **Explicação da habilidade (literal):** Esta habilidade sugere a reflexão e discussão sobre a relação da sustentabilidade e o impacto na produção e descarte de lixo eletrônico. Considera-se importante enfatizar o descarte de material tecnológico e as diferenças para outros tipos de lixo. Como localidade, tipos de reciclagem.
- **Exemplos (literal):** Refletindo sobre o descarte de computadores e suas peças, por exemplo, realizando estudo sobre o impacto das toxinas químicas quando os hardwares dos computadores são expostos e descartados de forma indevida.

#### EF07CO11 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Uso de tecnologias computacionais > Produção Digital
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Selecionar e utilizar tecnologias computacionais para se expressar e resolver problemas, analisando criticamente os diferentes impactos na sociedade.
- **Habilidade (literal):** (EF07CO11) Criar, documentar e publicar, de forma individual ou colaborativa, produtos (vídeos, podcasts, web sites) usando recursos de tecnologia.
- **Página:** PDF p.50 (impressa 46); explicação/exemplos: PDF p.51 (impressa 47)
- **Explicação da habilidade (literal):** Nesta habilidade espera-se que o aluno utilize recursos e ferramentas digitais como editores de vídeo, editor de áudio, de blogs, para produzir um vídeo, um áudio, uma página na internet, criando e publicando conteúdo, individualmente e colaborativamente. Nesse sentido, experimentar diferentes recursos e ferramentas, inclusive integrando um recurso de vídeo e um blog por exemplo!
- **Exemplos (literal):** Detalhando o processo de documentação de um projeto/ atividade, por exemplo, organizando uma linha do tempo do projeto.

### 8º ano (11 habilidades)

#### EF08CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Programação com listas e recursão
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF08CO01) Construir soluções de problemas usando a técnica de recursão e automatizar tais soluções usando uma linguagem de programação.
- **Página:** PDF p.52 (impressa 48); explicação/exemplos: PDF p.53 (impressa 49)
- **Explicação da habilidade (literal):** O conceito de recursão permite exercitar o pensamento indutivo na resolução de problemas, ou seja, recursão não deve ser entendida como uma questão sintática e sim como uma forma poderosa de resolver problemas. O raciocínio indutivo é muito útil na resolução de problemas, pois permite que se trabalhe em um nível de abstração mais elevado do que usando raciocínio dedutivo, o que em muitas situações facilita encontrar soluções (grande parte dos algoritmos clássicos da Computação são bem mais fáceis de compreender nas suas versões recursivas).
- **Exemplos (literal):** (1) Solução recursiva para definir o tamanho de uma lista: "se a lista for vazia, o tamanho é zero, senão o tamanho é um mais o tamanho do resto da lista." (2) Solução recursiva para encontrar o número de ascendentes de olhos azuis em uma árvore genealógica: Se a árvore estiver vazia, o resultado é zero, senão se a pessoa da raiz da árvore tiver olhos azuis, soma 1 ao número de ascendentes de olhos azuis por parte de pai e de mãe desta pessoa, se ela não tiver olhos azuis, o resultado é o número de ascendentes de olhos azuis (por parte de pai e mãe) desta pessoa.

#### EF08CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Programação com listas e recursão
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF08CO02) Criar soluções de problemas para os quais seja adequado o uso de listas para descrever suas informações e automatizá-las usando uma linguagem de programação, empregando ou não a recursão como uma técnica de resolver o problema.
- **Página:** PDF p.52 (impressa 48); explicação/exemplos: PDF p.53 (impressa 49)
- **Explicação da habilidade (literal):** Fazer projetos e construir soluções usando listas e recursão. É importante salientar a importância da análise crítica de programas recursivos identificando a existência de um caso base (fim) e de chamadas recursivas que fazem o programa convergir (se aproximar do fim) - caso contrário os programas podem não terminar.
- **Exemplos (literal):** Fazer um programa que junte as duas pilhas de cartas ordenadas de forma que o baralho todo continue ordenado.

#### EF08CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Algoritmos clássicos
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF08CO03) Utilizar algoritmos clássicos de manipulação sobre listas.
- **Página:** PDF p.52 (impressa 48); explicação/exemplos: PDF p.53 (impressa 49)
- **Explicação da habilidade (literal):** Compreender algoritmos de manipulação de listas. Para isso, os alunos podem simular os algoritmos ou mesmo implementá-los.
- **Exemplos (literal):** Simular ou programar algoritmos de ordenação (Bubblesort, Mergesort, Quicksort etc.), inserção, remoção, busca (linear, binária etc.), entre outros.

#### EF08CO04 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Projetos com programação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF08CO04) Construir soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual e colaborativa, selecionando as estruturas de dados e técnicas adequadas, aperfeiçoando e articulando saberes escolares.
- **Página:** PDF p.52 (impressa 48); explicação/exemplos: PDF p.53 (impressa 49)
- **Explicação da habilidade (literal):** Uma estrutura de dados em ciência da computação, é uma coleção tanto de valores (e seus relacionamentos) quanto de operações (sobre os valores e estruturas decorrentes). É uma implementação concreta de um tipo abstrato de dado ou um tipo de dado básico ou primitivo.
- **Exemplos (literal):** Analisar a proposição e os requisitos de um programa e identificar qual a estrutura de dados adequada a ser empregada: um programa que manipula imagens pode manipular os pixels dessa imagem a partir de um vetor ou uma matriz, um jogo no Scratch pode armazenar a pontuação dos usuários numa lista e salvar esses dados na nuvem, dentre outros.

#### EF08CO05 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Sistemas distribuídos e internet > Fundamentos de sistemas distribuídos
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender os fundamentos de sistemas distribuídos e da internet.
- **Habilidade (literal):** (EF08CO05) Compreender os conceitos de paralelismo, concorrência e armazenamento/ processamento distribuídos.
- **Página:** PDF p.52 (impressa 48); explicação/exemplos: PDF p.53 (impressa 49)
- **Explicação da habilidade (literal):** O aluno deve compreender que o paralelismo permite a utilização de diferentes recursos para executar partes de uma tarefa que podem ser realizadas simultaneamente. Paralelismo ocorre quando mais de uma tarefa é executada ao mesmo tempo. Normalmente, se usa paralelismo para melhorar o tempo de execução de uma solução, mas também para que o processo possa ser executado por várias pessoas trabalhando concomitantemente. Para construir uma solução usando paralelismo, deve-se identificar quais partes da solução são independentes, podendo ser executadas simultaneamente. Pode-se também replicar a mesma tarefa para otimizar a execução.
- **Exemplos (literal):** A partir da especificação de um sistema web não implementado ou real, os estudantes podem analisar quais as funcionalidades que dependem de concorrência ou armazenamento distribuídos. A própria Internet é considerada um sistema distribuído, além de Aplicações e serviços baseados na Computação em Nuvem.

#### EF08CO06 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Sistemas distribuídos e internet > Internet
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender os fundamentos de sistemas distribuídos e da internet.
- **Habilidade (literal):** (EF08CO06) Entender como é a estrutura e funcionamento da internet.
- **Página:** PDF p.52 (impressa 48); explicação/exemplos: PDF p.53 (impressa 49)
- **Explicação da habilidade (literal):** A internet é uma rede composta por muitas redes, as quais compartilham o protocolo Internet. Essas redes são agrupadas em sistemas autônomos, conjuntos de redes que possuem uma política de operação comum. A definição desses sistemas autônomos é realizada por entidades que operam na organização dos recursos da Internet.
- **Exemplos (literal):** Usar a lógica de um modelo em camadas e mostrar como uma língua comum pode ser utilizada para traduzir comunicações entre 2 línguas que não possuem tradutores (ex: tradutores português-inglês e inglês-Espanhol -> português-espanhol).

#### EF08CO07 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Redes sociais e segurança da informação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF08CO07) Compartilhar informações por meio de redes sociais, compreendendo a sua dinâmica de funcionamento, de forma responsável e avaliando sua confiabilidade, considerando o respeito e a ética.
- **Página:** PDF p.54 (impressa 50); explicação/exemplos: PDF p.55 (impressa 51)
- **Explicação da habilidade (literal):** A perspectiva desta habilidade é que o aluno tenha a vivência das redes sociais, identifique seu funcionamento como regras, cadastro, dentre outros aspectos operacionais. Além disso, espera-se que o aluno possa refletir sobre o uso responsável das redes sociais, discutindo ética e respeito ao interagir com o outro em meio digital.
- **Exemplos (literal):** Utilizando as redes sociais para compartilhar informações, por exemplo, compartilhando com outros colegas um evento ou acontecimento.

#### EF08CO08 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Redes sociais e segurança da informação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF08CO08) Distinguir os tipos de dados pessoais que são solicitados em espaços digitais e os riscos associados.
- **Página:** PDF p.54 (impressa 50); explicação/exemplos: PDF p.55 (impressa 51)
- **Explicação da habilidade (literal):** Nesta habilidade importante que o aluno identifique os tipos de dados pessoais (nome, endereço, documento de identidade) que são exigidos em diferentes espaços como jogos online, redes sociais, bem como refletir sobre os riscos de de compartilhar esses dados em espaços digitais como a internet.
- **Exemplos (literal):** Identificando as informações pessoais que podem ser tornadas públicas, por exemplo, criando uma lista de sites elencando os tipos de dados pessoais solicitados (ex: sites de compras, jogos on-line, redes sociais) e avaliando os riscos envolvidos.

#### EF08CO09 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Redes sociais e segurança da informação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF08CO09) Analisar criticamente as políticas de termos de uso das redes sociais e demais plataformas.
- **Página:** PDF p.54 (impressa 50); explicação/exemplos: PDF p.55 (impressa 51)
- **Explicação da habilidade (literal):** Espera-se que o aluno possa discutir e analisar os termos e políticas de uso das redes sociais e demais plataformas, refletindo sobre suas implicações, como por exemplo em nossos dados pessoais que ficam armazenados.
- **Exemplos (literal):** Identificando elementos "polêmicos" dessas políticas, por exemplo, identificando aspectos que podem ser melhorados para garantir a proteção dos indivíduos.

#### EF08CO10 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Segurança em ambientes virtuais
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF08CO10) Discutir questões sobre segurança e privacidade relacionadas ao uso dos ambientes virtuais.
- **Página:** PDF p.54 (impressa 50); explicação/exemplos: PDF p.55 (impressa 51)
- **Explicação da habilidade (literal):** Destaca-se nessa habilidade a reflexão sobre aspectos de segurança e privacidade que são importantes quando utilizamos ambientes virtuais, como jogos online, compras online, interação em salas de conversa online, interação em redes sociais. assim, destaca-se o compartilhamento de informações, acesso a sites da internet que não são seguros e desconhecidos, dentre outros.
- **Exemplos (literal):** Analisando dados de segurança, por exemplo, verificando as configurações-padrão de privacidade para garantir máxima proteção e tomando consciência das técnicas e filtros utilizados na escola e em casa

#### EF08CO11 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Uso de tecnologias computacionais > Uso crítico das mídias digitais
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Selecionar e utilizar tecnologias computacionais para se expressar e resolver problemas, analisando criticamente os diferentes impactos na sociedade.
- **Habilidade (literal):** (EF08CO11) Avaliar a precisão, relevância, adequação, abrangência e vieses que ocorrem em fontes de informação eletrônica.
- **Página:** PDF p.54 (impressa 50); explicação/exemplos: PDF p.55 (impressa 51)
- **Explicação da habilidade (literal):** A perspectiva desta habilidade é que o aluno tenha a vivência e faça análise crítica de fontes de informações, como em jornais, blogs, canais de comunicação como YouTube, verificando suas características e como a informação é veiculada.
- **Exemplos (literal):** (1) Realizando pesquisa na internet utilizando palavras-chave, por exemplo, pesquisando sobre os rios do município da escola. (2) Identificando a relação entre as palavras pesquisadas e as respostas listadas pelo buscador, por exemplo, acessando as páginas indicadas e observando a presença das palavras nos resultados do buscador. (3) Identificando a existência de uma ordenação (ranqueamento) nos resultados da pesquisa, por exemplo, comparando os primeiros dez resultados com os dez consecutivos e discutindo o critério de relevância dos resultados.

### 9º ano (10 habilidades)

#### EF09CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Programação usando grafos e árvores
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF09CO01) Criar soluções de problemas para os quais seja adequado o uso de árvores e grafos para descrever suas informações e automatizá-las usando uma linguagem de programação.
- **Página:** PDF p.56 (impressa 52); explicação/exemplos: PDF p.57 (impressa 53)
- **Explicação da habilidade (literal):** Grafos e árvores podem ser usados para representar uma gama enorme de informações. Para que possamos construir programas de computador, essas estruturas precisam ser formalizadas e descritas em linguagens de programação. Grafos são estruturas que permitem representar objetos e relacionamentos entre esses objetos (como redes sociais, mapas de cidades, a internet etc.). Uma árvore é um grafo com elementos organizados hierarquicamente. Exemplos de árvores são árvores genealógicas, organogramas, mapas mentais, chaveamento de times etc.
- **Exemplos (literal):** Construir um algoritmo para encontrar um caminho em um mapa (grafo), partindo de uma cidade e chegando em outra. Ou então, construir um algoritmo para encontrar os filhos de uma pessoa numa árvore genealógica.

#### EF09CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Projetos com programação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF09CO02) Construir soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual e colaborativa, selecionando as estruturas de dados e técnicas adequadas, aperfeiçoando e articulando saberes escolares.
- **Página:** PDF p.56 (impressa 52); explicação/exemplos: PDF p.57 (impressa 53)
- **Explicação da habilidade (literal):** Uma estrutura de dados em ciência da computação, é uma coleção tanto de valores (e seus relacionamentos) quanto de operações (sobre os valores e estruturas decorrentes). É uma implementação concreta de um tipo abstrato de dado ou um tipo de dado básico ou primitivo.
- **Exemplos (literal):** Analisar a proposição e os requisitos de um programa e identificar qual a estrutura de dados adequada a ser empregada: um programa que manipula imagens pode manipular os pixels dessa imagem a partir de um vetor ou uma matriz, um jogo no Scratch pode armazenar a pontuação dos usuários numa lista e salvar esses dados na nuvem, dentre outros.

#### EF09CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Autômatos e linguagens baseadas em eventos
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF09CO03) Usar autômatos para descrever comportamentos de forma abstrata automatizando-os através de uma linguagem de programação baseada em eventos.
- **Página:** PDF p.56 (impressa 52); explicação/exemplos: PDF p.57 (impressa 53)
- **Explicação da habilidade (literal):** Linguagens baseadas em eventos permitem descrever sistemas que são orientados pela ocorrência de eventos (como cliques de mouse, pressionamento de alguma tecla, sinal de algum sensor). Este tipo de linguagem tem muitas aplicações como por exemplo, o projeto de interfaces ou aplicações de robótica. Para se desenvolver um programa orientado a eventos, é muito útil construir como primeiro passo uma especificação abstrata do sistema usando autômatos (ou sistemas de transição), que são modelos que representam os estados do sistema e as transições possíveis dependendo dos eventos que ocorrerem.
- **Exemplos (literal):** Modelar o comportamento de um robô utilizando autômatos, descrevendo eventos acionados a partir da leitura de seus sensores.

#### EF09CO04 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Sistemas distribuídos e internet > Segurança cibernética
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender os fundamentos de sistemas distribuídos e da internet.
- **Habilidade (literal):** (EF09CO04) Compreender o funcionamento de malwares e outros ataques cibernéticos.
- **Página:** PDF p.56 (impressa 52); explicação/exemplos: PDF p.57 (impressa 53)
- **Explicação da habilidade (literal):** Software malicioso, ou malware, são programas nocivos que obtêm acesso ilegal a dispositivos digitais. Eles podem acessar um computador ou dispositivo por meio de anexos de e-mail, pendrives ou sites desprotegidos. O malware pode invadir um computador e causar estragos. Esses programas podem desacelerar um dispositivo, enviar e-mails de spam ou até mesmo roubar ou excluir dados pessoais. O malware é classificado com base em como entra no computador e no que faz quando está lá. Alguns exemplos de malware são: vírus, worms, rootkits, spyware, trojans, backdoors, ransomware, entre outros.
- **Exemplos (literal):** Analisar cada um dos tipos de malware a partir de exemplos conhecidos, como o Brain em 1986, Worm Morris em 1988, miniDuck em 2013, Kevin Mitnik em 1990, dentre outros casos emblemáticos.

#### EF09CO05 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Sistemas distribuídos e internet > Segurança cibernética
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender os fundamentos de sistemas distribuídos e da internet.
- **Habilidade (literal):** (EF09CO05) Analisar técnicas de criptografia para armazenamento e transmissão de dados.
- **Página:** PDF p.58 (impressa 54); explicação/exemplos: PDF p.59 (impressa 55)
- **Explicação da habilidade (literal):** A criptografia é o processo de pegar uma mensagem e torná-la ilegível para todos, exceto para a pessoa a quem se destina. Historicamente, a razão mais popular para criptografar informações era permitir a comunicação entre líderes militares, espiões ou chefes de estado. Mais recentemente, com o advento da internet e das compras online, a criptografia está se tornando cada vez mais importante. Por exemplo, é usado para manter o dinheiro dos clientes seguro durante as transações.
- **Exemplos (literal):** (1) Apresentando o conceito de criptografia, por exemplo, usando algoritmos simples de criptografia para que os estudantes codifiquem textos e frases e troquem mensagens criptografadas com os colegas. (2) Discutindo a importância do tráfego de informações criptografadas nas redes, por exemplo, em relação a dados como senhas e informações bancárias das pessoas. (3) Discutindo o papel histórico da criptografia, por exemplo, na comunicação de informações sigilosas durante a Segunda Guerra Mundial.

#### EF09CO06 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF09CO06) Analisar problemas sociais de sua cidade e estado a partir de ambientes digitais, propondo soluções.
- **Página:** PDF p.58 (impressa 54); explicação/exemplos: PDF p.59 (impressa 55)
- **Explicação da habilidade (literal):** Espera-se que o aluno utilize recursos digitais para analisar problemas sociais de seu cotidiano, como por exemplo em pesquisa, comparação de informação, documentação da pesquisa, seja em sua cidade ou estado, propondo soluções a esses problemas.
- **Exemplos (literal):** Apresentando propostas/soluções para problemas de sua cidade ou bairro, por exemplo, usando um fórum ou um recurso digital aberto para expressar suas ideias.

#### EF09CO07 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF09CO07) Avaliar aplicações e implicações políticas, socioambientais e culturais das tecnologias digitais para propor alternativas aos desafios do mundo contemporâneo, incluindo aqueles relativos ao mundo do trabalho.
- **Página:** PDF p.58 (impressa 54); explicação/exemplos: PDF p.59 (impressa 55)
- **Explicação da habilidade (literal):** Importante nessa habilidade que o aluno possa refletir, discutir as diversas aplicações das tecnologias em nosso cotidiano, considerando propor soluções aos desafios da atualidade do ser humano em qualquer área, como por exemplo no meio ambiente, na saúde, na economia, acessibilidade, transporte, dentre outros.
- **Exemplos (literal):** Analisando o surgimento de novas profissões a partir dos avanços tecnológicos e os impactos socioeconômicos derivados, por exemplo, realizando um estudo sobre as profissões que existiram no passado e as que existem hoje, e criando conjecturas sobre profissões que deverão se extinguir devido à automatização, além de novas profissões que poderão surgir no futuro.

#### EF09CO08 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF09CO08) Discutir como a distribuição desigual de recursos de computação em uma economia global levanta questões de equidade, acesso e poder.
- **Página:** PDF p.58 (impressa 54); explicação/exemplos: PDF p.59 (impressa 55)
- **Explicação da habilidade (literal):** Nesta habilidade espera-se que o aluno possa refletir sobre o acesso as tecnologias pelas pessoas e seus impactos na igualdade, desenvolvimento sustentável, e poder, como por exemplo sobre os custos de determinada tecnologia e quem pode comprá-la, trazendo assim questões como pobreza, acesso ao poder, dentre outros.
- **Exemplos (literal):** Pode-se organizar um painel online que compare diferentes tecnologias, seus custos e seus impactos no cotidiano do ser humano.

#### EF09CO09 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Autoria em meio digital
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF09CO09) Criar ou utilizar conteúdo em meio digital, compreendendo questões éticas relacionadas a direitos autorais e de uso de imagem.
- **Página:** PDF p.58 (impressa 54); explicação/exemplos: PDF p.59 (impressa 55)
- **Explicação da habilidade (literal):** Espera-se que o aluno possa utilizar recursos como editores de texto, planilha, apresentações, editores de vídeo, blogs, programas de animação, linguagens de programação, para criar conteúdos diversos considerando o cuidado com direitos autorais.
- **Exemplos (literal):** (1) Apresentando a definição de direito autoral e explorando questões relacionadas a esse tema, por exemplo, discutindo sobre download de músicas e filmes na web. (2) Discutindo sobre direito autoral de músicas e filmes e sobre a prática de pirataria

#### EF09CO10 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Uso de tecnologias computacionais > Qualidade da informação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Selecionar e utilizar tecnologias computacionais para se expressar e resolver problemas, analisando criticamente os diferentes impactos na sociedade.
- **Habilidade (literal):** (EF09CO10) Avaliar a veracidade, credibilidade e relevância da informação em seus diferentes formatos, sendo capaz de identificar o propósito pelo qual foi disseminada.
- **Página:** PDF p.58 (impressa 54); explicação/exemplos: PDF p.59 (impressa 55)
- **Explicação da habilidade (literal):** Nesta habilidade o aluno terá a perspectiva de refletir e discutir sobre o papel da informação que circula em diferentes formatos (físico ou digital), analisando se é verídico, se tem credibilidade, sua importância e relevância, bem como relacionando a intenção dessa informação e sua circulação.
- **Exemplos (literal):** Propondo a reflexão de valores e atitudes responsáveis relacionadas ao uso de dados em ambiente digital, por exemplo, trabalhando com fake news, diferenciando informações falsas e verdadeiras

### 6º ao 9º ano — tabela "POR ETAPA" (12 habilidades)

#### EF69CO01 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Tipos de dados
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF69CO01) Classificar informações, agrupando-as em coleções (conjuntos) e associando cada coleção a um ‘tipo de dado’.
- **Página:** PDF p.60 (impressa 56); explicação/exemplos: PDF p.61 (impressa 57)
- **Explicação da habilidade (literal):** Para encontrar uma carta do tipo Ás em um baralho, precisa-se de um baralho (lista de cartas) e, o resultado é uma carta; para calcular a média das provas dos alunos de uma turma, precisa-se da lista de provas dos alunos, e o resultado é um número.
- **Exemplos (literal):** Para encontrar uma carta do tipo Ás em um baralho, precisa-se de um baralho (lista de cartas) e, o resultado é uma carta; para calcular a média das provas dos alunos de uma turma, precisa-se da lista de provas dos alunos, e o resultado é um número.

#### EF69CO02 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Linguagem de Programação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF69CO02) Elaborar algoritmos que envolvam instruções sequenciais, de repetição e de seleção usando uma linguagem de programação.
- **Página:** PDF p.60 (impressa 56); explicação/exemplos: PDF p.61 (impressa 57)
- **Explicação da habilidade (literal):** Existem diferentes linguagens de programação que podem ser usadas para descrever algoritmos em diferentes níveis de abstração, como linguagens visuais, orientadas a objetos, funcionais, entre outras. Uma ou mais linguagens podem ser escolhidas para serem adotadas.
- **Exemplos (literal):** Calcular a média de notas de uma turma em uma dada disciplina e informar se o resultado está acima da média do colégio.

#### EF69CO03 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Programação > Linguagem de Programação
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento, de forma individual ou colaborativa, selecionando as estruturas de dados adequadas (registros, matrizes, listas e grafos), aperfeiçoando e articulando saberes escolares.
- **Habilidade (literal):** (EF69CO03) Descrever com precisão a solução de um problema, construindo o programa que implementa a solução descrita.
- **Página:** PDF p.60 (impressa 56); explicação/exemplos: PDF p.61 (impressa 57)
- **Explicação da habilidade (literal):** É importante que se consiga expressar a solução do problema (algoritmo) em português, compreendendo que o programa é apenas uma descrição deste algoritmo em uma linguagem de programação. O aluno precisa entender que o mais importante é a construção do algoritmo. Notem que a ideia aqui não é apenas descrever as linhas de código em português, mas sim descrever em um alto nível de abstração como o problema é resolvido.
- **Exemplos (literal):** Desenvolver um programa que: (1) "Se o ponteiro do mouse tocar no animal então o animal andará 10 passos, 10 vezes seguidas." (2) "Dada uma pilha de cartas, se a pilha estiver vazia, dizer que não há ás; se a primeira carta for um ás, dizer que há ás na pilha, senão, remover a primeira carta e verificar se há ás no resto da pilha."

#### EF69CO04 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Estratégias de solução de problemas > Decomposição
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Empregar diferentes estratégias da Computação (decomposição, generalização e reúso) para construir a solução de problemas.
- **Habilidade (literal):** (EF69CO04) Construir soluções de problemas usando a técnica de decomposição e automatizar tais soluções usando uma linguagem de programação.
- **Página:** PDF p.60 (impressa 56); explicação/exemplos: PDF p.61 (impressa 57)
- **Explicação da habilidade (literal):** Decomposição é uma das principais técnicas de resolução de problemas, onde um problema é dividido em subproblemas, os quais são resolvidos independentemente, e cujas soluções são combinadas para construir a solução do problema original. Algumas vantagens da decomposição são: permitir uma melhor organização e visualização do problema e da solução; facilitar o trabalho em grupo; permitir que possamos reutilizar as soluções dos subproblemas em outros problemas.
- **Exemplos (literal):** Decompor o problema de desenhar imagens em subproblemas de desenhar formas básicas, compondo as subsoluções por meio de operações sobre imagens (sobrepor, posicionar ao lado, etc.). Decompor o problema de desenhar uma casa em subproblemas de desenhar polígonos regulares (retângulos, quadrados, triângulos), compondo essas formas com as operações sobre imagens (rotação, sobreposição etc.).

#### EF69CO05 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Estratégias de solução de problemas > Generalização
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Empregar diferentes estratégias da Computação (decomposição, generalização e reúso) para construir a solução de problemas.
- **Habilidade (literal):** (EF69CO05) Identificar os recursos ou insumos necessários (entradas) para a resolução de problemas, bem como os resultados esperados (saídas), determinando os respectivos tipos de dados, e estabelecendo a definição de problema como uma relação entre entrada e saída.
- **Página:** PDF p.60 (impressa 56); explicação/exemplos: PDF p.61 (impressa 57)
- **Explicação da habilidade (literal):** Definir problemas é uma habilidade muito importante, pois é o primeiro passo da solução. A definição de um problema se dá identificando quais são os tipos de entradas necessárias (insumos/informações) e qual o tipo da saída. Como a solução (algoritmo) deve ser genérica, se define um problema em termos dos tipos das entradas e saída. O objetivo aqui NÃO é propor soluções de problemas, e sim definir o que é necessário para resolvê-los e qual será o resultado esperado.
- **Exemplos (literal):** Para encontrar um Ás em um baralho, precisa-se de um baralho (lista de cartas) e, o resultado é uma carta; para calcular a média das provas dos alunos de uma turma, precisa-se da lista de provas dos alunos, e o resultado é um número.

#### EF69CO06 [VERIFICADO]

- **Eixo:** Pensamento Computacional
- **Objeto de conhecimento (organizador > objeto):** Estratégias de solução de problemas > Generalização
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Empregar diferentes estratégias da Computação (decomposição, generalização e reúso) para construir a solução de problemas.
- **Habilidade (literal):** (EF69CO06) Comparar diferentes casos particulares (instâncias) de um mesmo problema, identificando as semelhanças e diferenças entre eles, e criar um algoritmo para resolver todos, fazendo uso de variáveis (parâmetros) para permitir o tratamento de todos os casos de forma genérica.
- **Página:** PDF p.60 (impressa 56); explicação/exemplos: PDF p.61 (impressa 57)
- **Explicação da habilidade (literal):** Idealmente, um algoritmo é uma solução genérica: ele resolve várias instâncias de um problema. Por exemplo, um algoritmo que calcula a média aritmética de 2 números resolve este problema para qualquer par de números (que são as instâncias do problema). Para descrever um algoritmo de forma genérica, é necessário dar nomes às entradas do algoritmo. Esses nomes são chamados de variáveis ou parâmetros do algoritmo.
- **Exemplos (literal):** Comparar diferentes instâncias do problema de calcular a área de um retângulo, identificando que o que varia entre elas são as medidas da base e da altura e, por fim, criar um algoritmo para calcular a área de qualquer retângulo.

#### EF69CO07 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Armazenamento e Transmissão de dados > Fundamentos de transmissão de dados
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender como os dados são armazenados, processados e transmitidos usando dispositivos computacionais, considerando aspectos da segurança cibernética.
- **Habilidade (literal):** (EF69CO07) Entender o processo de transmissão de dados, como a informação é quebrada em pedaços, transmitida em pacotes através de múltiplos equipamentos, e reconstruída no destino.
- **Página:** PDF p.62 (impressa 58); explicação/exemplos: PDF p.63 (impressa 59)
- **Explicação da habilidade (literal):** O processo de transmissão de dados envolve em dividir a informação em pedaços para que ela seja mais facilmente enviada através da rede de comunicação. Esses pedaços são transmitidos através de caminhos compostos por diferentes equipamentos. Finalmente, a informação é remontada no destino. Ao ser dividida, problemas que ocorram na transmissão em alguns pedaços da informação, podem ser solucionados pelo reenvio de pedaços faltantes, corrompidos, ou fora de ordem.
- **Exemplos (literal):** Utilizar os alunos como eles fossem equipamentos de transmissão, passar uma frase em pedaços de papel e orientar alguns deles inicialmente a entregarem sempre seu pedaço de papel e em um segundo momento a não entregar o pedaço. Depois pode ser avaliado como a mensagem chega no destino nestas diferentes condições.

#### EF69CO08 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Armazenamento e Transmissão de dados > Gestão de dados
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender como os dados são armazenados, processados e transmitidos usando dispositivos computacionais, considerando aspectos da segurança cibernética.
- **Habilidade (literal):** (EF69CO08) Compreender e utilizar diferentes formas de armazenar, manipular, compactar e recuperar arquivos, documentos e metadados.
- **Página:** PDF p.62 (impressa 58); explicação/exemplos: PDF p.63 (impressa 59)
- **Explicação da habilidade (literal):** O gerenciamento de dados é frequentemente realizado através do conceito de arquivo. Neste contexto, os arquivos são criados considerando alguma lógica interna e armazenados em memória secundária. Posteriormente, esses arquivos podem ser recarregados a fim de seus dados serem utilizados ou mesmo editados. Finalmente, os arquivos podem ser compactados para diminuir o espaço ocupado na memória secundária.
- **Exemplos (literal):** Utilizar um arquivo físico para simular um sistema de arquivos e realizar ações de manipulações das diversas pastas, realizando analogias com os arquivos.

#### EF69CO09 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Sistemas distribuídos e internet > Fundamentos de sistemas distribuídos
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender os fundamentos de sistemas distribuídos e da internet.
- **Habilidade (literal):** (EF69CO09) Compreender os conceitos de paralelismo, concorrência e armazenamento/ processamento distribuídos.
- **Página:** PDF p.62 (impressa 58); explicação/exemplos: PDF p.63 (impressa 59)
- **Explicação da habilidade (literal):** O aluno deve compreender que o paralelismo permite a utilização de diferentes recursos para executar partes de uma tarefa que podem ser realizadas simultaneamente. Paralelismo ocorre quando mais de uma tarefa é executada ao mesmo tempo. Normalmente, se usa paralelismo para melhorar o tempo de execução de uma solução, mas também para que o processo possa ser executado por várias pessoas trabalhando concomitantemente. Para construir uma solução usando paralelismo, deve-se identificar quais partes da solução são independentes, podendo ser executadas simultaneamente. Pode-se também replicar a mesma tarefa para otimizar a execução.
- **Exemplos (literal):** A partir da especificação de um sistema web não implementado ou real, os estudantes podem analisar quais as funcionalidades que dependem de concorrência ou armazenamento distribuídos. A própria Internet é considerada um sistema distribuído, além de Aplicações e serviços baseados na Computação em Nuvem.

#### EF69CO10 [VERIFICADO]

- **Eixo:** Mundo Digital
- **Objeto de conhecimento (organizador > objeto):** Sistemas distribuídos e internet > Internet
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender os fundamentos de sistemas distribuídos e da internet.
- **Habilidade (literal):** (EF69CO10) Entender como é a estrutura e funcionamento da internet.
- **Página:** PDF p.62 (impressa 58); explicação/exemplos: PDF p.63 (impressa 59)
- **Explicação da habilidade (literal):** A internet é uma rede composta por muitas redes, as quais compartilham o protocolo Internet. Essas redes são agrupadas em sistemas autônomos, conjuntos de redes que possuem uma política de operação comum. A definição desses sistemas autônomos é realizada por entidades que operam na organização dos recursos da Internet.
- **Exemplos (literal):** Usar a lógica de um modelo em camadas e mostrar como uma língua comum pode ser utilizada para traduzir comunicações entre 2 línguas que não possuem tradutores (ex: tradutores português-inglês e inglês-espanhol -> português-espanhol).

#### EF69CO11 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Segurança e responsabilidade no uso da tecnologia > Tecnologia digital e sociedade
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Entender que as tecnologias devem ser utilizadas de maneira segura, ética e responsável, respeitando direitos autorais, de imagem e as leis vigentes.
- **Habilidade (literal):** (EF69CO11) Apresentar conduta e linguagem apropriadas ao se comunicar em ambiente digital, considerando a ética e o respeito.
- **Página:** PDF p.62 (impressa 58); explicação/exemplos: PDF p.63 (impressa 59)
- **Explicação da habilidade (literal):** Nesta habilidade é importante destacar as formas de comunicação na internet, em fóruns, em sites, em redes sociais, considerando a empatia, os direitos e deveres, as leis como o marco civil. Importante que o aluno possa refletir sobre as consequências de sua conduta online.
- **Exemplos (literal):** Como exemplo o professor poderá organizar um “Escape Room”, em que são apresentadas situações de condutas inapropriadas em ambiente digital, e os alunos precisam criar saídas baseadas na ética e mudanças nas atitudes para conseguir escapar da sala.

#### EF69CO12 [VERIFICADO]

- **Eixo:** Cultura Digital
- **Objeto de conhecimento (organizador > objeto):** Uso de tecnologias computacionais > Tecnologia digital e sustentabilidade
- **Habilidade geral da célula (coluna sem título própria, sob "HABILIDADE"):** Selecionar e utilizar tecnologias computacionais para se expressar e resolver problemas, analisando criticamente os diferentes impactos na sociedade.
- **Habilidade (literal):** (EF69CO12) Analisar o consumo de tecnologia na sociedade, compreendendo criticamente o caminho da produção dos recursos bem como aspectos ligados à obsolescência e a sustentabilidade.
- **Página:** PDF p.62 (impressa 58); explicação/exemplos: PDF p.63 (impressa 59)
- **Explicação da habilidade (literal):** Importante aqui o aluno identificar e refletir sobre o caminho e impactos em que a produção da tecnologia tem em nossa sociedade. Assim, espera-se que o aluno reconheça a cadeia de produção da tecnologia, seus usos no cotidiano do ser humano e os impactos no meio ambiente.
- **Exemplos (literal):** O professor poderá elaborar um jogo que demonstre os caminhos da tecnologia, sua produção e seu descarte, considerando tomadas de decisão pelo aluno do que fazer durante o jogo.


> Nota (EF69): na tabela "POR ETAPA – 6º ao 9º ANO", vários textos de explicação/exemplos coincidem literalmente com os de habilidades de anos específicos (conferido por comparação: EF69CO02 = EF06CO02; EF69CO03 = EF06CO03; EF69CO06 = EF06CO06; EF69CO08 = EF06CO08; EF69CO09 = EF08CO05). Em EF69CO01 (PDF p.61) as colunas "Explicação" e "Exemplos" trazem o mesmo texto, e esse texto não é igual ao do EF06CO01 — é assim que está impresso no documento oficial e foi preservado.

## 6. Ensino Médio (fora do escopo do produto; só inventário)

| Código | Competência específica (início) | Habilidade (literal) | PDF p. |
|---|---|---|---|
| EM13CO01 | Compreender as possibilidades e os limites da Computação para resolver… | Explorar e construir a solução de problemas por meio da reutilização de partes de soluções existentes. | 66 |
| EM13CO02 | Compreender as possibilidades e os limites da Computação para resolver… | Explorar e construir a solução de problemas por meio de refinamentos, utilizando diversos níveis de abstração desde a especificação até a implementação. | 66 |
| EM13CO03 | Compreender as possibilidades e os limites da Computação para resolver… | Identificar o comportamento dos algoritmos no que diz respeito ao consumo de recursos como tempo de execução, espaço de memória e energia, entre outros. | 66 |
| EM13CO04 | Compreender as possibilidades e os limites da Computação para resolver… | Reconhecer o conceito de metaprogramação como uma forma de generalização na construção de programas, permitindo que algoritmos sejam entrada ou saída para outros algoritmos. | 66 |
| EM13CO05 | Compreender as possibilidades e os limites da Computação para resolver… | Identificar os limites da Computação para diferenciar o que pode ou não ser automatizado, buscando uma compreensão mais ampla dos limites dos processos mentais envolvidos na resolução de problemas. | 66 |
| EM13CO06 | Compreender as possibilidades e os limites da Computação para resolver… | Avaliar software levando em consideração diferentes características e métricas associadas. | 66 |
| EM13CO07 | Analisar criticamente artefatos computacionais, sendo capaz de identif… | Compreender as diferentes tecnologias, bem como equipamentos, protocolos e serviços envolvidos no funcionamento de redes de computadores, identificando suas possibilidades de escala e confiabilidade. | 68 |
| EM13CO08 | Analisar criticamente artefatos computacionais, sendo capaz de identif… | Entender como mudanças na tecnologia afetam a segurança, incluindo novas maneiras de preservar sua privacidade e dados pessoais on-line, reportando suspeitas e buscando ajuda em situações de risco. | 68 |
| EM13CO09 | Analisar situações do mundo contemporâneo, selecionando técnicas compu… | Identificar tecnologias digitais, sua presença e formas de uso, nas diferentes atividades no mundo do trabalho. | 68 |
| EM13CO10 | Analisar situações do mundo contemporâneo, selecionando técnicas compu… | Conhecer os fundamentos da Inteligência Artificial, comparando-a com a inteligência humana, analisando suas potencialidades, riscos e limites. | 68 |
| EM13CO11 | Analisar situações do mundo contemporâneo, selecionando técnicas compu… | Criar e explorar modelos computacionais simples para simular e fazer previsões, identificando sua importância no desenvolvimento científico. | 68 |
| EM13CO12 | Construir conhecimento usando técnicas e tecnologias computacionais, p… | Produzir, analisar, gerir e compartilhar informações a partir de dados, utilizando princípios de ciência de dados. | 70 |
| EM13CO13 | Construir conhecimento usando técnicas e tecnologias computacionais, p… | Analisar e utilizar as diferentes formas de representação e consulta a dados em formato digital para pesquisas científicas. | 70 |
| EM13CO14 | Construir conhecimento usando técnicas e tecnologias computacionais, p… | Avaliar a confiabilidade das informações encontradas em meio digital, investigando seus modos de construção e considerando a autoria, a estrutura e o propósito da mensagem. | 70 |
| EM13CO15 | Construir conhecimento usando técnicas e tecnologias computacionais, p… | Analisar a interação entre usuários e artefatos computacionais, abordando aspectos da experiência do usuário e promovendo reflexão sobre a qualidade do uso dos artefatos nas esferas do trabalho, do lazer e do estudo. | 70 |
| EM13CO16 | Construir conhecimento usando técnicas e tecnologias computacionais, p… | Desenvolver projetos com robótica, utilizando artefatos físicos ou simuladores. | 70 |
| EM13CO17 | Desenvolver projetos para investigar desafios do mundo contemporâneo, … | Construir redes virtuais de interação e colaboração, favorecendo o desenvolvimento de projetos de forma segura, legal e ética. | 70 |
| EM13CO18 | Desenvolver projetos para investigar desafios do mundo contemporâneo, … | Planejar e gerenciar projetos integrados às áreas de conhecimento de forma colaborativa, solucionando problemas, usando diversos artefatos computacionais. | 70 |
| EM13CO19 | Expressar e partilhar informações, ideias, sentimentos e soluções comp… | Expor, argumentar e negociar propostas, produtos e serviços, utilizando diferentes mídias e ferramentas digitais. | 72 |
| EM13CO20 | Expressar e partilhar informações, ideias, sentimentos e soluções comp… | Criar conteúdos, disponibilizando-os em ambientes virtuais para publicação e compartilhamento, avaliando a confiabilidade e as consequências da disseminação dessas informações. | 72 |
| EM13CO21 | Expressar e partilhar informações, ideias, sentimentos e soluções comp… | Comunicar ideias complexas de forma clara por meio de objetos digitais como mapas conceituais, infográficos, hipertextos e outros. | 72 |
| EM13CO22 | Expressar e partilhar informações, ideias, sentimentos e soluções comp… | Produzir e publicar conteúdo como textos, imagens, áudios, vídeos e suas associações, bem como ferramentas para sua integração, organização e apresentação, utilizando diferentes mídias digitais. | 72 |
| EM13CO23 | Agir pessoal e coletivamente com respeito, autonomia, responsabilidade… | Analisar criticamente as experiências em comunidades virtuais e as relações advindas da interação e comunicação com outras pessoas, bem como seus impactos na sociedade. | 74 |
| EM13CO24 | Agir pessoal e coletivamente com respeito, autonomia, responsabilidade… | Identificar e reconhecer como as redes sociais e artefatos computacionais em geral interferem na saúde física e mental de seus usuários. | 74 |
| EM13CO25 | Agir pessoal e coletivamente com respeito, autonomia, responsabilidade… | Dialogar em ambientes virtuais com segurança e respeito às diferenças culturais e pessoais, reconhecendo e denunciando atitudes abusivas. | 74 |
| EM13CO26 | Agir pessoal e coletivamente com respeito, autonomia, responsabilidade… | Aplicar os conceitos e pressupostos do direito digital em sua conduta e experiências com o cotidiano da cultura digital, bem como na produção e uso de artefatos computacionais. | 74 |

## 7. Norma complementar recente: Resolução CNE/CEB nº 2/2025 (Educação Digital e Midiática)

> Nota: esta Resolução **não reescreve nem renumera** as habilidades da BNCC Computação: a busca no texto do ato por "altera", "revoga", "anexo", "EF0", "EI03", "EF15" e "EF69" não retornou nenhuma ocorrência (só menções genéricas a "competências e habilidades" da BNCC). Ela estabelece diretrizes de integração curricular que **reforçam** o uso de computação desplugada na Educação Infantil e a cidadania digital como dimensão estruturante. Os trechos abaixo são literais [VERIFICADO].

**Art. 3º, II, IV e V (conceitos)** — PDF pp.2-3:

> II - educação digital escolar: conjunto de competências, habilidades e conhecimentos necessários ao pleno exercício da cidadania digital na contemporaneidade, estruturando-se a partir dos eixos de cultura digital, mundo digital e pensamento computacional, considerando os desafios e potencialidades da era digital relativos aos direitos digitais e inclusão digital, as dinâmicas sociais mediadas pela tecnologia e as transformações no mundo do trabalho;
> 
> III - educação midiática: prática que possibilita a leitura crítica do mundo, incluindo a relação com a cultura, a formação da identidade e a análise crítica das mídias como instrumentos que moldam as formas de ser, compreender e agir na sociedade contemporânea, possibilitando uma análise das informações recebidas pelos mais diferentes suportes, bem como a produção de conteúdo de forma ética e responsável;
> 
> IV - pensamento computacional: habilidade de compreender, analisar, definir, modelar, resolver, comparar e automatizar problemas e suas soluções de forma metódica e sistemática, por meio do desenvolvimento da capacidade de criar e adaptar algoritmos, aplicando fundamentos da computação para alavancar e aprimorar a aprendizagem e o pensamento criativo e crítico nas diversas áreas do conhecimento; e
> 
> V - educação digital e midiática: área interdisciplinar que inclui as competências previstas na BNCC relativas ao uso de tecnologias, comunicação, reflexão e análise de informações e mídias, cultura digital, mundo digital e pensamento computacional, em consonância com as indicações do eixo de Educação Digital Escolar da Lei nº 14.533, de 11 de janeiro de 2023.

**Art. 28 e 29 (cidadania digital como dimensão estruturante)** — PDF p.9:

> Art. 28. As políticas de educação digital, midiática e computacional na Educação Básica, em seus elementos curriculares, devem ser desenvolvidas com base nos documentos oficiais vigentes, especialmente na Base Nacional Comum Curricular – BNCC.
> 
> Art. 29. Na implementação da educação digital e midiática, as redes de ensino deverão observar as seguintes diretrizes:
> 
> I - a educação digital e midiática será integrada de forma transversal ou como componente específico e disciplinar, de acordo com a escolha da rede de ensino e da escola, considerando as diferenças entre etapas de ensino, promovendo sempre a colaboração entre diferentes disciplinas e áreas de conhecimento, como história das técnicas e das ciências, humanidades digitais, sociologia da ciência, ciência da computação, ciências sociais computacionais, multiletramentos, comunicação, letramento computacional, matemática e educação linguística, entre outras;
> 
> II - a compreensão de algoritmos, do uso de dados para o treinamento de máquinas, das plataformas digitais e das diferentes formas de Inteligência Artificial – IA, além de suas implicações éticas e sociais;
> 
> III - o letramento computacional deve integrar os conteúdos e aprendizagens curriculares como um elemento essencial para preparar os estudantes para os desafios da sociedade contemporânea;
> 
> IV - o uso de dispositivos tecnológicos (computadores, celulares, telas), linguagens (computacional, midiática, hyperlinks, algoritmos) e mídias (impressas, rádio, televisão e redes sociais) demanda a identificação de competências e saberes específicos, sendo necessária a interconexão desses aspectos culturais nas sociedades contemporâneas para o desenvolvimento de capacidades complexas e interdisciplinares, superando a compartimentalização característica de formas anteriores de conhecimento e comunicação;
> 
> V - a cidadania digital deve ser considerada como dimensão estruturante das competências e habilidades relacionadas à educação digital e midiática, associando os elementos técnicos, como programação e construção de dispositivos, à compreensão crítica da interação entre os indivíduos e os meios digitais, além de seus limites e possibilidades; e
> 
> VI - a construção de currículos para a implementação da BNCC e da educação digital e midiática deve estar fundamentada nos princípios da proteção de direitos individuais e coletivos e desenvolvimento da cidadania digital, considerando as desigualdades e violências presentes no ambiente digital e incluir reflexões sobre plataformas digitais e regulação, representação e representatividade, modelos de negócios e uso de dados, segurança online, responsabilidade e participação cidadã, bem como as diversas possibilidades de uso positivo e fortalecedor dos ambientes digitais para o bem comum.

**Art. 32 a 34 (etapas)** — PDF pp.10-11:

> Art. 32. Na Educação Infantil devem ser assegurados os direitos de aprendizagem e desenvolvimento, para que as crianças tenham condições de aprender e se desenvolver, atentando às diferentes fases do seu desenvolvimento, introduzindo a educação digital e midiática com alguns elementos de brincadeiras e jogos que podem ajudar na construção de conceitos iniciais.
> 
> § 1º A construção do currículo da educação infantil deverá incluir:
> 
> I - a prioridade à experiência e exploração do mundo;
> 
> II - a integração da família para conscientização sobre o uso equilibrado de dispositivos digitais; e
> 
> III - a computação desplugada.
> 
> § 2º A vocação da educação digital e midiática na Educação Infantil é de estimular e servir de apoio ao desenvolvimento da criança, devendo as habilidades estar integradas aos campos de experiências.
> 
> Art. 33. Na etapa dos Anos Iniciais do Ensino Fundamental a educação digital e midiática deverá ser inserida com alguns elementos de brincadeiras e jogos para ajudar na compreensão da língua e das linguagens, na identificação de padrões, servir para consolidar conhecimentos matemáticos e lógicos e estimular a leitura e a análise de informações e reconhecimento de fontes, respeitando o foco na alfabetização.
> 
> Parágrafo único. A construção do currículo dos Anos Iniciais do Ensino Fundamental deverá incluir:
> 
> I - a prioridade à alfabetização;
> 
> II - o pensamento computacional para consolidar conhecimentos matemáticos e lógicos;
> 
> III - a educação digital e midiática para consolidar a autonomia de leitura, apresentar os ambientes digitais e suas funções sociais, e introduzir conceitos essenciais da educação midiática como autoria e propósito dos conteúdos, evidências, representação e outros; e
> 
> IV - a promoção da segurança e dos direitos digitais, assegurando proteção sem comprometer a autonomia, garantindo o direito à informação e incentivando o uso ético e crítico das mídias.
> 
> Art. 34. Na etapa dos Anos Finais do Ensino Fundamental, a educação digital e midiática deverá ser integrada no projeto de vida dos estudantes, permitindo um trabalho pedagógico apropriado com os dispositivos digitais, articulada com outros componentes e disciplinas.
> 
> Parágrafo único. A construção do currículo dos Anos Finais do Ensino Fundamental deverá incluir:
> 
> I - a educação digital e midiática crítica e criativa;
> 
> II - o desenvolvimento do pensamento complexo e da programação; e
> 
> III - a educação digital e midiática voltada às demandas da juventude, e a reflexão sobre cidadania digital e participação social.

**Art. 36 (prazos)** — PDF p.12:

> Art. 36. A elaboração dos novos currículos, acompanhados de plano de formação docente, deve se dar ao longo do ano de 2025, com efetiva implementação obrigatória a partir do ano de 2026, cabendo às redes de ensino discutir com a comunidade escolar se esta implementação se realizará com a opção de currículos de transição, em função de cada etapa de ensino e do nível de proficiência e necessidades de formação do corpo docente.
> 
> § 1º A implementação na Educação Infantil poderá ser concomitante em todos os anos, integrando os conteúdos e brincadeiras aos campos de experiências já programados.
> 
> § 2º A implementação nos Anos Iniciais do Ensino Fundamental poderá ser concomitante.
> 
> § 3º A implementação nos Anos Finais do Ensino Fundamental deverá levar em consideração o grau de proficiência do corpo docente.

> Nota: o Art. 36 fixa "efetiva implementação obrigatória a partir do ano de 2026"; na data desta extração (19/12/2026) esse prazo já passou, então materiais novos devem assumir que as redes já estão em implementação. O art. 36, § 1º diz que, na Educação Infantil, a implementação "poderá ser concomitante em todos os anos, integrando os conteúdos e brincadeiras aos campos de experiências já programados".

## 8. Notas, anomalias e lacunas

1. **Código impresso "EF05CO011"** (PDF p.36, impressa p.32): o Anexo imprime três dígitos neste código. O JSON mantém `codigo = "EF05CO011"` (literal) e `codigo_normalizado = "EF05CO11"`. A cópia secundária (Canoas) reproduz o mesmo erro, o que sugere cópia do original.
2. **Tabelas paralelas**: não confundir EF15CO/EF69CO ("por etapa") com as habilidades por ano. Ver nota na seção 2.2.
3. **Rótulos de tabela normalizados** no JSON (campos `organizador`, `objeto_especifico`, `objeto_conhecimento`): removi a marca " (cont.)" (continuação de tabela, em EF09CO05) e juntei a palavra "responsabilidad e" que o extrator partiu (EF09CO06–09). Os rótulos exatamente como lidos ficam em `rotulos_literais_pdf`. O texto das habilidades **não** sofreu nenhuma correção.
4. **Coluna sem título no 6º–9º ano**: entre "objeto de conhecimento" e a habilidade com código há uma coluna que, no PDF, está sob o cabeçalho "HABILIDADE" (ex.: "Construir e analisar soluções computacionais de problemas de diferentes áreas do conhecimento…"). Guardada como `habilidade_geral_da_celula`; o nome do campo é meu, não do documento.
5. **Versão do Anexo**: o PDF usado é o hospedado em gov.br/mec "escolas-conectadas" (diagramado em 13/04/2022). O Parecer homologado em 3/10/2022 cita "anexos (documento SEI 3247470)", sem reproduzir as tabelas. Não consegui baixar a cópia de `portal.mec.gov.br/docman/...236791...` para comparar. Checagem cruzada com fonte secundária (Referencial Curricular de Canoas/RS): 92 das 104 habilidades EF coincidem palavra por palavra; as 12 restantes diferem por ponto final omitido, caixa baixa, texto acrescentado após a habilidade ou erros de digitação da prefeitura (ex.: "compreenção", "froma", "uando"), ou por ausência (EF04CO06) — nenhuma contradiz o texto oficial extraído. [SECUNDÁRIO]
6. **Lacuna**: não há, no Anexo, objetos de conhecimento para a Educação Infantil nem vínculo explícito objetivo ↔ campo de experiência (ver seção 3).
7. **Lacuna**: o Anexo não traz competências por etapa para a Educação Infantil; só premissas.
8. **Parecer CNE/CEB 4/2025** foi baixado mas não analisado em detalhe; a Resolução CNE/CEB 2/2025 que dele decorre está citada acima. Se o produto for citar "Educação Digital e Midiática", vale ler os eixos de educação midiática no Parecer 4/2025 (pendente).

## 9. Rastreabilidade dos arquivos

```text
60aab0b192acf867bc582dc06678cd8f3bc597e8f1b65256fc7bf04190bb793d  05-anexo-gov-escolas-conectadas/anexo.pdf
e73513f4cb43ccaa5b23da60244aa18f3ca15a3133d16e6ce5a775d3edac1d12  04-parecer-gov/parecer.pdf
29379f5a7be6d5c77961ec90b42d3c095bb0942da492e4bd954af532fa2b6357  02-resolucao-abmes/resolucao.pdf
6451a16bfd1d286179ea7cd62388320dc47f8f79a20eab0c32fc504f18347617  06-parecer-2025-gov/pceb004_25.pdf
0a3c1a814db467880f9eca6c3f2d4efa9e61d3e71b5f86aa9ef5f3413f04d76e  07-resolucao-2025-gov/rceb002_25.pdf
```

Scripts: `tools/bncc_pdfgeom.py` (geometria da tabela), `tools/extrair_bncc_computacao.py` (gera o JSON), `tools/validar_bncc_computacao.py` (valida), `tools/gerar_md_bncc_computacao.py` (gera este arquivo). Texto bruto extraído: `research/bncc/texto-extraido/`.
