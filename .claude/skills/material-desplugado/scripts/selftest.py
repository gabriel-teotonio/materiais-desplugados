#!/usr/bin/env python3
"""selftest.py — testa os TESTADORES: o kit exemplo deve passar; cada mutação com defeito deve ser reprovada
com a mensagem esperada; QA de PDF deve pegar margem/páginas/texto proibido; lookup BNCC deve recusar código falso.
  python3 -I selftest.py        (exit 0 = todos os testes passaram)
"""
import copy, subprocess, sys, tempfile
from pathlib import Path
import yaml

SK = Path(__file__).resolve().parent.parent
PY = [sys.executable, "-I"]
base = yaml.safe_load((SK / "templates" / "kit.exemplo.yaml").read_text(encoding="utf-8"))
falhas = []


def run(*args, **kw):
    return subprocess.run([*PY, *map(str, args)], capture_output=True, text=True, **kw)


def checa(nome, ok, detalhe=""):
    print(("  ✔ " if ok else "  ✘ ") + nome + ("" if ok else f"   <- {detalhe}"))
    if not ok: falhas.append(nome)


def kit_tmp(d):
    f = tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False, encoding="utf-8")
    yaml.safe_dump(d, f, allow_unicode=True, sort_keys=False); f.close(); return f.name


def mut(fn):
    d = copy.deepcopy(base); fn(d); return d


A = lambda d, i=0: d["atividades"][i]
MUTACOES = [
    ("código BNCC inexistente", lambda d: A(d).update(codigos_bncc=["EF01CO99"]), "NÃO existe"),
    ("código de outro ano (EF03 em kit de 1º ano)", lambda d: A(d).update(codigos_bncc=["EF03CO02"]), "kit é para"),
    ("código do Ensino Médio", lambda d: A(d).update(codigos_bncc=["EM13CO01"]), "Ensino Médio"),
    ("código da Educação Infantil em kit do fundamental", lambda d: A(d).update(codigos_bncc=["EI03CO01"]), "Educação Infantil"),
    ("mecânica só de colorir", lambda d: A(d).update(mecanica_principal="colorir_desenho"), "proibida"),
    ("objetivo com verbo 'entender'", lambda d: A(d).update(objetivo_observavel="Entender o que é um algoritmo."), "não observável"),
    ("sem evidência", lambda d: A(d).pop("evidencia"), "evidencia"),
    ("sem decisão computacional", lambda d: A(d).pop("decisao_computacional"), "decisao_computacional"),
    ("depende de tela", lambda d: A(d).update(usa_tela=True), "tela"),
    ("recorte sem versão alternativa", lambda d: A(d).pop("versao_sem_recorte"), "versao_sem_recorte"),
    ("peça menor que o mínimo da etapa", lambda d: A(d).update(peca_min_mm=10), "mínimo"),
    ("kit sem mão na massa", lambda d: [x.update(manipulativos={}) for x in d["atividades"]], "mão na massa"),
    ("grade sem solução", lambda d: A(d, 1)["grade"].update(obstaculos=[[2, 0], [2, 1], [2, 2], [2, 3]]), "SEM SOLUÇÃO"),
    ("gabarito que bate em pedra", lambda d: A(d, 1)["grade"].update(gabarito=["cima", "cima", "direita", "cima", "direita", "direita"]), "gabarito falha"),
    ("cartas insuficientes para o gabarito", lambda d: A(d, 1)["grade"].update(pecas={"cima": 1, "direita": 3}), "faltam cartas"),
    ("bug de depuração que não é bug", lambda d: A(d, 2)["grade"]["depuracao"].update(com_erro=["cima", "cima", "direita", "direita"]), "não há bug"),
    ("n_erros diferente da realidade", lambda d: A(d, 2)["grade"]["depuracao"].update(n_erros=2), "n_erros"),
    ("plano com tempo que não fecha", lambda d: d["planos"][0].update(duracao_min=90), "roteiro soma"),
    ("desenvolvimento menor que o tempo das atividades", lambda d: d["planos"][0]["roteiro"][1].update(min=3), "tempo irreal"),
    ("plano apontando atividade inexistente", lambda d: d["planos"][0].update(atividade_ids=["A99"]), "não existe"),
    ("grade maior que o limite da etapa", lambda d: A(d, 1)["grade"].update(linhas=9, colunas=9), "excede"),
]

print("== validar_kit: base deve APROVAR")
r = run(SK / "scripts" / "validar_kit.py", SK / "templates" / "kit.exemplo.yaml")
checa("kit exemplo aprovado", r.returncode == 0, r.stdout[-400:])
print("== validar_kit: mutações devem REPROVAR com a mensagem certa")
for nome, fn, esperado in MUTACOES:
    r = run(SK / "scripts" / "validar_kit.py", kit_tmp(mut(fn)))
    checa(f"reprova: {nome}", r.returncode == 1 and esperado.lower() in r.stdout.lower(), (r.stdout[-300:] or r.stderr[-300:]))

print("== solver: atividades de decisão (semáforos)")
sys.path.insert(0, str(SK / "scripts"))
import solver as _sv
ok = {"estados": ["verde", "verde", "vermelho", "verde"], "casa_final": 3, "casas": 7, "pecas": {"anda": 4, "para": 2}}
checa("semáforos: gabarito correto aprova", not _sv.verificar_semaforos(ok, "T")[0])
checa("semáforos: casa final errada reprova", any("casa_final" in e for e in _sv.verificar_semaforos({**ok, "casa_final": 2}, "T")[0]))
checa("semáforos: faltam cartas reprova", any("precisa de" in e for e in _sv.verificar_semaforos({**ok, "pecas": {"anda": 2, "para": 2}}, "T")[0]))
checa("semáforos: todos iguais reprova", any("não há decisão" in e for e in _sv.verificar_semaforos({**ok, "estados": ["verde"] * 3, "casa_final": 3}, "T")[0]))
checa("semáforos: trilha curta demais reprova", any("trilha tem" in e for e in _sv.verificar_semaforos({**ok, "casas": 3}, "T")[0]))
print("== bncc_lookup")
r = run(SK / "scripts" / "bncc_lookup.py", "--codigo", "EI03CO03"); checa("acha EI03CO03", r.returncode == 0 and "objetos (des)plugados" in r.stdout)
r = run(SK / "scripts" / "bncc_lookup.py", "--codigo", "EF01CO99"); checa("recusa código falso", r.returncode == 2)
r = run(SK / "scripts" / "bncc_lookup.py", "--ano", "4", "--json"); checa("EF15 aparece no 4º ano e EM não", "EF15CO02" in r.stdout and "EM13" not in r.stdout)

print("== build_pdf + qa_pdf")
T = Path(tempfile.mkdtemp(prefix="selftest_"))
def pagina(corpo): return f'<!doctype html><meta charset="utf-8"><style>{{{{ css }}}}</style><body class="{{{{ pb_class }}}}">{corpo}</body>'
casos = {
    "bom": (pagina('<section class="page"><div class="cab"><div class="num">1</div><h1>Teste</h1></div><p class="instr">Texto normal.</p></section>'), 1, 0),
    "estoura_margem": (pagina('<section class="page"><div style="position:absolute;left:0;top:40mm;width:210mm;height:20mm;background:#3F73DC"></div></section>'), 1, 1),
    "lorem": (pagina('<section class="page"><p class="instr">Lorem ipsum dolor sit amet</p></section>'), 1, 1),
    "paginas_a_mais": (pagina('<section class="page"><p class="instr">a</p></section><section class="page"><p class="instr">b</p></section>'), 1, 1),
    "var_nao_resolvida": (pagina('<section class="page"><p class="instr">valor: {{ "{{" }} x {{ "}}" }}</p></section>'), 1, 1),
}
for nome, (html, paginas, esperado_rc) in casos.items():
    src = T / f"{nome}.html.j2"; src.write_text(html, encoding="utf-8")
    r = run(SK / "scripts" / "build_pdf.py", src, "--out", T / f"{nome}.pdf", "--qa", "--paginas", paginas)
    checa(f"QA {'aprova' if esperado_rc == 0 else 'reprova'}: {nome}", (r.returncode != 0) == bool(esperado_rc), r.stdout[-300:] + r.stderr[-200:])

print("== Codex: agentes e skill")
r = run(SK / "scripts" / "sync_codex_agents.py", "--check"); checa("agentes .codex/agents em sincronia com .claude/agents", r.returncode == 0, r.stdout[-200:] + r.stderr[-200:])
_root = SK.parents[2]
checa("symlink .agents/skills/material-desplugado aponta para a skill", (_root / ".agents/skills/material-desplugado/SKILL.md").exists())
checa("AGENTS.md existe", (_root / "AGENTS.md").exists())
print("== kitlib: todos os ícones e comandos renderizam")
sys.path.insert(0, str(SK / "scripts"))
import kitlib as k
try:
    for n in k.ICONES: k.icone(n)
    for n in k.COMANDOS_COR: k.comando(n)
    for t in ("h", "v", "ne", "nw", "se", "sw", "cruz"): k.trilha_peca(t)
    k.grade(4, 4, robo=(0, 0, "E"), meta=(3, 3), obstaculos=[(1, 1)], rotulos=True, caminho=[(0, 0), (0, 1)])
    checa("kitlib", True)
except Exception as e:
    checa("kitlib", False, repr(e))

print(f"\nselftest: {'TODOS OS TESTES PASSARAM' if not falhas else str(len(falhas)) + ' FALHA(S): ' + '; '.join(falhas)}")
sys.exit(1 if falhas else 0)
