# Laboratorio 04: Veinte casos como datos

Lección 04 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa `lint_cases(cases)` (ids repetidos, categoría o expectativa ausente, datos que parecen reales, mensajes cortos) y `coverage(cases)` (conteos, categorías escasas y ausentes).

Archivo de partida: `case_lint.py`. Datos: `data/fixtures/ev/lab-04/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-04`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-04
```

La respuesta de referencia está en `solutions/lab-04-twenty-cases-as-data/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
