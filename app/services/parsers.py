from __future__ import annotations

from fastapi import UploadFile

from app.models.responses import ParsedDocument


class DocumentParser:
    async def parse(self, files: list[UploadFile]) -> list[ParsedDocument]:
        parsed: list[ParsedDocument] = []
        for file in files:
            content = await file.read()
            extracted_text = self._extract_text(file.filename or "document", content)
            parsed.append(
                ParsedDocument(
                    filename=file.filename or "document",
                    content_type=file.content_type or "application/octet-stream",
                    extracted_text=extracted_text,
                    metadata={"size_bytes": str(len(content))},
                )
            )
        return parsed

    def _extract_text(self, filename: str, content: bytes) -> str:
        extension = filename.split(".")[-1].lower()
        if extension in {"dwg", "dxf"}:
            return "Pendiente: extracción de entidades CAD y capas."
        if extension in {"pdf"}:
            return "Pendiente: extracción de texto y OCR de planos."
        if extension in {"png", "jpg", "jpeg"}:
            return "Pendiente: OCR de imágenes de estudio topográfico."
        return "Pendiente: extracción genérica de documentos."
