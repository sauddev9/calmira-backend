from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class SymptomRequest(BaseModel):
    """Request schema for symptom analysis."""
    message: str = Field(
        ..., 
        min_length=3, 
        max_length=1000, 
        description="Symptom description or health question"
    )


class SymptomAnalysis(BaseModel):
    """Analysis data for symptom response."""
    user_message: str
    ai_response: str
    source: str  # "openai" or "stub"
    model: str 
    timestamp: datetime


class SymptomResponse(BaseModel):
    """Response schema for symptom analysis."""
    success: bool = True
    message: str = "Symptom analysis completed"
    data: SymptomAnalysis
