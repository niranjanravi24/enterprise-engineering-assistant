
from app.agents.workflow import engineering_workflow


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
    "final_response": ""
}


print("Starting Enterprise Engineering Assistant...\n")

result = engineering_workflow.invoke(initial_state)

print("\nWorkflow completed!")

print("\n--- REQUIREMENTS ---")
print(result["requirements"])

print("\n--- ARCHITECTURE ---")
print(result["architecture"])

print("\n--- SECURITY REVIEW ---")
print(result["security_issues"])

print("\n--- VALIDATION STATUS ---")
print(result["validation_status"])

print("\n--- APPROVAL REQUIRED ---")
print(result["approval_required"])
