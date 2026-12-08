
from datetime import datetime

from pydantic import BaseModel, ConfigDict


# Used when creating a requirement
class RequirementCreate(BaseModel):
    title: str
    description: str
    status: str = "pending"


# Used when updating a requirement
class RequirementUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None


# Used when returning a requirement
class RequirementResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
