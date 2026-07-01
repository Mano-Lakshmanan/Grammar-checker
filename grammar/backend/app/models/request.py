from pydantic import BaseModel, Field


class GrammarRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="Text to check for grammar."
    )


class GrammarResponse(BaseModel):
    corrected_text: str
    grammar_explanation: str
    vocabulary_suggestions: str