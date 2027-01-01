# Laboratorio 05: Califica el estado final

Lección 05 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa tres calificadores: `exact`, `state_diff` (cambios que faltan y sobrantes) y `rubric` (frases exigidas y prohibidas, alternativas y una comprobación de longitud que resiste el relleno).

Archivo de partida: `outcome_graders.py`. Datos: `data/fixtures/ev/lab-05/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-05`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-05
```

La respuesta de referencia está en `solutions/lab-05-grade-end-state/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
