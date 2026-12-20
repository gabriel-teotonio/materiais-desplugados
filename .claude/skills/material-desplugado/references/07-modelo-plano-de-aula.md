# Modelo de plano de aula
Campos obrigatórios no `kit.yaml` (validados por `validar_kit.py`): `id, titulo, atividade_ids, duracao_min, objetivos, materiais, preparacao, roteiro[{min,etapa,o_que}], perguntas_mediadoras, adaptacoes, avaliacao`. A soma de `roteiro[].min` deve fechar com `duracao_min` (±5). Inclua tempo de recorte/preparação no roteiro e na `preparacao` (em minutos). Exemplo válido: `templates/kit.exemplo.yaml`.
Etapas do roteiro: abertura (lúdica/corpo) → desenvolvimento (mão na massa) → sistematizacao (reflexão: "o que o robô precisou saber?", "onde estava o erro?") → encerramento.
Na página do professor, cite o código BNCC com o **texto oficial literal** (via `bncc_lookup.py`), os erros comuns esperados e como intervir, e o gabarito visual.

---
## Base de evidência (da pesquisa pedagógica, §4–5)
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

