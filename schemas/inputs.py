from typing import Optional

from pydantic import BaseModel, Field


class DecisionInput(BaseModel):
    decision_text: str = Field(min_length=3, max_length=1000)
    context: Optional[str] = Field(default=None, max_length=3000)

    energy: int = Field(ge=0, le=10)
    stress: int = Field(ge=0, le=10)
    social_battery: int = Field(ge=0, le=10)
    willingness_to_spend: int = Field(ge=0, le=10)

    cost: Optional[float] = Field(default=None, ge=0)
    current_leaning: Optional[str] = Field(default=None, max_length=500)
