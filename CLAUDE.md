# Invoice Processor — Contexto para Claude

## Descripción
Aplicación Streamlit que procesa facturas PDF con IA (Groq) y genera un dashboard interactivo.

## Stack
- **Frontend**: Streamlit + Plotly (gráficos interactivos)
- **LLM**: Groq API (llama-3.1-8b-instant) para extracción estructurada
- **PDF**: pymupdf4llm para leer facturas
- **Datos**: Pandas + openpyxl para tabla y exportación Excel
- **Validación**: Pydantic para estructurar la salida del LLM
- **Deploy**: HuggingFace Spaces (Docker SDK)

## Estructura
- `app.py` — Streamlit principal
- `extractor.py` — Lógica de extracción PDF + LLM
- `prompts/invoice.prompt.txt` — Prompt de extracción
- `documents/` — Facturas PDF de ejemplo
- `Dockerfile` — Para HuggingFace Spaces

## Variables de entorno
- `GROQ_API_KEY` — Clave de Groq

## Permisos Claude
<!-- Claude tiene permiso total para leer, escribir, editar y ejecutar en este proyecto -->
