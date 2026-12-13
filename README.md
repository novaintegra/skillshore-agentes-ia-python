# Agentes de IA con Python, desde cero

> 🎬 Los videos del curso los encuentras en [Skillshore.co](https://skillshore.co/cursos).

Ejercicios de la serie de videos **Agentes de IA con Python** de [Skillshore](https://skillshore.co), por NOVAINTEGRA. (English version: [skillshore-agents-ai-python](https://github.com/novaintegra/skillshore-agents-ai-python).)

Construyes paso a paso, con Python en VS Code, el asistente de pedidos de una cafetería. Cada video agrega una capacidad al mismo proyecto y cada carpeta de este repositorio se puede ejecutar por separado.

| # | Carpeta | Qué construyes | Video |
| --- | --- | --- | --- |
| 1 | [`01-primer-agente`](01-primer-agente) | Un agente con una herramienta y el ciclo que los une | Próximamente |
| 2 | `02-varias-herramientas` | Varias herramientas y cómo decide el modelo cuál usar | Próximamente |
| 3 | `03-datos-y-contexto` | Datos propios con SQLite y manejo del contexto | Próximamente |
| 4 | `04-mcp` | Un servidor MCP propio | Próximamente |
| 5 | `05-evaluaciones` | Casos de prueba para medir el agente | Próximamente |
| 6 | `06-produccion` | Límites, permisos, costos y registro | Próximamente |

## Requisitos

- Python 3.10 o superior y VS Code (hay videos de instalación en el canal).
- Una clave de API de Claude, creada en la consola de Anthropic. Cada persona usa la suya.

## Cómo empezar

```bash
git clone https://github.com/novaintegra/skillshore-agentes-ia-python.git
cd skillshore-agentes-ia-python
python -m venv .venv
.venv\Scripts\activate          # Mac y Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env          # Mac y Linux: cp .env.example .env
```

Abre `.env` y reemplaza `tu_clave_aqui` por tu clave. El archivo `.env` no se sube a GitHub: está en `.gitignore`. Nunca pegues tu clave dentro del código.

Luego entra a la carpeta de un video y ejecuta su archivo:

```bash
python 01-primer-agente/agente.py
```

## Costos

Los ejercicios usan `claude-haiku-5-5`, el modelo más económico de la familia. Cada ejecución consume una cantidad muy pequeña de tokens; consulta los precios vigentes en la documentación oficial de Claude.

## Aviso

Este es código de práctica para aprender, no código de producción. Los datos son inventados. Revisa permisos, límites y seguridad antes de llevar algo parecido a una empresa (el video 6 trata justamente eso).

## Licencia

[MIT](LICENSE). Los videos y el material del canal siguen siendo de sus autores.
