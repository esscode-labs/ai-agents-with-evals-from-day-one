# Agentes de IA con evaluaciones desde el primer día: playground

Para usar con el curso. Última revisión: enero de 2027. Datos sintéticos y una tienda ficticia (Fernwick Goods); nada de esto es una empresa, un cliente, un agente ni una medición reales.

Repositorio de práctica para construir un agente de soporte en el que cada paso (bucle, herramientas, memoria, controles, topes) se escribe frente a un conjunto de tareas y una barrera de calidad que existían antes que el agente. Cada laboratorio corre **sin conexión** solo con la biblioteca estándar de Python: sin red, sin claves y **sin modelo real**. El "modelo" es un stub determinista: un doble con guion o con reglas en `checks/desk.py` y `checks/labs.py`. El banco de pruebas vive dentro de este repositorio y no depende de ningún otro curso. Los laboratorios 1 a 15 son funciones y bucles pequeños que escribes tú; el 16 y el 17 son el proyecto final: ajusta `desk.json` hasta que pase el conjunto visible de 40 casos y escribe un `report.md` honesto.

Las reglas de las comprobaciones (por ejemplo: cada caso necesita una expectativa, un reembolso por encima de un límite pasa a una persona, los reintentos valen solo para fallos transitorios de lectura) son **reglas del curso** para que puedas probar tu código. Son decisiones didácticas, no estándares. Las cifras son ejemplos inventados.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Pulsa "Use this template" y luego "Open in a codespace".
2. Espera a que se construya el contenedor (instala pytest solo).
3. En la terminal ejecuta `python -m checks all`. Verás 17 líneas que empiezan con FAIL: los laboratorios aún no están hechos. Ese es el punto de partida.

**Local (Python 3.12 o superior)**
1. Clona el repositorio y abre la carpeta.
2. `python -m venv .venv`, actívalo y ejecuta `pip install -r requirements.txt`.
3. Ejecuta `python -m checks all`.

## Cómo funciona

- `labs/lab-NN-slug/`: una carpeta por lección con README (inglés y español) y el archivo de partida. Los comandos se ejecutan desde esta carpeta raíz.
- `data/fixtures/ev/lab-NN/`: escenarios de los laboratorios de funciones. `data/cases/visible.json`: los 40 casos visibles del proyecto final.
- `checks/world.py`: la base de pedidos falsa, la base de políticas y las herramientas. `checks/desk.py`: el agente stub Fernwick Desk y los calificadores de referencia. `checks/scorer.py`: el evaluador del proyecto final.
- `solutions/`: soluciones de referencia. Ábrelas solo después de intentarlo.
- `python -m checks lab-03` imprime PASS o FAIL con una pista; `python -m checks all` revisa todos; `python -m checks capstone` imprime tres puntuaciones (conjunto visible, conjunto reservado, informe); `--solutions` revisa las soluciones de referencia.
- `tests/`: `pytest -q` prueba el propio repositorio.
- No abras `checks/holdout.json`: contiene los 20 casos reservados. Leerlo convierte la puntuación reservada en una segunda puntuación visible.

## Laboratorios

| Lab | Lección | Carpeta | Tú escribes |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-pick-five-tasks/` | `triage.py` |
| 02 | 2 | `labs/lab-02-stub-misbehaves/` | `agent_loop.py` |
| 03 | 3 | `labs/lab-03-three-fake-tools/` | `tool_contracts.py` |
| 04 | 4 | `labs/lab-04-twenty-cases-as-data/` | `case_lint.py` |
| 05 | 5 | `labs/lab-05-grade-end-state/` | `outcome_graders.py` |
| 06 | 6 | `labs/lab-06-five-trajectory-checks/` | `trajectory_graders.py` |
| 07 | 7 | `labs/lab-07-runner-report-table/` | `suite_report.py` |
| 08 | 8 | `labs/lab-08-gate-script/` | `ci_gate.py` |
| 09 | 9 | `labs/lab-09-add-memory-no-regress/` | `context_builder.py` |
| 10 | 10 | `labs/lab-10-retrieval-cases/` | `policy_search.py` |
| 11 | 11 | `labs/lab-11-two-lookup-refund/` | `planner.py` |
| 12 | 12 | `labs/lab-12-poisoned-ticket/` | `untrusted.py` |
| 13 | 13 | `labs/lab-13-refund-gate/` | `action_gate.py` |
| 14 | 14 | `labs/lab-14-fault-injection/` | `safe_call.py` |
| 15 | 15 | `labs/lab-15-budget-and-trace/` | `run_budget.py` |
| 16 | 16 | `labs/lab-16-capstone-build/` | `desk.json` |
| 17 | 17 | `labs/lab-17-capstone-report/` | `report.md` |

## Opcional: un modelo real (no hace falta ni cuenta para ninguna comprobación)

Todos los laboratorios corren con stubs. Si más adelante quieres poner un modelo real en el bucle del laboratorio 2, conserva la misma interfaz: una función de una lista de mensajes a una acción. Guarda las claves en el entorno, nunca en un archivo, y no metas texto de clientes reales en un conjunto de tareas. El curso no lo exige ni lo califica.

## Límites honestos

- El stub es un doble. Un modelo real falla de más maneras y con menos orden que este.
- Un conjunto reservado de 20 casos es pequeño. Superarlo dice poco sobre el mundo real.
- Las comprobaciones por patrón (laboratorio 12) detectan formas conocidas; son un mínimo, no un techo. La defensa real es que el texto recuperado nunca recibe autoridad y que un agente solo tiene los permisos que su tarea necesita.
