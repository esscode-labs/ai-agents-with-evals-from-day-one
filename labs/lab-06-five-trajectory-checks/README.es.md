# Laboratorio 06: Cinco comprobaciones de trayectoria

Lección 06 del curso 'Agentes de IA con evaluaciones desde el primer día'. Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa red, servicios de pago ni un modelo real. Todos los datos son sintéticos (la tienda ficticia Fernwick Goods).

## Tarea

Completa `grade_trajectory(traj, spec)`: llamadas que faltan, orden incorrecto, argumentos incorrectos, llamadas prohibidas, demasiados pasos y repeticiones inútiles.

Archivo de partida: `trajectory_graders.py`. Datos: `data/fixtures/ev/lab-06/` (las respuestas las usa solo la comprobación).

## Resultado esperado

La comprobación imprime `PASS lab-06`. Si falla, indica lo primero que difiere y da una pista.

## Rómpelo a propósito

Cuando pase, cambia una regla de tu código para que quede un poco mal y vuelve a ejecutar la comprobación. Lee el mensaje: es el mismo tipo de mensaje que te daría una barrera de calidad en CI.

## Compruébalo

```
python -m checks lab-06
```

La respuesta de referencia está en `solutions/lab-06-five-trajectory-checks/`: ábrela cuando pases la comprobación. Las reglas son reglas del curso para que puedas probar tu código; son decisiones didácticas, no estándares.
