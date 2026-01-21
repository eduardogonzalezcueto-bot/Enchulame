from __future__ import annotations

from app.models.requests import GenerationRequest
from app.models.responses import GenerationArtifact


class ProjectGenerator:
    async def generate(self, request: GenerationRequest) -> tuple[str, list[GenerationArtifact]]:
        summary = (
            "Proyecto ejecutivo generado con base en el levantamiento topográfico y el prompt de diseño. "
            f"Se incluyen entregables: {', '.join(request.desired_outputs)}."
        )
        artifacts = [
            GenerationArtifact(
                name="Memoria descriptiva",
                description="Documento base con criterios de diseño, normas y programa arquitectónico.",
                format="pdf",
                uri="/artifacts/memoria.pdf",
            ),
            GenerationArtifact(
                name="Planos preliminares",
                description="Plantas y cortes generados desde el modelo volumétrico base.",
                format="pdf",
                uri="/artifacts/planos.pdf",
            ),
        ]
        if request.include_renders:
            artifacts.append(
                GenerationArtifact(
                    name="Renders conceptuales",
                    description="Imágenes renderizadas a partir del modelo conceptual.",
                    format="png",
                    uri="/artifacts/renders.png",
                )
            )
        return summary, artifacts
