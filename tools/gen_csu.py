#!/usr/bin/env python3
"""Le o formulario de cada printable do csunplugged.org (CC BY-SA 4.0) e monta a URL /generate com valores padrao.
Imprime 'slug<TAB>url' para ser consumido por tools/dl.sh. Conteudo da web e nao confiavel: so le atributos do form."""
import re, subprocess, sys, html, urllib.parse
for r in sys.argv[1:]:
    u = "https://www.csunplugged.org/en/resources/%s/" % r
    t = subprocess.run(["curl","-sL","--max-time","60","-A","Mozilla/5.0",u],capture_output=True).stdout.decode("utf8","replace")
    m = re.search(r'<form[^>]*id="resource-generation-form".*?</form>', t, re.S)
    if not m: print("#nofrm", r); continue
    f = m.group(0)
    q = {}
    for inp in re.findall(r'<input[^>]*>', f):
        name = re.search(r'name="([^"]+)"', inp); typ = re.search(r'type="([^"]+)"', inp); val = re.search(r'value="([^"]*)"', inp)
        if not name or not typ: continue
        n = name.group(1)
        if typ.group(1) == "radio":
            if "checked" in inp: q[n] = html.unescape(val.group(1)) if val else "on"
        elif typ.group(1) == "checkbox":
            if "checked" in inp: q[n] = html.unescape(val.group(1)) if val else "on"
        elif typ.group(1) in ("text","number","hidden") and n != "csrfmiddlewaretoken":
            q[n] = html.unescape(val.group(1)) if val else ""
    for sel in re.findall(r'<select.*?</select>', f, re.S):
        n = re.search(r'name="([^"]+)"', sel).group(1)
        opt = re.search(r'<option[^>]*selected[^>]*value="([^"]*)"|<option[^>]*value="([^"]*)"[^>]*selected', sel)
        if opt: q[n] = opt.group(1) or opt.group(2)
        else:
            o = re.search(r'<option[^>]*value="([^"]*)"', sel)
            if o: q[n] = o.group(1)
    print("%s\t%s?%s" % (r, "https://www.csunplugged.org/en/resources/%s/generate" % r, urllib.parse.urlencode(q)))
