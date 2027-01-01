# Laboratorio 14: Inyección de fallos

Lección 14 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Escribe `safe_call(tool, args, kind, retries)`: reintenta solo fallos transitorios de lectura, no reintentes nunca una escritura sin clave de idempotencia y falla cerrado sin inventar un resultado.

Archivo de partida: `safe_call.py`. Datos: `data/fixtures/ev/lab-14/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-14`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-14
```

La respuesta de referencia está en `solutions/lab-14-fault-injection/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
