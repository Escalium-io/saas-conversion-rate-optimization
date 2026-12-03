---
name: conversion-saas
description: Diagnosticar, mejorar y mantener la conversión de registro a pago en un SaaS (freemium, trial o reverse trial), con un objetivo ajustable (6 % por defecto). Úsala siempre que se hable de conversión, pocos usuarios de pago, onboarding, activación, paywall, precios, planes, checkout, trial, emails de ciclo de vida, churn, "la gente se registra y no paga", calidad del tráfico, o del lanzamiento de un SaaS nuevo, aunque no se use la palabra "conversión". Sirve para cualquier SaaS.
---

# Conversión SaaS

Objetivo por defecto: 6 %. Preguntar al usuario si quiere otro según su modelo, precio y público; donde se lea "6 %", usar el acordado y ajustar los escalones.

## La métrica (fijarla antes de nada)
**Conversión = usuarios registrados en una cohorte que hacen su primer pago en los 30 días siguientes / registrados de esa cohorte.**

- Solo cohortes maduras (registro hace 30 días o más). Mezclar usuarios de ayer hunde la cifra.
- Se cuentan personas, no cobros. El gross volume no es conversión.
- Excluir cuentas internas, de prueba, bots y regalos. Restar reembolsos.
- Secundarias: pago a 90 días, visitante→registro, ingreso por registro, retención de pago a 30 y 90 días.

El 6 % es un objetivo, no una promesa. Leer `references/benchmarks.md` antes de comprometer una cifra, y decir con claridad cuándo los datos indican que no se está en camino. Escalones: 1) medir bien, 2) 2 %, 3) 4 %, 4) 6 % sostenido en 3 cohortes seguidas.

## Modos
| Situación | Qué hacer |
|---|---|
| SaaS con usuarios y conversión baja | Fases 1 a 6 |
| SaaS nuevo, sin lanzar | `references/lanzamiento.md` |
| Ya en objetivo, o revisión periódica | `references/mantenimiento.md` |

Si existe una ficha en `references/proyectos/`, leerla primero. Sus datos tienen fecha: comprobarlos de nuevo antes de darlos por buenos.

## Fase 1. Medir
Leer `references/instrumentacion.md`. Sin eventos fiables no se diagnostica: se instrumenta primero. Mientras tanto solo se arregla lo evidentemente roto (errores, contradicciones de precios, pago que falla).

Con un CSV de usuarios:
```
python scripts/embudo.py usuarios.csv --hoy AAAA-MM-DD
```
Plantilla de columnas en `assets/usuarios_plantilla.csv`.

## Fase 2. Localizar la fuga
Embudo: visita → registro → activación → intención (ve paywall o precios) → checkout → pago → renovación.

Mirarlo por fuente, país, idioma, dispositivo, primer producto usado y cohorte. La media esconde que un segmento puede convertir diez veces más que otro.

Elegir el paso con más **usuarios recuperables**, no el de peor porcentaje.

## Fase 3. Demostrar la causa
Leer `references/diagnostico.md`. Cada causa es una hipótesis hasta tener dos pruebas independientes (dato + observación: grabación, entrevista, prueba propia, ticket). "Es el tráfico" y "es el diseño" se prueban igual que el resto.

Mínimos de investigación:
- Registrarse como usuario nuevo en móvil y ordenador, hasta pagar de verdad (y reembolsar).
- Ver 20 grabaciones de sesiones que no pagaron.
- Hablar con 5 que pagaron, 5 que se activaron y no pagaron y 5 que no se activaron. Preguntar por lo que hicieron, no por lo que harían.

## Fase 4. Priorizar
Puntuar cada arreglo: usuarios afectados × subida esperada × confianza (0,3 / 0,6 / 1) ÷ días de trabajo. Máximo 3 cambios a la vez, en pasos distintos del embudo para poder atribuir el efecto.

Orden por defecto: roto → activación → paywall y oferta → precio → emails → página y adquisición.

Las soluciones están en `references/palancas.md`.

## Fase 5. Validar
Con poco tráfico un test A/B no concluye. Calcular antes:
```
python scripts/embudo.py --muestra 0.02 0.04
```
Si no hay muestra en 6 semanas, publicar el cambio, comparar cohortes antes y después con la misma mezcla de fuentes, y declarar que la evidencia es débil.

Escribir antes de lanzar: hipótesis, métrica, umbral de éxito, métrica de protección (reembolsos, churn, quejas) y fecha de decisión.

## Fase 6. Mantener
Aplicar `references/mantenimiento.md`. Una subida que no se vigila se pierde.

## Límites
Nada de testimonios o cifras inventadas, urgencia falsa, precios tachados que nunca existieron, cargos poco claros ni cancelación escondida. Suben la cifra un mes y se pagan en reembolsos, contracargos y sanciones. Con usuarios de la UE, los emails comerciales, las cookies y las suscripciones tienen requisitos legales: señalarlos y recomendar revisión profesional.

## Formato de entrega
1. **Cifra actual** (definición, cohorte, intervalo) y distancia al objetivo
2. **Fuga principal** con números
3. **Causas**: tabla causa | prueba | estado (confirmada / probable / sin probar)
4. **3 acciones**: qué, responsable, días, métrica, fecha de decisión
5. **Qué no se sabe** y cómo averiguarlo

Nunca presentar una hipótesis como causa confirmada.
