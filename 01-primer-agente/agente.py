import json

import anthropic
from dotenv import load_dotenv

load_dotenv()  # lee ANTHROPIC_API_KEY desde el archivo .env
client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"
MAX_STEPS = 5

PRICES = {"cafe": 4500, "almuerzo": 18000, "postre": 7000}


def get_price(product: str) -> dict:
    """Busca el precio de un producto en la lista."""
    if product in PRICES:
        return {"product": product, "price_cop": PRICES[product]}
    return {"error": f"No existe el producto: {product}"}


tools = [
    {
        "name": "get_price",
        "description": "Devuelve el precio en pesos colombianos de un producto del menú. Productos: cafe, almuerzo, postre.",
        "input_schema": {
            "type": "object",
            "properties": {"product": {"type": "string", "description": "Nombre del producto, en minúsculas y sin tildes"}},
            "required": ["product"],
        },
    }
]

messages = [{"role": "user", "content": "¿Cuánto pago por dos almuerzos y un café?"}]

for step in range(1, MAX_STEPS + 1):
    response = client.messages.create(model=MODEL, max_tokens=1024, tools=tools, messages=messages)
    print(f"Paso {step}: stop_reason = {response.stop_reason}")

    if response.stop_reason != "tool_use":
        break

    messages.append({"role": "assistant", "content": response.content})
    results = []
    for block in response.content:
        if block.type == "tool_use":
            print(f"  El modelo pide: {block.name}({block.input})")
            result = get_price(**block.input)
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(result)})
    messages.append({"role": "user", "content": results})

for block in response.content:
    if block.type == "text":
        print(block.text)
