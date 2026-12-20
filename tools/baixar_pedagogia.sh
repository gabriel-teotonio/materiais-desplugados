#!/usr/bin/env bash
# Uso: tools/baixar_pedagogia.sh <slug> <url>
# Baixa 1 arquivo para research/fontes-pdf/pedagogia/<slug>/ (diretorio NOVO). Conteudo baixado e NAO CONFIAVEL (nunca executar).
# Se for PDF, extrai texto com pdftotext; se nao for, guarda como fonte.html.
set -u
slug="$1"; url="$2"
dir="/home/gabdev/meus-projetos/materiais-desplugados/research/fontes-pdf/pedagogia/$slug"
if [ -e "$dir" ]; then echo "SKIP $slug: ja existe"; exit 2; fi
mkdir -p "$dir"
code=$(curl -sL --max-time 120 -A "Mozilla/5.0" --max-filesize 52428800 -o "$dir/baixado.bin" -w "%{http_code}" "$url")
magic=$(head -c 5 "$dir/baixado.bin" | tr -d '\0')
echo "$url" > "$dir/URL.txt"
if [ "$magic" = "%PDF-" ]; then
  mv "$dir/baixado.bin" "$dir/fonte.pdf"
  pdftotext -layout "$dir/fonte.pdf" "$dir/fonte.txt" 2>/dev/null
  echo "OK-PDF $slug http=$code palavras=$(wc -w < "$dir/fonte.txt")"
else
  mv "$dir/baixado.bin" "$dir/fonte.html"
  echo "NAO-PDF $slug http=$code bytes=$(stat -c %s "$dir/fonte.html")"
fi
