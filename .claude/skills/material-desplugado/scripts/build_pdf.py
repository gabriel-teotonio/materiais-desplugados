#!/usr/bin/env python3
"""build_pdf.py — renderiza um template Jinja/HTML em PDF A4 (Chrome headless) + prévias PNG + QA.

Uso:
  python3 -I build_pdf.py <fonte.html|.j2> --out dist/kit.pdf [--pb] [--png] [--qa] [--paginas N] [--var chave=valor ...]
O template enxerga: as funções de kitlib (grade, comando, carta_comando, folha_cartas, ...), `css` (base.css já
renderizado — use <style>{{ css }}</style>), `skill_dir`, `pb` (modo econômico) e as --var.
Inclui partials de templates/ ({% include 'cabecalho.html' %}). Em --pb adiciona class="pb" ao <body> via `pb_class`.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import jinja2  # noqa: E402
import kitlib  # noqa: E402


def renderizar(src: Path, pb: bool, extras: dict) -> str:
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader([str(src.parent), str(SKILL / "templates")]),
        autoescape=jinja2.select_autoescape(["html", "j2"]), undefined=jinja2.StrictUndefined,
    )
    env.globals.update(kitlib.FUNCOES)
    # kit.yaml (fonte única da verdade) e consulta BNCC disponíveis nos templates
    import json, yaml
    for cand in (src.parent / "kit.yaml", src.parent.parent / "kit.yaml"):
        if cand.exists():
            extras = {"kit": yaml.safe_load(cand.read_text(encoding="utf-8")), **extras}; break
    _bn = {}
    for f in (SKILL / "data").glob("bncc-*.json"):
        for it in json.loads(f.read_text(encoding="utf-8")): _bn[it["codigo"].upper()] = it
    env.globals["bncc"] = lambda c: _bn[c.upper()]
    fonts = (SKILL / "assets" / "fonts").as_uri()
    css = env.from_string((SKILL / "templates" / "base.css").read_text()).render(fonts=fonts)
    ctx = dict(css=jinja2.utils.markupsafe.Markup(css), skill_dir=str(SKILL), pb=pb, pb_class="pb" if pb else "", **extras)
    return env.get_template(src.name).render(**ctx)


def chrome() -> str:
    for c in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        p = shutil.which(c)
        if p:
            return p
    sys.exit("Chrome/Chromium não encontrado")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("--out", required=True)
    ap.add_argument("--pb", action="store_true", help="modo econômico (preto e branco)")
    ap.add_argument("--png", action="store_true", help="gera prévias PNG em <out>_previa/")
    ap.add_argument("--qa", action="store_true", help="roda qa_pdf.py ao final")
    ap.add_argument("--paginas", type=int, help="nº de páginas esperado (QA)")
    ap.add_argument("--var", action="append", default=[], help="chave=valor para o template")
    a = ap.parse_args()
    src, out = Path(a.src).resolve(), Path(a.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    extras = dict(v.split("=", 1) for v in a.var)
    html = renderizar(src, a.pb, extras)
    tmp = Path(tempfile.mkdtemp(prefix="kit_"))
    h = tmp / "kit.html"; h.write_text(html, encoding="utf-8")
    cmd = [chrome(), "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
           "--allow-file-access-from-files", "--virtual-time-budget=15000", f"--print-to-pdf={out}", h.as_uri()]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not out.exists():
        sys.exit(f"Falha ao gerar PDF:\n{r.stderr[-800:]}")
    (out.with_suffix(".html")).write_text(html, encoding="utf-8")
    print(f"PDF: {out} ({out.stat().st_size/1024:.0f} KB)")
    if a.png:
        d = out.parent / (out.stem + "_previa"); shutil.rmtree(d, ignore_errors=True); d.mkdir()
        subprocess.run(["pdftoppm", "-r", "80", "-png", str(out), str(d / "p")], check=True)
        print(f"Prévias: {d}/p-*.png")
    shutil.rmtree(tmp, ignore_errors=True)
    if a.qa:
        q = [sys.executable, "-I", str(Path(__file__).parent / "qa_pdf.py"), str(out)]
        if a.paginas: q += ["--paginas", str(a.paginas)]
        if a.pb: q += ["--modo", "pb"]
        sys.exit(subprocess.run(q).returncode)


if __name__ == "__main__":
    main()
