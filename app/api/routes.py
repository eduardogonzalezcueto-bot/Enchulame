from fastapi import APIRouter, UploadFile, File

from app.models.requests import GenerationRequest
from app.models.responses import GenerationResponse, ParsingResponse
from app.services.generator import ProjectGenerator
from app.services.parsers import DocumentParser

router = APIRouter()
project_generator = ProjectGenerator()
document_parser = DocumentParser()


@router.post("/generate", response_model=GenerationResponse)
async def generate_project(request: GenerationRequest) -> GenerationResponse:
    summary, artifacts = await project_generator.generate(request)
    return GenerationResponse(summary=summary, artifacts=artifacts)


@router.post("/parse", response_model=ParsingResponse)
async def parse_documents(files: list[UploadFile] = File(...)) -> ParsingResponse:
    parsed = await document_parser.parse(files)
    return ParsingResponse(documents=parsed)
