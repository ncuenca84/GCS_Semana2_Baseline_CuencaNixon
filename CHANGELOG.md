# CHANGELOG

Todos los cambios relevantes de este proyecto se documentan aquí.
El formato sigue una versión simplificada de [Keep a Changelog](https://keepachangelog.com/)
y el versionado sigue [SemVer](https://semver.org/lang/es/).

---

## [1.0] - 2026-07-28 — Baseline v1.0

### Línea base congelada y aprobada

**Incluye:**
- `docs/SRS/SRS_v1.md`: 6 requisitos (4 funcionales + 2 no funcionales).
- `docs/SDD/SDD_v1.md`: arquitectura en capas, componentes y decisiones técnicas.
- `src/turnos.py`: implementación mínima del Sistema de Turnos (cola FIFO).
- `tests/test_turnos.py`: pruebas básicas de REQ-001..REQ-004.
- `config/config.example`: plantilla de configuración controlada (sin valores reales).
- `scripts/crear_baseline.sh`: apoyo para crear la línea base.

**Aprobado:** SRS v1, SDD v1 y build mínimo verificado con pruebas.
**Pendiente (fuera de la baseline):** persistencia, interfaz gráfica, turnos preferenciales.

**Cómo verificar la integridad:**
- `git tag` muestra `v1.0`.
- `git checkout v1.0` reconstruye exactamente esta versión.
- `python3 -m unittest discover -s tests -v` pasa las 4 pruebas.

---

## [No liberado]

### Añadido
- REQ-007 (cambio controlado posterior a la baseline, en rama `change/REQ-007`).
