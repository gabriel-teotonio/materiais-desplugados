#!/usr/bin/env python3
"""Simula deuteranopia/protanopia/tritanopia e calcula contraste WCAG para a paleta de base.css.
Uso: python3 -I teste_daltonismo.py [caminho/base.css]   (lê as variáveis --c-*, --tinta; não edita nada)
Simulação: Machado et al. 2009 (severidade 1.0) aplicada em RGB linear. Distância: delta E CIE76 em Lab."""
import re, sys, itertools, math
css = open(sys.argv[1] if len(sys.argv) > 1 else
           "/home/gabdev/meus-projetos/materiais-desplugados/.claude/skills/material-desplugado/templates/base.css").read()
cores = {k: v for k, v in re.findall(r"--([\w-]+):\s*(#[0-9A-Fa-f]{6})", css)}
M = {
 "protanopia":  [[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
 "deuteranopia":[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
 "tritanopia":  [[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]]}
def h2rgb(h): return [int(h[i:i+2],16)/255 for i in (1,3,5)]
def lin(c): return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def unlin(c): c=min(1,max(0,c)); return 12.92*c if c<=0.0031308 else 1.055*c**(1/2.4)-0.055
def sim(h, m):
    l=[lin(x) for x in h2rgb(h)]
    return [unlin(sum(m[i][j]*l[j] for j in range(3))) for i in range(3)]
def lum(rgb): r,g,b=[lin(x) for x in rgb]; return .2126*r+.7152*g+.0722*b
def cr(a,b):
    la,lb=lum(a),lum(b); 
    if la<lb: la,lb=lb,la
    return (la+.05)/(lb+.05)
def lab(rgb):
    r,g,b=[lin(x) for x in rgb]
    X=(.4124*r+.3576*g+.1805*b)/.95047; Y=.2126*r+.7152*g+.0722*b; Z=(.0193*r+.1192*g+.9505*b)/1.08883
    f=lambda t: t**(1/3) if t>.008856 else 7.787*t+16/116
    return (116*f(Y)-16,500*(f(X)-f(Y)),200*(f(Y)-f(Z)))
def dE(a,b): return math.dist(lab(a),lab(b))
cmd=[k for k in cores if re.fullmatch(r"c-\w+",k)]
print("Cores:",{k:cores[k] for k in cmd+["tinta","suave","corte","grade"] if k in cores})
print("\n== Contraste WCAG (>=4.5 texto normal, >=3 gráfico/texto grande) ==")
for k in cmd+["suave","corte","grade"]:
    if k in cores:
        print(f"{k:10s} {cores[k]} sobre branco {cr(h2rgb(cores[k]),[1,1,1]):5.2f}   sobre tinta {cr(h2rgb(cores[k]),h2rgb(cores['tinta'])):5.2f}")
print("tinta sobre branco", round(cr(h2rgb(cores['tinta']),[1,1,1]),2))
for k in [c for c in cores if c.endswith("-t")]:
    print(f"tinta sobre {k:10s}{cores[k]}: {cr(h2rgb(cores['tinta']),h2rgb(cores[k])):5.2f}  | fundo {k} vs branco {cr(h2rgb(cores[k]),[1,1,1]):4.2f}")
print("\n== Pares de comando indistinguíveis (delta E < 20 sob simulação; normal visão para referência) ==")
for nome,m in [("normal",None)]+list(M.items()):
    bad=[]
    for a,b in itertools.combinations(cmd,2):
        A,B=(h2rgb(cores[a]),h2rgb(cores[b])) if m is None else (sim(cores[a],m),sim(cores[b],m))
        d=dE(A,B)
        if d<20: bad.append(f"{a[2:]}/{b[2:]}={d:.0f}")
    print(f"{nome:13s}", ", ".join(bad) or "nenhum")
print("\n== Pares fundo -t (tinta clara) vs. cor cheia, delta E mínimo por simulação ==")
for nome,m in M.items():
    print(nome, {c[2:]: round(dE(sim(cores[c],m),sim(cores[c+'-t'],m))) for c in cmd if c+'-t' in cores})
