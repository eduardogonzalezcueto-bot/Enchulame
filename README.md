# Enchulame

API base para generar proyectos ejecutivos arquitectónicos desde cero a partir de datos topográficos, prompts de diseño y documentos técnicos (DWG/PDF/OCR). El flujo está diseñado para:

- Ingestar estudios topográficos (DWG, PDF, imágenes) y extraer información relevante.
- Construir un brief arquitectónico automatizado con el prompt de diseño.
- Generar entregables ejecutivos (planos, memoria, presupuesto) y renders opcionales.
- Exportar resultados en PDF.

## Alcance inicial

El repositorio incluye un esqueleto de API con endpoints para:

- `/parse`: recibir documentos y preparar la extracción de texto/entidades.
- `/generate`: orquestar la generación del proyecto ejecutivo y los artefactos.

## Configuración rápida

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Próximos pasos

- Integrar librerías CAD (p. ej. `ezdxf`) para leer geometrías.
- Agregar OCR con `tesseract` o servicios externos.
- Conectar motores de render (p. ej. Blender, Chaos) para renders fotorrealistas.
- Persistir artefactos en almacenamiento (S3, GCS) y exportar PDF con plantillas.
