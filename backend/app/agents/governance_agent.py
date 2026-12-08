
from app.agents.state import EngineeringState
from app.services.gemini_service import generate_response


def governance_agent(state: EngineeringState) -> dict:

    prompt = f"""
    You are an enterprise software governance and validation agent.

    Evaluate the outputs of the software engineering workflow.

    REQUIREMENTS:
    {state["requirements"]}

    ARCHITECTURE:
    {state["architecture"]}

    GENERATED CODE:
    {state["generated_code"]}

    SECURITY REVIEW:
    {state["security_issues"]}

    QA REVIEW:
    {state["test_results"]}

    DEPLOYMENT PLAN:
    {state["deployment_plan"]}

    Validate the following:
    1. Requirements analysis is available.
    2. Architecture addresses the requirements.
    3. Generated code is available.
    4. Security review has been completed.
    5. QA review has been completed.
    6. Deployment planning has been completed.
    7. Potential security and quality risks are documented.

    Return:
    - VALIDATION_STATUS: PASS or NEEDS_REVIEW
    - FINDINGS: Important validation findings
    - APPROVAL_REQUIRED: YES or NO

    Require human approval before any production deployment.
    Do not claim that code has been executed, tested, or deployed.
    """

    response = generate_response(prompt)

    response_upper = response.upper()

    validation_status = (
        "PASS"
        if "VALIDATION_STATUS: PASS" in response_upper
        else "NEEDS_REVIEW"
    )

    approval_required = (
        "APPROVAL_REQUIRED: YES" in response_upper
        or validation_status != "PASS"
    )

    return {
        "validation_status": validation_status,
        "approval_required": approval_required,
        "final_response": response
    }

