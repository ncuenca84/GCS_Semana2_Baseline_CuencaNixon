#!/usr/bin/env bash
# ---------------------------------------------------------------------
# crear_baseline.sh — Crea y publica la línea base (Baseline v1.0)
# ---------------------------------------------------------------------
# Una línea base es "lo aprobado y congelado", no "lo último que tengo".
# Este script marca el estado actual con un tag anotado y lo publica.
# ---------------------------------------------------------------------
set -euo pipefail

TAG="v1.0"
MENSAJE="Baseline v1.0: SRS+SDD approved + minimal build"

echo ">> Verificando historial de commits..."
git log --oneline -n 10

echo ">> Creando tag anotado ${TAG}..."
git tag -a "${TAG}" -m "${MENSAJE}"

echo ">> Publicando tag en el remoto..."
git push origin "${TAG}"

echo ">> Línea base ${TAG} creada y publicada correctamente."
echo "   Ahora crea el Release ${TAG} en GitHub a partir de este tag."
