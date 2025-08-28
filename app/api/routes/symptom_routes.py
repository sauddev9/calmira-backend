from fastapi import APIRouter, Depends
from app.schemas.symptom import SymptomRequest, SymptomResponse
from app.api.controllers.symptom_controller import SymptomController
from app.core.simple_auth import get_current_user_id

router = APIRouter(prefix="/symptoms", tags=["Symptom Analysis"])


@router.post("/", response_model=SymptomResponse)
async def analyze_symptoms(
    symptom_request: SymptomRequest,
    user_id: str = Depends(get_current_user_id)
):

    return await SymptomController.analyze_symptoms(symptom_request)