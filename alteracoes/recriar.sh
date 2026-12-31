#!/usr/bin/env bash
# Recria as Rodadas 10 e 11 a partir da Rodada 7 e compara com os arquivos salvos.
set -euo pipefail
raiz="$(cd "$(dirname "$0")/.." && pwd)"; t="$(mktemp -d)"; trap 'rm -rf "$t"' EXIT
cp -r "$raiz/alteracoes/r10" "$raiz/alteracoes/r11" "$t/"
cd "$t/r10"; cp "$raiz/versoes/rodada-7.html" base.html
python3 p.py;  cp index.html sem-motion.html   # pontos da semana, mapa do ano, laranja
python3 p2.py; cp index.html sem-glow.html     # movimento
python3 p3.py; cp index.html sem-som.html      # brilho
python3 p4.py; cp index.html sem-ondas.html    # ondas na aba Sons
python3 wv.py                                  # ondas diferentes no som e no desenho
cmp index.html "$raiz/versoes/rodada-10.html" && echo "Rodada 10: igual"
cd ../r11
python3 p5.py                                  # Home em 3 passos
sed -i.bak 's/Sharp Mode · Rodada 10/Sharp Mode · Rodada 11/' index.html; cp index.html sem-aud.html
python3 p6.py                                  # correções da auditoria
cmp index.html "$raiz/app/index.html" && echo "Rodada 11: igual"
