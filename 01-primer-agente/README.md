# Video 1: tu primer agente de IA en Python

Un modelo, una herramienta y un ciclo, en unas 50 líneas y sin frameworks.

## Qué hace

Le preguntas cuánto pagas por dos almuerzos y un café. El modelo no conoce los precios: pide ejecutar la función `get_price`, recibe el resultado y responde.

## Cómo correrlo

Desde la raíz del repositorio, con el entorno activado y tu clave en `.env`:

```bash
python 01-primer-agente/agente.py
```

Salida esperada (los pasos pueden variar un poco):

```text
Paso 1: stop_reason = tool_use
  El modelo pide: get_price({'product': 'almuerzo'})
  El modelo pide: get_price({'product': 'cafe'})
Paso 2: stop_reason = end_turn
Dos almuerzos y un café suman 40.500 pesos.
```

## Para practicar

1. Cambia la pregunta por una de un producto que no existe (por ejemplo, una pizza) y observa cómo responde el modelo al error.
2. Cambia `MAX_STEPS` a 1 y mira qué pasa.
3. Agrega un producto nuevo a `PRICES` y a la descripción de la herramienta.
