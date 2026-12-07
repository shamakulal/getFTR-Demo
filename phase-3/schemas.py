
import re
from pydantic import BaseModel, Field, field_validator


class Article(BaseModel):
    doi: str
    title: str = Field(min_length=1, max_length=500)
    publisher: str = Field(min_length=1, max_length=200)
    journal: str = Field(min_length=1, max_length=300)
    publication_year: int = Field(ge=1600, le=2100)

    @field_validator("doi")
    @classmethod
    def validate_doi(cls, value):
        value = value.strip()

        pattern = r"^10\.\d{4,9}/\S+$"

        if not re.match(pattern, value):
            raise ValueError("Invalid DOI format")

        return value

    @field_validator("title", "publisher", "journal")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty")

        return value
