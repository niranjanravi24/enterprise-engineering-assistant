
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command

from app.agents.state import EngineeringState
from app.agents.approval_agent import approval_agent


def route_after_approval(state: EngineeringState) -> str:
    if state["approval_status"] == "approved":
        return "approved"

    return "rejected"


workflow = StateGraph(EngineeringState)

workflow.add_node("approval", approval_agent)

workflow.add_edge(START, "approval")

workflow.add_conditional_edges(
    "approval",
    route_after_approval,
    {
        "approved": END,
        "rejected": END
    }
)

checkpointer = MemorySaver()

approval_workflow = workflow.compile(
    checkpointer=checkpointer
)


initial_state = {
    "user_request": "Test human approval",
    "requirements": [],
    "retrieved_context": "",
    "architecture": "",
    "generated_code": "",
    "security_issues": [],
    "test_results": [],
    "deployment_plan": "",
    "validation_status": "NEEDS_REVIEW",
    "approval_required": True,
    "approval_status": "pending",
    "final_response": "Approval test findings"
}


config = {
    "configurable": {
        "thread_id": "approval-routing-test"
    }
}


result = approval_workflow.invoke(
    initial_state,
    config=config
)

print("Workflow paused for human approval.")
print(result["__interrupt__"])


# Test human approval
result = approval_workflow.invoke(
    Command(resume={"decision": "approved"}),
    config=config
)

print("\nApproval decision:", result["approval_status"])
print("Approval routing test completed.")
