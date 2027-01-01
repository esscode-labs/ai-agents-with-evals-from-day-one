# Laboratorio 13: El punto de aprobación de reembolsos

Lección 13 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa `tier(call, limits)`, `gate(call, limits, approval)` y `rubber_stamp(decisions)`: una aprobación va ligada a una llamada exacta, y quien aprueba todo en segundos no es un control.

Archivo de partida: `action_gate.py`. Datos: `data/fixtures/ev/lab-13/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-13`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-13
```

La respuesta de referencia está en `solutions/lab-13-refund-gate/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
