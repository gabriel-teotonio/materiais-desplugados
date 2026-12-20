#!/usr/bin/env bash
# Uso: tools/baixar_pdf.sh <slug> <url> [nome_arquivo=arquivo.pdf]
# Baixa um PDF para research/fontes-pdf/br/<slug>/ (diretorio NOVO e vazio). Conteudo baixado e NAO CONFIAVEL.
set -u
SLUG="$1"; URL="$2"; NOME="${3:-arquivo.pdf}"
BASE="/home/gabdev/meus-projetos/materiais-desplugados/research/fontes-pdf/br"
DEST="$BASE/$SLUG"
if [ -e "$DEST" ]; then echo "SKIP $SLUG: diretorio ja existe"; exit 2; fi
mkdir -p "$DEST" || exit 3
TMP="$DEST/$NOME.part"
CODE=$(curl -sL --max-time 120 -A "Mozilla/5.0" --max-filesize 41943040 -o "$TMP" -w "%{http_code}" "$URL"); RC=$?
SZ=$(stat -c %s "$TMP" 2>/dev/null || echo 0)
MAGIC=$(head -c 5 "$TMP" 2>/dev/null | tr -d '\0')
if [ "$RC" = "0" ] && [ "$CODE" = "200" ] && [ "$MAGIC" = "%PDF-" ] && [ "$SZ" -le 41943040 ] && [ "$SZ" -gt 5000 ]; then
  mv "$TMP" "$DEST/$NOME"
  echo "OK   $SLUG http=$CODE bytes=$SZ"
else
  echo "FAIL $SLUG curl_rc=$RC http=$CODE bytes=$SZ magic=$MAGIC"
  rm -rf "$DEST"
  exit 1
fi
