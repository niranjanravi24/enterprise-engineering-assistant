
from pydantic import BaseModel, Field


class WorkflowRequest(BaseModel):
    user_request: str = Field(
        min_length=10,
        description="Software project requirement submitted by the user"
    )


class ApprovalRequest(BaseModel):
    decision: str = Field(
        description="Human decision: approved or rejected"
    )


class WorkflowResponse(BaseModel):
    thread_id: str
    status: str
    message: str
    approval_request: list[dict] | None = None
    results: dict | None = None
