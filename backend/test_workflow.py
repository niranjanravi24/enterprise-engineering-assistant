
from app.agents.workflow import engineering_workflow
from langgraph.types import Command


initial_state = {
    "user_request": """
    Build a simple expense tracking application.

    Users should be able to register, log in,
    add expenses, categorize expenses,
    and view monthly expense reports.
    """,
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


# Unique ID for this workflow execution
config = {
    "configurable": {
        "thread_id": "expense-tracker-001"
    }
}


print("Starting Enterprise Engineering Assistant...\n")

# Execute workflow until human approval is required
result = engineering_workflow.invoke(
    initial_state,
    config=config
)

print("\nWorkflow paused for human approval.")

# Display approval request
print("\n--- APPROVAL REQUEST ---")
print(result["__interrupt__"])

# Simulate human approval
print("\nSubmitting human approval...")

result = engineering_workflow.invoke(
    Command(resume={"decision": "approved"}),
    config=config
)

print("\nWorkflow resumed successfully!")

print("\n--- APPROVAL STATUS ---")
print(result["approval_status"])

print("\n--- VALIDATION STATUS ---")
print(result["validation_status"])
