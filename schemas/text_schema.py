
from pydantic import BaseModel, Field


class AnalyzeTextArgs(BaseModel):

    text: str = Field(
        min_length=1,
        description="Text that needs to be analyzed"
    )
