#!/bin/bash
# Monta o upsell (colorido + P&B). Só gera o PDF se a validação de margens passar.
set -e
D=$(cd "$(dirname "$0")" && pwd); U=$D/up; OUT=/home/user/missao-blocos
python3 $U/gerar_leitura.py $U/leitura.html
BW=1 python3 $U/gerar_leitura.py $U/leitura_bw.html
node $D/validar.js $U/leitura.html || { echo "ERRO: corrija as margens antes de gerar o PDF"; exit 1; }
node $D/validar.js $U/leitura_bw.html || { echo "ERRO (P&B): corrija as margens antes de gerar o PDF"; exit 1; }
node $D/render.js $U/leitura.html $U/leitura.pdf $U
node $D/render.js $U/leitura_bw.html $U/leitura_bw.pdf $U/bwshots
cp $U/leitura.pdf "$OUT/Missao Blocos - Leitura e Escrita (upsell).pdf"
cp $U/leitura_bw.pdf "$OUT/Missao Blocos - Leitura e Escrita (upsell) - preto e branco.pdf"
echo "PDFs gerados e validados."
