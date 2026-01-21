from pydantic import BaseModel


class ParsedDocument(BaseModel):
    filename: str
    content_type: str
    extracted_text: str
    metadata: dict[str, str]


class ParsingResponse(BaseModel):
    documents: list[ParsedDocument]


class GenerationArtifact(BaseModel):
    name: str
    description: str
    format: str
    uri: str


class GenerationResponse(BaseModel):
    summary: str
    artifacts: list[GenerationArtifact]
