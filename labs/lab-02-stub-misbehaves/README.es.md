# Laboratorio 02: Un stub que se porta mal

Lección 02 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Escribe `run_agent(model, tools, request, max_steps)`: el bucle con un tope duro. La comprobación lo ejecuta con cinco modelos stub con guion: uno correcto, uno que entra en bucle, uno que llama a una herramienta desconocida, uno que envía basura y uno cuya herramienta falla.

Archivo de partida: `agent_loop.py`. Datos: `data/fixtures/ev/lab-02/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-02`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-02
```

La respuesta de referencia está en `solutions/lab-02-stub-misbehaves/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
