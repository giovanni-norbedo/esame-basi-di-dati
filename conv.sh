#!/bin/bash

if [ -z "$1" ]; then
    echo "Usage: $0 <filename.md>"
    exit 1
fi

BASENAME=$(basename "$1" .md)

MD_FILE="$1"
OUT_PDF="${BASENAME}.pdf"
WATERMARK_TEX="watermark.tex"

pandoc "$MD_FILE" -o "$OUT_PDF" -H "$WATERMARK_TEX" \
    -V geometry:a4paper -V geometry:margin=2.7cm --verbose

firefox "$OUT_PDF"
