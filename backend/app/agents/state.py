
from typing import TypedDict


class EngineeringState(TypedDict):

    # User input
    user_request: str

    # Requirements Analyst
    requirements: list[str]

    # Knowledge Retriever
    retrieved_context: str

    # Solution Architect
    architecture: str

    # Developer
    generated_code: str

    # Security Reviewer
    security_issues: list[str]

    # QA Engineer
    test_results: list[str]

    # DevOps Engineer
    deployment_plan: str

    # Governance Agent
    validation_status: str
    approval_required: bool

    # Final response
    final_response: str

    # Human approval
    approval_status: str
