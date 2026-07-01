from fastapi import APIRouter, HTTPException

from app.models.request import GrammarRequest, GrammarResponse
from app.services.gemini_service import check_grammar

router = APIRouter(
    prefix="/grammar",
    tags=["Grammar Checker"]
)


@router.post("/check", response_model=GrammarResponse)
async def grammar_check(request: GrammarRequest):
    try:
        result = check_grammar(request.text)

        return GrammarResponse(
            corrected_text=result["corrected_text"],
            grammar_explanation=result["grammar_explanation"],
            vocabulary_suggestions=result["vocabulary_suggestions"]
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )