
from langgraph.types import interrupt

from app.agents.state import EngineeringState


def approval_agent(state: EngineeringState) -> dict:

    decision = interrupt({
        "message": "Human approval is required.",
        "validation_status": state["validation_status"],
        "findings": state["final_response"]
    })

    if isinstance(decision, dict):
        approval_status = decision.get(
            "decision", "pending"
        ).lower()
    else:
        approval_status = str(decision).lower()

    if approval_status not in ["approved", "rejected"]:
        approval_status = "pending"

    return {
        "approval_status": approval_status
    }
