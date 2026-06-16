"""Generación de reportes del proyecto."""

from pathlib import Path


REPORT_PATH = Path("docs/reporte_prediccion.md")


def generate_report(content: str) -> Path:
    """Guarda un reporte Markdown con resultados de predicción."""
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(content, encoding="utf-8")
    return REPORT_PATH
