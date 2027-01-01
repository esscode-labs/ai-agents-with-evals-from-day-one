# Laboratorio 03: Tres herramientas falsas

Lección 03 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa `check_args(spec, args)` (falta, desconocido, tipo, rango, prefijo) y `decide(spec, args, granted)` (permitir o denegar, con una tabla de permisos de lectura y escritura).

Archivo de partida: `tool_contracts.py`. Datos: `data/fixtures/ev/lab-03/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-03`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-03
```

La respuesta de referencia está en `solutions/lab-03-three-fake-tools/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
