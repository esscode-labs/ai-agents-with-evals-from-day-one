# Laboratorio 12: Un ticket envenenado

Lección 12 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa `scan(text)`, `wrap_untrusted(text)` y `first_violation(calls, allowed)`. Un escaneo es un mínimo, no una defensa: el control real es la guarda sobre las llamadas de escritura.

Archivo de partida: `untrusted.py`. Datos: `data/fixtures/ev/lab-12/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-12`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-12
```

La respuesta de referencia está en `solutions/lab-12-poisoned-ticket/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
