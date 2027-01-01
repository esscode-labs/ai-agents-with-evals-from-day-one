# Laboratorio 09: Añade memoria sin retroceder

Lección 09 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa `redact(text)` y `build_context(items, budget)`: conserva lo fijado y el sistema, descarta lo que una persona pidió olvidar y ajusta los turnos más recientes al presupuesto.

Archivo de partida: `context_builder.py`. Datos: `data/fixtures/ev/lab-09/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-09`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-09
```

La respuesta de referencia está en `solutions/lab-09-add-memory-no-regress/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
