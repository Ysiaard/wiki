#!/bin/bash
# Double-clique sur ce fichier pour voir le wiki en local : http://127.0.0.1:8000
cd "$(dirname "$0")"
( sleep 2; open http://127.0.0.1:8000 ) &
.venv/bin/mkdocs serve
