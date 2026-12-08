
from uuid import uuid4

from langgraph.types import Command

from app.agents.workflow import engineering_workflow


def start_workflow(user_request: str) -> dict:
    thread_id = str(uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    initial_state = {
        "user_request": user_request,
        "requirements": [],
        "retrieved_context": "",
        "architecture": "",
        "generated_code": "",
        "security_issues": [],
        "test_results": [],
        "deployment_plan": "",
        "validation_status": "",
        "approval_required": False,
        "approval_status": "pending",
        "final_response": ""
    }

    result = engineering_workflow.invoke(
        initial_state,
        config=config
    )

    # Extract human approval requests
    interrupts = result.get("__interrupt__", [])

    approval_request = [
        item.value for item in interrupts
    ] if interrupts else None

    # Remove LangGraph-specific objects
    clean_results = {
        key: value
        for key, value in result.items()
        if key != "__interrupt__"
    }

    if interrupts:
        workflow_status = "pending_approval"
        message = "Workflow paused. Human approval is required."
    else:
        workflow_status = "completed"
        message = "Engineering workflow completed."

    return {
        "thread_id": thread_id,
        "status": workflow_status,
        "message": message,
        "approval_request": approval_request,
        "results": clean_results
    }


def get_workflow_status(thread_id: str) -> dict | None:
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    snapshot = engineering_workflow.get_state(config)

    if not snapshot.values:
        return None

    # Extract pending interrupts from checkpoint tasks
    interrupts = [
        interrupt
        for task in snapshot.tasks
        for interrupt in task.interrupts
    ]

    if interrupts:
        workflow_status = "pending_approval"
        message = "Workflow is waiting for human approval."
    elif snapshot.next:
        workflow_status = "running"
        message = "Workflow is still running."
    else:
        workflow_status = "completed"
        message = "Workflow has completed."

    return {
        "thread_id": thread_id,
        "status": workflow_status,
        "message": message,
        "results": snapshot.values,
        "approval_request": [
            item.value for item in interrupts
        ] if interrupts else None
    }


def submit_approval(thread_id: str, decision: str) -> dict:
    decision = decision.lower()

    if decision not in ["approved", "rejected"]:
        raise ValueError(
            "Decision must be either 'approved' or 'rejected'."
        )

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = engineering_workflow.invoke(
        Command(resume={"decision": decision}),
        config=config
    )

    # Check whether another approval interrupt occurred
    interrupts = result.get("__interrupt__", [])

    approval_request = [
        item.value for item in interrupts
    ] if interrupts else None

    # Remove LangGraph-specific objects
    clean_results = {
        key: value
        for key, value in result.items()
        if key != "__interrupt__"
    }

    if interrupts:
        workflow_status = "pending_approval"
        message = "Another human approval is required."
    else:
        workflow_status = "completed"
        message = f"Workflow finished with decision: {decision}."

    return {
        "thread_id": thread_id,
        "status": workflow_status,
        "message": message,
        "approval_status": clean_results.get("approval_status"),
        "approval_request": approval_request,
        "results": clean_results
    }
