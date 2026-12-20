# Gate A pedagógico: robo-bit-pre (pré-escola, 5 anos, turma de 20, 40 min)

Escopo: só kit.yaml existe (paginas/ e dist/ vazios; não revisei PDF/HTML). validar_kit.py: APROVADO (0 erros, 0 avisos). solver.py: A03 resolvível, ótimo = 4 comandos, 2 soluções mínimas, 8 peças (4 usadas). O validador NÃO checa os problemas abaixo.

## BLOQUEIA ENTREGA
1. P01/P02 (tempo): tempo_min das atividades não bate com o roteiro. A01+A02 = 20+20 = 40 min, mas o roteiro dá 14+12 = 26. A03+A04 = 25+20 = 45 min, mas o roteiro dá 15+11 = 26. Além disso, 14 min para 20 crianças de 5 anos recortarem, colarem e dizerem o padrão é irreal. Em P02 são cerca de 14 recortes mais colagem em 26 min. Correção: padrão = peças pré-recortadas (a ref. 03 manda isso para a pré-escola). Recorte vira opcional. Alinhar tempo_min ao roteiro (14/12 e 15/11). Declarar o tempo de preparação do professor (recortar 20 jogos de peças, cerca de 30 min ou mais).
2. A04 (pseudoatividade): cada semáforo tem 1 ação certa. A criança só faz correspondência verde=anda e vermelho=para, sem prever nada. Correção mínima: colocar os 6 semáforos numa trilha de 6 casas, com um peão ou o dedo. A criança decide em cada casa e prevê onde o robô para. Ou a criança desenha o próprio semáforo para o colega.
3. A04 (inclusão): "verde/vermelho" depende da cor, apesar de nao_depende_so_de_cor: true. Correção: ícones redundantes (mão aberta ou pé andando para "anda", mão de pare para "para"), e semáforo com a posição da luz marcada (alto/baixo). A versão P&B tem de funcionar.

## AJUSTAR
4. A02 (ambiguidade): a ordem do plantio é discutível. "E se o regador viesse antes do feijão?" é válido (algodão molhado antes da semente). Correção: 4 cartas de ordem única (semente, regar, broto, planta) e trocar a pergunta do plano.
5. A03 (instrução): o P02 mistura grade de papel (cima = topo da folha) e robô humano no chão. "Cima" e "direita" no chão são ambíguos ("de quem?"). Correção: marcar a "parede do quadro" no chão com fita ou figura, ou usar só o dedo na folha. Só 1 criança é robô por vez, então as outras 19 esperam. Fazer em trios.
6. A03: a pergunta "esse é mais curto?" não tem resposta, porque a linha tem 4 casas e os 2 caminhos têm 4 passos. Trocar por "tem outro do mesmo tamanho?". A linha de 4 casas iguais ao gabarito entrega a resposta; pôr 5 casas ou conferir que a criança prevê antes de colar. A depuração está sem prática: não há erro para achar. Sugestão: 1 programa errado pronto para a turma consertar.
7. A01/A02/A04 (verificação por eliminação): com as peças contadas exatamente, a última peça se coloca sem pensar. Incluir 1-2 peças extras (distratoras) em A01 e A04. Dar a cada criança mais "anda"/"para" do que o necessário.
8. P01/P02 (carga): P02 introduz espacial/direção e condicional na mesma aula, e a abertura de 8 min junta duas brincadeiras. A ref. 03 recomenda blocos de 5-10 min e 1 conceito por atividade. Recomendo: abertura só com Batatinha frita (A04) e robô humano na sistematização ou na aula seguinte. No desenvolvimento, alternar corpo e mesa a cada 8-10 min.
9. Avaliação: "ouve cada criança ler o padrão" para 20 crianças é inviável. Usar observação por amostra (5 por aula, rodízio) ou uma pergunta-ticket. Trocar "lê" por "diz" ou "mostra", pois as crianças não leem.
10. Antropomorfismo: "o robô sabe se anda", "o robô errou", "o que o robô precisa saber". Trocar por "quem escreveu o programa decide" e "o programa/a ordem está errado". Evita a ideia de que o robô entende.
11. Inclusão: não há versão P&B declarada. Faltam alternativa para motricidade na roda e na grade do chão (cadeira de rodas) e figuras diversas (confirmar nas páginas).

## SUGESTÃO
12. Ligar A01 a A02 com o vocabulário "repete" e "primeiro/depois" na sistematização.
13. Registrar no guia que os limites (grade 3x3, 4 comandos) são prática comum e precisam de piloto com crianças reais.

## Veredito
NÃO APROVADO para entrega: corrigir os itens 1-3 e revisar 4-10. A estrutura geral está sólida: A03 é resolvível e dentro dos limites da etapa, a progressão de padrão para sequência, depois grade e condicional, é coerente, os objetivos são observáveis e não há tela. Reavaliar depois que as páginas (paginas/) existirem, pois direção do robô, número de peças e contraste não puderam ser conferidos.
