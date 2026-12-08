
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from app.agents.approval_agent import approval_agent
from app.agents.state import EngineeringState

from app.agents.requirements_agent import requirements_agent
from app.agents.knowledge_agent import knowledge_agent
from app.agents.architect_agent import architect_agent
from app.agents.developer_agent import developer_agent
from app.agents.security_agent import security_agent
from app.agents.qa_agent import qa_agent
from app.agents.devops_agent import devops_agent
from app.agents.governance_agent import governance_agent


def route_after_approval(state: EngineeringState) -> str:

    if state["approval_status"] == "approved":
        return "approved"

    return "rejected"

def build_workflow():

    # Create the workflow using our shared state
    workflow = StateGraph(EngineeringState)

    # Register all agents as workflow nodes
    workflow.add_node("requirements", requirements_agent)
    workflow.add_node("knowledge", knowledge_agent)
    workflow.add_node("architect", architect_agent)
    workflow.add_node("developer", developer_agent)
    workflow.add_node("security", security_agent)
    workflow.add_node("qa", qa_agent)
    workflow.add_node("devops", devops_agent)
    workflow.add_node("governance", governance_agent)
    workflow.add_node("approval", approval_agent)
    # Define the execution order
    workflow.add_edge(START, "requirements")
    workflow.add_edge("requirements", "knowledge")
    workflow.add_edge("knowledge", "architect")
    workflow.add_edge("architect", "developer")
    workflow.add_edge("developer", "security")
    workflow.add_edge("security", "qa")
    workflow.add_edge("qa", "devops")
    workflow.add_edge("devops", "governance")
    workflow.add_edge("governance", "approval")
    workflow.add_conditional_edges(
        "approval",
        route_after_approval,
        {
            "approved": END,
            "rejected": END
        }
)

    # Compile the workflow
    checkpointer = MemorySaver()

    return workflow.compile(checkpointer=checkpointer)


# Create the compiled workflow
engineering_workflow = build_workflow()
