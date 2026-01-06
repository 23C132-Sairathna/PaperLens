from pydantic import BaseModel
from typing import Optional, List


class PaperAnalysisRequest(BaseModel):
    """Request model for paper analysis"""
    file_path: str
    explanation_level: str = "intermediate"  # beginner, intermediate, advanced


class PaperSummary(BaseModel):
    """Response model containing paper analysis"""
    title: Optional[str] = None
    abstract: str
    problem_statement: str
    methodology: str
    novelty: str
    limitations: List[str]
    references: List[str] = []


class AnalysisResponse(BaseModel):
    """Complete response with metadata"""
    status: str
    message: str
    data: Optional[PaperSummary] = None
    processing_time: Optional[float] = None
    error: Optional[str] = None


class UploadResponse(BaseModel):
    """Response for file upload"""
    status: str
    message: str
    file_path: str
    file_size: int
    error: Optional[str] = None
