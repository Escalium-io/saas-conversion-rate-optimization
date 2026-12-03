# Instrumentación

## Eventos (nombre estable, en servidor cuando sea posible)
| Evento | Propiedades |
|---|---|
| visit_landing | utm_source, utm_medium, utm_campaign, referrer, idioma, dispositivo, país |
| signup_started / signup_completed | método, fuente del primer contacto |
| email_verified | |
| onboarding_answered | rol, objetivo |
| first_action | producto |
| activated | producto, minutos desde registro |
| limit_hit | límite, plan |
| paywall_viewed | lugar que lo abrió |
| pricing_viewed | |
| checkout_started | plan, periodo |
| payment_failed | motivo |
| subscription_paid | plan, importe, primer pago sí/no |
| subscription_cancelled | motivo elegido |
| refund | motivo |

## Reglas
- Guardar la atribución en el registro; no se puede reconstruir después.
- El pago se registra desde el webhook de la pasarela, no desde la página de gracias.
- Cuadrar cada semana los pagos de la analítica con la pasarela. Si difieren, manda la pasarela.
- Respetar el consentimiento de cookies; no meter datos personales en propiedades.

## Definir activación
Es la primera vez que el usuario obtiene el resultado por el que vino (ej.: enviar la primera factura o publicar el primer proyecto, no "crear la cuenta"). Una definición por producto. Validarla: los activados deben pagar claramente más que los no activados. Si no, la definición está mal. La correlación no prueba causa.
