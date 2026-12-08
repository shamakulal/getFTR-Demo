
from pydantic import BaseModel, Field, field_validator
import re


class Organization(BaseModel):
    entityID: str | None = None
    ip: str | None = None


class EntitlementRequest(BaseModel):
    org: Organization | None = None
    dois: list[str] = Field(min_length=1)

    @field_validator("dois")
    @classmethod
    def validate_dois(cls, values):
        pattern = r"^10\.\d{4,9}/\S+$"

        cleaned = []

        for doi in values:
            doi = doi.strip()

            if not re.match(pattern, doi):
                raise ValueError(f"Invalid DOI format: {doi}")

            cleaned.append(doi)

        return cleaned
