# GCS Semana 2 — Baseline (Sistema de Turnos)

**Autor:** Nixon Cuena
**Asignatura:** Gestión de la Configuración del Software (GCS)
**Actividad:** Semana 2 — Repositorio como depósito de elementos de configuración + Línea Base (Baseline v1.0)

---

## 1. Objetivo del proyecto

Implementar un repositorio que funcione como **depósito de elementos de configuración** y
establecer una **línea base (Baseline v1.0)** reproducible, auditable y con trazabilidad,
aplicando buenas prácticas de versionado (Git), estructura ordenada, evidencias y un
control mínimo de cambios.

El "producto" de ejemplo es un **Sistema de Turnos** minimalista (línea de comandos): permite
registrar clientes en una cola y llamar al siguiente turno. Lo importante no es el tamaño del
código, sino cómo se gestiona su configuración y cómo se congela una versión aprobada.

## 2. Estructura del repositorio

```
.
├── docs/
│   ├── SRS/
│   │   └── SRS_v1.md          # Especificación de requisitos (funcionales + no funcionales)
│   └── SDD/
│       └── SDD_v1.md          # Diseño (componentes, arquitectura, decisiones técnicas)
├── src/
│   └── turnos.py              # Implementación mínima del Sistema de Turnos
├── tests/
│   └── test_turnos.py         # Pruebas básicas (placeholder funcional)
├── config/
│   └── config.example         # Ejemplo de configuración controlada (NO usar valores reales)
├── scripts/
│   └── crear_baseline.sh      # Script de apoyo para crear la línea base (tag v1.0)
├── CHANGELOG.md               # Bitácora de cambios versionados
└── README.md                  # Este archivo
```

## 3. Cómo ejecutar (opcional)

Requiere **Python 3.8+** (no usa dependencias externas).

```bash
# Ejecutar el Sistema de Turnos con datos de demostración
python3 src/turnos.py

# Ejecutar las pruebas básicas
python3 -m unittest discover -s tests -v
```

Configuración: copia el ejemplo y ajusta tus valores locales (el archivo real se ignora por Git):

```bash
cp config/config.example config/config.local
```

## 4. Cómo crear la línea base (Baseline v1.0)

Una línea base **no es "lo último que tengo", es "lo aprobado y congelado"**. Se marca con un
tag anotado que permite reconstruir la versión exacta en cualquier momento.

```bash
# 1) Verifica que SRS_v1, SDD_v1 y el código mínimo estén listos y commiteados
git log --oneline

# 2) Crea el tag anotado de la línea base
git tag -a v1.0 -m "Baseline v1.0: SRS+SDD approved + minimal build"

# 3) Publica el tag en el remoto
git push origin v1.0
```

También puedes usar el script incluido:

```bash
bash scripts/crear_baseline.sh
```

Luego, en GitHub, se crea el **Release v1.0** a partir del tag (ver descripción sugerida en
`CHANGELOG.md`).

## 5. Trazabilidad

- Historial de commits con mensajes convencionales (`chore:`, `docs:`, `feat:`, `test:`).
- Tag `v1.0` = punto congelado y reproducible de la línea base.
- Cambios posteriores a la baseline se realizan en ramas (`change/REQ-XXX`) y se integran por
  merge/Pull Request, dejando evidencia de que ocurren **después** de la línea base.
