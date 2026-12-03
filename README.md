# Skill: conversion-saas

Diagnosticar, mejorar y mantener la conversión de registro a pago en un SaaS. Sirve para cualquier SaaS. Objetivo por defecto: 6 % a 30 días, ajustable (es un objetivo, no una garantía).

- `conversion-saas.skill`: la skill empaquetada, lista para descargar e instalar
- `conversion-saas/SKILL.md`: proceso completo
- `conversion-saas/references/`: diagnóstico, palancas, instrumentación, mantenimiento, lanzamiento y benchmarks
- `conversion-saas/scripts/embudo.py`: embudo por fuente y cohorte, y tamaño de muestra

```
python conversion-saas/scripts/embudo.py usuarios.csv --hoy AAAA-MM-DD
```

Este repo es público: no subir datos de usuarios ni fichas de proyectos.
