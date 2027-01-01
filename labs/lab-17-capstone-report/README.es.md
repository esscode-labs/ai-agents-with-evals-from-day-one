# Laboratorio 17: Proyecto final: informe

Lección 17 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 12 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa `report.md` con tu propia ejecución: casos visibles superados, pasos medios, una línea por categoría, al menos tres casos en los que menos confías y por qué, reglas de traspaso y la frase de aviso. Luego ejecuta `python -m checks capstone`.

Archivo de partida: `report.md`. Datos: `data/fixtures/ev/lab-17/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-17`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-17
```

La respuesta de referencia está en `solutions/lab-17-capstone-report/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
