from fastapi import HTTPException, status
from app.schemas.symptom import SymptomRequest, SymptomResponse, SymptomAnalysis
from app.services.openai_service import get_openai_service


class SymptomController:
    
    @staticmethod
    async def analyze_symptoms(symptom_request: SymptomRequest) -> SymptomResponse:
        """Handle symptom analysis."""
        try:
            openai_service = get_openai_service()
            
            analysis_data = await openai_service.analyze_symptoms(symptom_request.message)
            
            analysis = SymptomAnalysis(**analysis_data)
            
            return SymptomResponse(
                success=True,
                message="Symptom analysis completed",
                data=analysis
            )
            
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to analyze symptoms: {str(e)}"
            )
