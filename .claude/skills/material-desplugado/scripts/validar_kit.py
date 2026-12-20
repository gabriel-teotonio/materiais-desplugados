#!/usr/bin/env python3
"""validar_kit.py — Gate A: valida kit.yaml (a especificação do produto) ANTES de produzir páginas.

  python3 -I validar_kit.py produtos/<slug>/kit.yaml

Reprova (exit 1) quando: código BNCC inexistente ou de ano/etapa errados; atividade sem objetivo observável,
evidência, conceito ou origem; mecânica principal proibida (cobrir/pintar/ligar pontos...); pouco mão na massa
(recortar/montar/jogar/corporal); atividade que depende de tela; plano de aula incompleto; solver reprova grade.
"""
import json, re, subprocess, sys
from pathlib import Path
import yaml

SK = Path(__file__).resolve().parent.parent
R = yaml.safe_load((SK / "data" / "regras.yaml").read_text(encoding="utf-8"))


def codigos_validos() -> dict:
    d = {}
    for f in (SK / "data").glob("bncc-*.json"):
        for it in json.loads(f.read_text(encoding="utf-8")):
            d[it["codigo"].upper()] = it
    return d


def anos_do_codigo(cod: str):
    m = re.match(r"EF(\d\d)", cod)
    if m:
        a = m.group(1)
        return set(range(int(a[0]), int(a[1]) + 1)) if a[0] != "0" and int(a[1]) > int(a[0]) else {int(a)}
    return None


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    kitp = Path(sys.argv[1]); kit = yaml.safe_load(kitp.read_text(encoding="utf-8"))
    E, W = [], []
    cods = codigos_validos()
    if not cods: E.append("data/bncc-*.json vazio: não dá para validar códigos BNCC")
    prod = kit.get("produto", {})
    for k in ("titulo", "slug", "etapa", "anos", "preco_alvo_brl"):
        if not prod.get(k): E.append(f"produto.{k} ausente")
    etapa = prod.get("etapa")
    if etapa not in R["etapas"]: E.append(f"produto.etapa '{etapa}' inválida ({R['etapas']})")
    anos = set(prod.get("anos") or [])
    if etapa in R["anos_por_etapa"] and not anos <= set(R["anos_por_etapa"][etapa]):
        E.append(f"produto.anos {sorted(anos)} fora de {R['anos_por_etapa'][etapa]} para {etapa}")
    ats = kit.get("atividades") or []
    lo, hi = R["kit"]["min_atividades"], R["kit"]["max_atividades"]
    if not lo <= len(ats) <= hi: E.append(f"{len(ats)} atividades; esperado {lo}–{hi}")
    ids = set(); n_mao = n_rec = n_jogo = 0
    lim = R["limites_por_etapa"].get(etapa, {})
    for a in ats:
        i = a.get("id", "?")
        if i in ids: E.append(f"{i}: id duplicado")
        ids.add(i)
        for k in ("titulo", "mecanica_principal", "conceitos", "eixo", "codigos_bncc", "objetivo_observavel", "evidencia", "decisao_computacional", "justificativa_bncc", "origem", "tempo_min", "materiais"):
            if not a.get(k): E.append(f"{i}: campo '{k}' ausente/vazio")
        if a.get("eixo") and a["eixo"] not in R["eixos"]: E.append(f"{i}: eixo '{a['eixo']}' inválido")
        for c in a.get("conceitos") or []:
            if c not in R["conceitos"]: E.append(f"{i}: conceito '{c}' fora do vocabulário")
        mp = a.get("mecanica_principal")
        if mp in R["mecanicas_proibidas_como_principal"]:
            E.append(f"{i}: mecânica principal '{mp}' é só cobrir/pintar/ligar — proibida; use uma mecânica que exija decisão (ver references/04)")
        elif mp and mp not in R["mecanicas"]: E.append(f"{i}: mecânica '{mp}' desconhecida")
        # BNCC
        for c in a.get("codigos_bncc") or []:
            cu = str(c).upper()
            if cu not in cods: E.append(f"{i}: código BNCC '{c}' NÃO existe em data/bncc-*.json (digitado de memória?)"); continue
            if cu.startswith("EM"): E.append(f"{i}: {c} é do Ensino Médio — fora do escopo do produto"); continue
            ay = anos_do_codigo(cu)
            if ay and anos and not (ay & anos): E.append(f"{i}: {c} é de ano(s) {sorted(ay)}, mas o kit é para {sorted(anos)}")
            if cu.startswith("EI") and etapa != "pre-escola": E.append(f"{i}: {c} é da Educação Infantil, kit é {etapa}")
            if cu.startswith("EF") and etapa == "pre-escola": E.append(f"{i}: {c} é do Ensino Fundamental, kit é pré-escola")
        # objetivo observável
        obj = (a.get("objetivo_observavel") or "").strip()
        if obj:
            low = obj.lower()
            prim = re.sub(r"^(ao final.*?,\s*|a criança |o aluno |o estudante |os alunos |as crianças )", "", low).split()
            v = prim[0] if prim else ""
            if not any(re.match(rf"\b{vb}", v) for vb in R["verbos_aceitos"]) :
                W.append(f"{i}: objetivo começa com '{v}' — use verbo observável ({', '.join(R['verbos_aceitos'][:8])}...)")
            for vp in R["verbos_proibidos"]:
                if re.search(rf"\b{vp}", low): E.append(f"{i}: objetivo usa verbo não observável '{vp}'")
        # mão na massa
        m = a.get("manipulativos") or {}
        mao = any(m.get(k) for k in ("recortar", "montar", "jogo", "corporal"))
        rec = bool(m.get("recortar") or m.get("montar"))
        n_mao += mao; n_rec += rec; n_jogo += bool(m.get("jogo"))
        if not mao: W.append(f"{i}: sem recorte/montagem/jogo/corpo — só lápis e papel; justifique ou redesenhe")
        if m.get("recortar"):
            if not a.get("versao_sem_recorte"): E.append(f"{i}: usa recorte mas não define 'versao_sem_recorte' (acessibilidade/motricidade)")
            pm = a.get("peca_min_mm")
            if pm is None: W.append(f"{i}: informe peca_min_mm (menor lado da peça recortável)")
            elif lim.get("peca_min_mm") and pm < lim["peca_min_mm"]: E.append(f"{i}: peça de {pm} mm < mínimo {lim['peca_min_mm']} mm para {etapa}")
        if a.get("usa_tela"): E.append(f"{i}: depende de tela — o kit é desplugado")
        if not a.get("nao_depende_so_de_cor"): W.append(f"{i}: confirme 'nao_depende_so_de_cor: true' (daltonismo / impressão P&B)")
        t = a.get("tempo_min")
        if isinstance(t, int) and not R["kit"]["tempo_min_por_atividade"][0] <= t <= R["kit"]["tempo_min_por_atividade"][1]:
            W.append(f"{i}: tempo {t} min fora de {R['kit']['tempo_min_por_atividade']}")
        g = a.get("grade")
        if g and lim.get("grade_max") and (g["linhas"] > lim["grade_max"][0] or g["colunas"] > lim["grade_max"][1]):
            E.append(f"{i}: grade {g['linhas']}x{g['colunas']} excede {lim['grade_max']} para {etapa}")
        if g and lim.get("comandos_max") and g.get("gabarito") is not None:
            usados = {c for c in g["gabarito"] if isinstance(c, str)}
            if len(usados) > lim["comandos_max"]: E.append(f"{i}: {len(usados)} comandos distintos > {lim['comandos_max']} para {etapa}")
    if ats:
        mm = R["manipulativos"]
        if n_mao / len(ats) < mm["min_mao_na_massa"]: E.append(f"só {n_mao}/{len(ats)} atividades com mão na massa (mín. {mm['min_mao_na_massa']:.0%})")
        if n_rec / len(ats) < mm["min_recorte_ou_montagem"]: E.append(f"só {n_rec}/{len(ats)} atividades com recorte/montagem (mín. {mm['min_recorte_ou_montagem']:.0%})")
        if n_jogo < mm["min_atividades_com_jogo"]: E.append("kit sem nenhuma atividade em formato de jogo")
    # planos
    for p in kit.get("planos") or []:
        pid = p.get("id", "?")
        for k in ("titulo", "atividade_ids", "duracao_min", "objetivos", "materiais", "preparacao", "roteiro", "perguntas_mediadoras", "adaptacoes", "avaliacao"):
            if not p.get(k): E.append(f"plano {pid}: campo '{k}' ausente/vazio")
        for x in p.get("atividade_ids") or []:
            if x not in ids: E.append(f"plano {pid}: atividade '{x}' não existe")
        soma = sum(int(s.get("min", 0)) for s in (p.get("roteiro") or []) if isinstance(s, dict))
        if p.get("duracao_min") and soma and abs(soma - int(p["duracao_min"])) > 5:
            E.append(f"plano {pid}: roteiro soma {soma} min, mas duracao_min={p['duracao_min']}")
    tm = {a.get("id"): a.get("tempo_min") for a in ats}
    for p in kit.get("planos") or []:
        dev = sum(int(x.get("min", 0)) for x in (p.get("roteiro") or []) if isinstance(x, dict) and x.get("etapa") == "desenvolvimento")
        need = sum(int(tm.get(i) or 0) for i in (p.get("atividade_ids") or []))
        if need and dev < 0.9 * need:
            E.append(f"plano {p.get('id')}: desenvolvimento dura {dev} min, mas as atividades declaram {need} min (tempo_min) — tempo irreal para a turma")
    if not kit.get("planos"): W.append("kit sem planos de aula (o produto promete atividades + planos)")
    # solver
    r = subprocess.run([sys.executable, "-I", str(Path(__file__).parent / "solver.py"), str(kitp)], capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    if r.returncode: E.append("solver.py reprovou atividades de grade (veja acima)")
    for w in W: print("  AVISO:", w)
    for e in E: print("  ERRO :", e)
    print(f"validar_kit: {len(ats)} atividades, {len(kit.get('planos') or [])} planos — {'REPROVADO' if E else 'APROVADO'} ({len(E)} erros, {len(W)} avisos)")
    sys.exit(1 if E else 0)


if __name__ == "__main__":
    main()
