#!/usr/bin/env python3
"""solver.py — prova que atividades de grade/robô são resolvíveis e confere gabaritos e atividades de depuração.

Como biblioteca: simular(grade, programa), menor_programa(grade), contar_menores(grade)
Como CLI:  python3 -I solver.py kit.yaml        (verifica toda atividade com chave `grade`)

Formato em kit.yaml (por atividade):
  grade:
    linhas: 4
    colunas: 4
    modo: absoluto            # absoluto (cima/baixo/esquerda/direita) | relativo (frente/girar_esq/girar_dir)
    inicio: [3, 0, N]         # linha, coluna, direção (N/E/S/W; no modo absoluto a direção é ignorada)
    meta: [0, 3]
    obstaculos: [[1, 1], [2, 2]]
    paredes: [[[0,0],"E"]]    # opcional: parede na aresta E ou S da célula
    gabarito: [cima, cima, cima, direita, direita, direita]   # opcional: programa correto
    otimo: true               # exige que o gabarito seja o MENOR possível
    unica: false              # true => exige que exista exatamente 1 menor solução
    max_comandos: 8           # limite de cartas disponíveis na folha
    pecas: {cima: 4, direita: 4}   # inventário de cartas recortáveis impressas na folha (o solver confere com o gabarito)
    depuracao:                # opcional: programa com erro(s) que o aluno deve consertar
      com_erro: [cima, direita, direita]
      corrigido: [cima, cima, cima, direita, direita, direita]
      n_erros: 1                # opcional: nº de cartas erradas; o solver confere
Programas aceitam laços e condições:
  {repetir: 3, corpo: [frente, girar_dir]}   {se: obstaculo_frente, entao: [girar_dir], senao: [frente]}
"""
from __future__ import annotations
import sys
from collections import deque
from pathlib import Path

DELTA = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
ABS = {"cima": "N", "baixo": "S", "esquerda": "W", "direita": "E"}
DIRS = "NESW"


class Erro(Exception):
    pass


def _expandir(prog):
    for cmd in prog:
        if isinstance(cmd, dict) and "repetir" in cmd:
            for _ in range(int(cmd["repetir"])):
                yield from _expandir_corpo(cmd["corpo"])
        else:
            yield cmd


def _expandir_corpo(corpo):
    yield from _expandir(corpo)


def _bloqueado(g, r, c, d):
    nr, nc = r + DELTA[d][0], c + DELTA[d][1]
    if not (0 <= nr < g["linhas"] and 0 <= nc < g["colunas"]):
        return "saiu da grade", None
    if [nr, nc] in [list(o) for o in g.get("obstaculos", [])]:
        return "bateu em obstáculo", None
    for (cel, lado) in g.get("paredes", []):
        if lado == "E" and list(cel) == [r, c] and d == "E": return "bateu na parede", None
        if lado == "E" and list(cel) == [nr, nc] and d == "W": return "bateu na parede", None
        if lado == "S" and list(cel) == [r, c] and d == "S": return "bateu na parede", None
        if lado == "S" and list(cel) == [nr, nc] and d == "N": return "bateu na parede", None
    return None, (nr, nc)


def simular(g: dict, programa: list):
    """Retorna (estado_final, trilha, erro|None). estado = (linha, coluna, dir)."""
    r, c, d = g["inicio"]
    modo = g.get("modo", "absoluto")
    trilha = [(r, c)]

    def exec_bloco(bloco):
        nonlocal r, c, d
        for cmd in bloco:
            if isinstance(cmd, dict) and "repetir" in cmd:
                for _ in range(int(cmd["repetir"])):
                    exec_bloco(cmd["corpo"])
            elif isinstance(cmd, dict) and "se" in cmd:
                cond = cmd["se"]
                if cond == "obstaculo_frente":
                    v = _bloqueado(g, r, c, d)[0] is not None
                else:
                    raise Erro(f"condição desconhecida: {cond}")
                exec_bloco(cmd.get("entao", []) if v else cmd.get("senao", []))
            else:
                if modo == "absoluto":
                    if cmd not in ABS: raise Erro(f"comando '{cmd}' inválido no modo absoluto")
                    dd = ABS[cmd]
                elif cmd == "frente": dd = d
                elif cmd == "girar_dir": d = DIRS[(DIRS.index(d) + 1) % 4]; continue
                elif cmd == "girar_esq": d = DIRS[(DIRS.index(d) - 1) % 4]; continue
                else: raise Erro(f"comando '{cmd}' inválido no modo relativo")
                err, nxt = _bloqueado(g, r, c, dd)
                if err: raise Erro(err)
                r, c = nxt; trilha.append((r, c))
    try:
        exec_bloco(programa)
    except Erro as e:
        return (r, c, d), trilha, str(e)
    return (r, c, d), trilha, None


def _acoes(g):
    return list(ABS) if g.get("modo", "absoluto") == "absoluto" else ["frente", "girar_esq", "girar_dir"]


def menor_programa(g: dict, limite: int = 40):
    """BFS sobre (linha, col, dir). Retorna lista de comandos (um dos menores) ou None."""
    ini = tuple(g["inicio"]); meta = tuple(g["meta"])
    absoluto = g.get("modo", "absoluto") == "absoluto"
    key = (lambda s: s[:2]) if absoluto else (lambda s: s)
    fila = deque([(ini, [])]); vis = {key(ini)}
    while fila:
        s, p = fila.popleft()
        if (s[0], s[1]) == meta: return p
        if len(p) >= limite: continue
        for a in _acoes(g):
            fim, _, err = simular({**g, "inicio": list(s)}, [a])
            if err: continue
            if key(fim) in vis: continue
            vis.add(key(fim)); fila.append((fim, p + [a]))
    return None


def contar_menores(g: dict) -> int:
    """Quantos programas distintos de comprimento mínimo levam à meta (mede ambiguidade do desafio)."""
    m = menor_programa(g)
    if m is None: return 0
    n = len(m); ini = tuple(g["inicio"]); meta = tuple(g["meta"])
    atual = {ini: 1}
    for _ in range(n):
        prox = {}
        for s, k in atual.items():
            for a in _acoes(g):
                fim, _, err = simular({**g, "inicio": list(s)}, [a])
                if not err: prox[fim] = prox.get(fim, 0) + k
        atual = prox
    return sum(k for s, k in atual.items() if (s[0], s[1]) == meta)


def verificar(g: dict, nome: str = "") -> tuple[list, list]:
    erros, info = [], []
    for k in ("linhas", "colunas", "inicio", "meta"):
        if k not in g: erros.append(f"{nome}: grade sem '{k}'"); return erros, info
    m = menor_programa(g)
    if m is None:
        erros.append(f"{nome}: SEM SOLUÇÃO — a meta é inalcançável"); return erros, info
    info.append(f"{nome}: menor programa = {len(m)} comandos; soluções mínimas distintas = {contar_menores(g)}")
    gab = g.get("gabarito")
    if gab is not None:
        fim, _, err = simular(g, gab)
        if err: erros.append(f"{nome}: gabarito falha ({err})")
        elif (fim[0], fim[1]) != tuple(g["meta"]): erros.append(f"{nome}: gabarito termina em {fim[:2]}, meta é {tuple(g['meta'])}")
        elif g.get("otimo") and len(gab) > len(m): erros.append(f"{nome}: gabarito tem {len(gab)} comandos, existe solução com {len(m)}")
        if g.get("max_comandos") and len(gab) > g["max_comandos"]:
            erros.append(f"{nome}: gabarito precisa de {len(gab)} cartas, mas max_comandos={g['max_comandos']}")
    pecas = g.get("pecas")
    if pecas is not None and gab is not None:
        usados = {}
        def _conta(bloco):
            for c in bloco:
                if isinstance(c, dict) and "repetir" in c:
                    usados["repetir"] = usados.get("repetir", 0) + 1; _conta(c["corpo"])
                elif isinstance(c, dict) and "se" in c:
                    usados["se"] = usados.get("se", 0) + 1; _conta(c.get("entao", [])); _conta(c.get("senao", []))
                else: usados[c] = usados.get(c, 0) + 1
        _conta(gab)
        for cmd, n in usados.items():
            if pecas.get(cmd, 0) < n: erros.append(f"{nome}: gabarito usa {n}× '{cmd}', mas a folha só tem {pecas.get(cmd, 0)} peça(s) — faltam cartas")
        info.append(f"{nome}: inventário de peças confere com o gabarito ({sum(usados.values())} cartas usadas de {sum(pecas.values())})" if not any('faltam cartas' in e for e in erros) else f"{nome}: inventário insuficiente")
    if g.get("unica") and contar_menores(g) != 1:
        erros.append(f"{nome}: pediu solução única, mas há {contar_menores(g)} soluções mínimas")
    dep = g.get("depuracao")
    if dep:
        fim, _, err = simular(g, dep["com_erro"])
        if not err and (fim[0], fim[1]) == tuple(g["meta"]): erros.append(f"{nome}: o programa 'com_erro' na verdade funciona — não há bug")
        fim, _, err = simular(g, dep["corrigido"])
        if err or (fim[0], fim[1]) != tuple(g["meta"]): erros.append(f"{nome}: o programa 'corrigido' não chega à meta ({err or fim[:2]})")
        diff = sum(1 for a, b in zip(dep["com_erro"], dep["corrigido"]) if a != b) + abs(len(dep["com_erro"]) - len(dep["corrigido"]))
        info.append(f"{nome}: depuração com {diff} diferença(s) entre programa com erro e corrigido")
        if dep.get("n_erros") is not None and dep["n_erros"] != diff:
            erros.append(f"{nome}: depuração declara n_erros={dep['n_erros']}, mas o programa com erro difere do corrigido em {diff} carta(s)")
    return erros, info


def verificar_semaforos(g: dict, nome: str = "") -> tuple[list, list]:
    """Atividade de decisão em dois estados: cada 'verde' => anda 1 casa; 'vermelho' => fica.
    g = {estados: [verde|vermelho...], casa_final: N, casas: M, pecas: {anda: a, para: p}}"""
    erros, info = [], []
    est = g.get("estados") or []
    if not est or any(e not in ("verde", "vermelho") for e in est): return [f"{nome}: 'estados' deve listar verde/vermelho"], info
    verdes = est.count("verde"); verm = est.count("vermelho")
    if g.get("casa_final") != verdes: erros.append(f"{nome}: casa_final declarada={g.get('casa_final')}, mas o resultado correto é {verdes} (nº de verdes)")
    if g.get("casas") is not None and verdes >= g["casas"]: erros.append(f"{nome}: trilha tem {g['casas']} casas (0..{g['casas']-1}) e o robô chegaria à casa {verdes}")
    if verdes in (0, len(est)): erros.append(f"{nome}: todos os semáforos iguais — não há decisão a tomar")
    pc = g.get("pecas") or {}
    if pc.get("anda", 0) < verdes or pc.get("para", 0) < verm: erros.append(f"{nome}: precisa de {verdes}× 'anda' e {verm}× 'para'; folha tem {pc}")
    info.append(f"{nome}: {len(est)} semáforos ({verdes} verdes, {verm} vermelhos) → casa final {verdes}; peças {pc}")
    return erros, info


def main():
    import yaml
    if len(sys.argv) < 2: sys.exit(__doc__)
    spec = yaml.safe_load(Path(sys.argv[1]).read_text())
    total = 0; falhas = []
    for at in spec.get("atividades", []):
        if "semaforos" in at:
            total += 1
            e, i = verificar_semaforos(at["semaforos"], at.get("id", "?"))
            for x in i: print("  ok  ", x)
            falhas += e
        if "grade" in at:
            total += 1
            e, i = verificar(at["grade"], at.get("id", "?"))
            for x in i: print("  ok  ", x)
            falhas += e
    for f in falhas: print("  ERRO", f)
    print(f"solver: {total} atividades de grade verificadas, {len(falhas)} erros")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
