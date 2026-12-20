#!/usr/bin/env python3
"""sync_codex_agents.py — gera .codex/agents/*.toml (Codex) a partir de .claude/agents/*.md (fonte única da verdade).

  python3 -I sync_codex_agents.py            # (re)gera
  python3 -I sync_codex_agents.py --check    # exit 1 se os .toml estiverem desatualizados (usado no selftest)
Codex exige name, description, developer_instructions. Não existe 'tools' por agente: os revisores somente-leitura
dependem da instrução ("NÃO edite arquivos"); permissões vêm do agente pai. Nomes em snake_case.
"""
import re, sys, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC, DST = ROOT / ".claude" / "agents", ROOT / ".codex" / "agents"

PREAMBULO = """[Compatibilidade Codex] Este agente foi escrito para Claude Code. No Codex: use o shell para ler/pesquisar (cat, rg, sed, python3 -I) e apply_patch para editar; \
"WebSearch/WebFetch/Read/Write/Edit/Glob/Grep" significam as ferramentas equivalentes de pesquisa web, leitura e edição de arquivos. \
Caminhos relativos à raiz do repositório; a skill está em .agents/skills/material-desplugado/ (symlink para .claude/skills/material-desplugado/). \
Agentes marcados como "somente leitura" NÃO podem editar arquivos (o Codex não impõe isso: obedeça). Leia AGENTS.md na raiz.

"""


def parse(md: Path):
    t = md.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    fm = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
    return fm["name"], fm["description"].strip(), m.group(2).strip()


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(md: Path) -> tuple[str, str]:
    name, desc, body = parse(md)
    cname = name.replace("-", "_")
    instr = (PREAMBULO + body).replace("'''", "'' '")
    ro = "revisor" in name or "testador" in name
    extra = "\nIMPORTANTE: agente SOMENTE LEITURA — não crie nem edite arquivos do produto" + (" (o testador pode gravar apenas o relatório indicado pelo orquestrador em produtos/<slug>/revisoes/)." if "testador" in name else " (grave apenas o relatório em produtos/<slug>/revisoes/ se o orquestrador pedir).") if ro else ""
    out = (f"# GERADO por .claude/skills/material-desplugado/scripts/sync_codex_agents.py a partir de .claude/agents/{md.name}. Não edite aqui.\n"
           f"name = {toml_str(cname)}\ndescription = {toml_str(desc)}\n"
           f"developer_instructions = '''\n{instr}{extra}\n'''\n")
    return cname, out


def main():
    check = "--check" in sys.argv
    DST.mkdir(parents=True, exist_ok=True)
    bad = []
    for md in sorted(SRC.glob("*.md")):
        cname, out = render(md)
        f = DST / f"{cname}.toml"
        tomllib.loads(out)  # valida sintaxe
        if check:
            if not f.exists() or f.read_text(encoding="utf-8") != out: bad.append(f.name)
        else:
            f.write_text(out, encoding="utf-8"); print("ok", f.relative_to(ROOT))
    if check:
        print("codex agents:", "DESATUALIZADOS " + ", ".join(bad) if bad else "em sincronia"); sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
