# Modelo de atividade (bloco do kit.yaml + anatomia da página)

## Bloco no kit.yaml
```yaml
- id: A03
  titulo: "Leve o robô até a bateria"          # verbo + objeto concreto; sem "Atividade 3"
  eixo: pensamento-computacional                 # pensamento-computacional | mundo-digital | cultura-digital
  conceitos: [sequencia, algoritmo]              # vocabulário em data/regras.yaml (1 principal + até 1 de apoio)
  codigos_bncc: [EF01CO02]                       # SÓ via bncc_lookup.py; ≤ 3
  justificativa_bncc: "A criança escreve e executa uma sequência de passos que leva o robô à meta, que é a operação descrita na habilidade."
  objetivo_observavel: "Montar uma sequência de até 5 cartas de seta que leve o robô até a bateria sem bater nas pedras."
  evidencia: "O professor vê a fila de cartas colada na ordem certa e ouve a criança executar passo a passo com o dedo."
  decisao_computacional: "Escolher qual seta vem depois da outra prevendo o caminho."
  mecanica_principal: grade_programacao          # data/regras.yaml → mecanicas
  manipulativos: {recortar: true, montar: false, colar: true, jogo: false, corporal: false}
  peca_min_mm: 35
  versao_sem_recorte: "Peças plastificadas/impressas em papel cartão reutilizáveis, ou a criança desenha as setas com giz no tapete da sala."
  nao_depende_so_de_cor: true
  usa_tela: false
  tempo_min: 30
  materiais: [tesoura sem ponta, cola, 1 folha por criança]
  origem: original                               # original | adaptada:<id do catálogo>
  grade:                                         # opcional; se existir, o solver verifica
    linhas: 4
    colunas: 4
    modo: absoluto
    inicio: [3, 0, N]
    meta: [0, 3]
    obstaculos: [[1, 1], [2, 2]]
    gabarito: [cima, cima, cima, direita, direita, direita]
    otimo: true
    max_comandos: 8
    pecas: {cima: 4, direita: 4, baixo: 1, esquerda: 1}   # peças recortáveis na folha
  acessibilidade: [forma+cor nos comandos, peças grandes, versão sem recorte]
  extensao: "Desafio: chegar com menos cartas. Depois, a criança troca de folha e depura a sequência do colega."
```

## Anatomia da página do aluno (de cima para baixo)
1. **Faixa de título**: nº da atividade (chip) + título + selo "Para a criança".
2. **Nome/Data** (só onde a folha é entregue/recolhida; pré-escola: apenas "Nome").
3. **Instrução** em 1–2 linhas, verbo no imperativo; pré-escola: ícones/seta-guia + leitura pelo professor (instrução vai na folha do professor).
4. **Área de trabalho** — maior elemento da página (grade, trilha, tabuleiro, lacunas para colar).
5. **Faixa de recorte** (linha tracejada + tesoura) e as peças com gutter ≥ 4–5 mm.
6. **Rodapé**: nome do produto + código BNCC (discreto).
Uma ideia por página. Se precisar de 2 páginas, a 2ª é "continua" (peças ou desafio extra), nunca preenchimento.

## Anatomia da folha do professor (por atividade, junto do plano)
Objetivo e código (texto oficial literal), como introduzir (2–3 falas prontas), gabarito visual (use `caminho=` na `grade()`), erros comuns esperados e como intervir, pergunta de sistematização, adaptação sem recorte, e como registrar a evidência.
