# Gate A (BNCC) - robo-bit-pre

Todos os 5 códigos existem (bncc_lookup rc=0): EI03CO01, 02, 03, 04, 06. Etapa correta (EI03 = pré-escola, 5 anos). O grep só encontrou códigos no kit.yaml, e as pastas paginas/ e dist/ estão vazias. Isso deixa sem verificação peça_min, daltonismo e a evidência na folha.

| atividade | código | veredito | motivo | correção mínima |
|---|---|---|---|---|
| A01 Jardim | EI03CO01 | OK | Reconhecer padrão de repetição em desenhos, movimentos e sons. A criança completa e diz o padrão, o que bate com o verbo. Evidência observável. | P01 diz "cada criança lê o padrão". A criança não é alfabetizada. Trocar "lê" por "diz/conta". |
| A02 Feijão | EI03CO02 | OK | Expressar etapas de forma clara e ordenada. A narração "primeiro/depois" exercita a habilidade. | Garantir que a evidência seja a fala, não só a colagem. O conceito "algoritmo" fica fraco. |
| A03 Robô-bateria | EI03CO03 + CO04 | AJUSTAR | CO03 (executar com objetos) é exercida com o dedo na grade. CO04 (criar e representar) é fraca: a criança monta 4 cartas para um problema já dado. Há 2 soluções ótimas de 4 passos: cima,cima,direita,direita e direita,direita,cima,cima. O gabarito lista só uma. Plano e avaliação pedem "outro caminho / mais curto", que é CO05 (comparar soluções) e não está citado. Nenhum outro caminho é mais curto que 4. | Aceitar as duas soluções no gabarito. Citar EI03CO05 ou tirar "mais curto/outro caminho". Reescrever CO04 como "representa o caminho com setas". |
| A04 Luz verde/vermelha | EI03CO06 | AJUSTAR | CO06 é "decisões em dois estados (V/F)". A tarefa é mapear verde para anda e vermelho para para, um estímulo-resposta. É aderente só se a criança formula o estado ("está verde? sim/não"). `nao_depende_so_de_cor: true` é duvidoso, porque o semáforo distingue as luzes pela cor. | Marcar o estado também por símbolo ou posição (círculo cheio/vazio, ícone de pé/mão). Pedir a pergunta "é verdade que está verde?". |

## Cobertura
- Os 4 eixos de atividade são pensamento computacional. Não há mundo digital nem cultura digital. EI03CO07 (ligado/desligado) é viável desplugado, e o kit não precisa dele.
- "Localização espacial" está em A03 como conceito, sem objetivo próprio nem código.
- A capa e o título não prometem nada que falte, e "programar" é coberto por A03.

## Outros pontos
- tempo_min não bate com o plano. A01 e A02 declaram 20 min cada, mas o plano dá 14 e 12. A03 declara 25 e o plano dá 15. A04 declara 20 e o plano dá 11. Cortar e colar com crianças de 5 anos em 11 a 15 min é apertado.
- Res. CNE/CEB 2/2025 está nas premissas e não foi verificada por mim.
- Marketing: o kit não traz "100% alinhado à BNCC". Só usar essa frase depois de corrigir A03 e A04 e de conferir as páginas.

## Veredito geral: APROVADO COM RESSALVAS
Nenhum código inexistente ou de ano errado. A03 e A04 precisam de ajuste antes da diagramação. Rever as páginas quando existirem.
