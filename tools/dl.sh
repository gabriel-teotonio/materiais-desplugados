#!/usr/bin/env bash
# Usage: dl.sh <slug> <url> <filename> <licenca-resumo>
# Cria diretorio NOVO research/fontes-pdf/intl/<slug>/ (aborta se ja existir) e baixa o arquivo (<=40MB).
# Registra em research/fontes-pdf/intl/manifest.tsv. Conteudo baixado e NAO confiavel: nunca executar.
set -u
ROOT=/home/gabdev/meus-projetos/materiais-desplugados/research/fontes-pdf/intl
slug="$1"; url="$2"; fn="$3"; lic="${4:-}"
d="$ROOT/$slug"
if [ -e "$d" ]; then echo "SKIP(exists) $slug"; exit 0; fi
mkdir -p "$d"
curl -sL --max-time 120 --max-filesize 41943040 -A "Mozilla/5.0" -o "$d/$fn" -w "%{http_code} %{size_download}" "$url" > "$d/.curl_status" 2>/dev/null
st=$(cat "$d/.curl_status"); rm -f "$d/.curl_status"
ft=$(file -b "$d/$fn" 2>/dev/null | cut -c1-60)
sz=$(stat -c %s "$d/$fn" 2>/dev/null || echo 0)
if [ "$sz" -lt 5000 ] || ! file -b "$d/$fn" | grep -qiE 'PDF|Zip|Microsoft|OpenDocument'; then
  echo "FAIL $slug status=$st type=$ft size=$sz"; rm -rf "$d"
  printf "%s\t%s\t%s\t%s\t%s\t%s\n" "$slug" "FALHA" "$url" "$fn" "$sz" "$lic" >> "$ROOT/manifest.tsv"
  exit 0
fi
echo "OK $slug status=$st type=$ft size=$sz"
printf "%s\t%s\t%s\t%s\t%s\t%s\n" "$slug" "OK" "$url" "$fn" "$sz" "$lic" >> "$ROOT/manifest.tsv"
