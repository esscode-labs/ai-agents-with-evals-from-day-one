# Laboratorio 01: Elige cinco tareas

Lección 01 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa `choose_shape(task)` (script, workflow, agente o todavía no) y `done_codes(text)` (qué falla en una frase de cierre). Las reglas están en el docstring del archivo de partida.

Archivo de partida: `triage.py`. Datos: `data/fixtures/ev/lab-01/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-01`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-01
```

La respuesta de referencia está en `solutions/lab-01-pick-five-tasks/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
