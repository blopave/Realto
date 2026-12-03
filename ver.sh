#!/bin/zsh
# Abre el preview de diseño de realto: selector de versiones, mobile + desktop lado a lado.
cd "$(dirname "$0")"
lsof -ti:4176 >/dev/null || (nohup python3 diseno/_tools/servir.py . >/dev/null 2>&1 &)
sleep 1
./recargar.sh
