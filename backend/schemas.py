
from pydantic import BaseModel, HttpUrl, Field


class ScanRequest(BaseModel):

    url: HttpUrl


class FeedbackRequest(BaseModel):

    scan_id: str

    is_correct: bool

    comments: str = Field(
        default="",
        max_length=1000
    )
