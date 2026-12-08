
from app.agents.state import EngineeringState
from app.services.gemini_service import generate_response


def qa_agent(state: EngineeringState) -> dict:

    requirements = state["requirements"]
    generated_code = state["generated_code"]
    security_issues = state["security_issues"]

    prompt = f"""
    You are a senior QA engineer.

    Evaluate the generated application code.

    REQUIREMENTS:
    {requirements}

    GENERATED CODE:
    {generated_code}

    SECURITY REVIEW FINDINGS:
    {security_issues}

    Your tasks:
    1. Check whether the code addresses each requirement.
    2. Identify missing functionality.
    3. Identify potential logical errors.
    4. Check error handling and edge cases.
    5. Suggest important unit and integration test cases.
    6. Identify code quality and maintainability issues.

    Return your findings in a structured format.

    Clearly distinguish between:
    - Issues identified through code inspection.
    - Test cases recommended but not executed.

    Do not claim that tests were executed.
    """

    response = generate_response(prompt)

    test_results = [
        line.strip()
        for line in response.splitlines()
        if line.strip()
    ]

    return {
        "test_results": test_results
    }
