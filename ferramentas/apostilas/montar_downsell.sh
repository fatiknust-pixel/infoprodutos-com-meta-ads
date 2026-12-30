#!/bin/bash
# Monta o downsell (Edição Essencial, colorido + P&B). Só gera o PDF se a validação passar.
set -e
D=$(cd "$(dirname "$0")" && pwd); U=$D/up; OUT=/home/user/missao-blocos
cp $U/gabarito.json $U/.gab_bak 2>/dev/null || true
DOWN=1 python3 $U/gerar_leitura.py $U/down.html
DOWN=1 BW=1 python3 $U/gerar_leitura.py $U/down_bw.html
cp $U/gabarito.json $U/gabarito_down.json; cp $U/.gab_bak $U/gabarito.json 2>/dev/null || true
node $D/validar.js $U/down.html || { echo "ERRO: corrija as margens"; exit 1; }
node $D/validar.js $U/down_bw.html || { echo "ERRO (P&B): corrija as margens"; exit 1; }
mkdir -p $U/downshots $U/downbw
node $D/render.js $U/down.html $U/down.pdf $U/downshots
node $D/render.js $U/down_bw.html $U/down_bw.pdf $U/downbw
cp $U/down.pdf "$OUT/Missao Blocos - Leitura e Escrita Essencial (downsell).pdf"
cp $U/down_bw.pdf "$OUT/Missao Blocos - Leitura e Escrita Essencial (downsell) - preto e branco.pdf"
echo "Downsell gerado e validado."
