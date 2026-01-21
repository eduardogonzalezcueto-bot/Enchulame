from pydantic import BaseModel, Field


class SiteData(BaseModel):
    coordinate_system: str = Field(..., description="Sistema de coordenadas del levantamiento topográfico")
    contour_interval_m: float = Field(..., description="Intervalo de curvas de nivel (m)")
    boundary_coordinates: list[list[float]] = Field(
        ..., description="Polígono del terreno en coordenadas [x, y]"
    )


class GenerationRequest(BaseModel):
    project_name: str = Field(..., description="Nombre del proyecto ejecutivo")
    design_prompt: str = Field(..., description="Prompt general de diseño")
    site_data: SiteData
    include_renders: bool = Field(False, description="Si se deben generar renders opcionales")
    desired_outputs: list[str] = Field(
        default_factory=lambda: ["planos", "memoria", "presupuesto"],
        description="Lista de entregables solicitados",
    )
