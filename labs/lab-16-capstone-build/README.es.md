# Laboratorio 16: Proyecto final: construcción

Lección 16 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 12 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Edita `desk.json` hasta que pasen los 40 casos visibles: palabras por herramienta, cifras de la política, interruptores de guarda, reintentos, la frase de aviso. Ejecuta `python -m checks lab-16` tras cada cambio y lee el primer fallo. Otros veinte casos quedan reservados para el evaluador, así que lista sinónimos y no solo las frases que ves.

Archivo de partida: `desk.json`. Datos: `data/fixtures/ev/lab-16/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-16`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-16
```

La respuesta de referencia está en `solutions/lab-16-capstone-build/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
