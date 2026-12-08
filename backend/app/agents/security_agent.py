
from app.agents.state import EngineeringState
from app.services.gemini_service import generate_response


def security_agent(state: EngineeringState) -> dict:

    generated_code = state["generated_code"]
    retrieved_context = state["retrieved_context"]

    prompt = f"""
    You are a senior application security reviewer.

    Review the following generated application code.

    GENERATED CODE:
    {generated_code}

    ENTERPRISE SECURITY POLICIES:
    {retrieved_context}

    Review the code for:
    1. Authentication and authorization weaknesses.
    2. SQL injection and other injection vulnerabilities.
    3. Improper input validation.
    4. Sensitive information or hardcoded credentials.
    5. Insecure error handling.
    6. Insecure API configurations.
    7. Other relevant security vulnerabilities.

    For every issue:
    - Explain the vulnerability.
    - Identify the affected component or code.
    - Explain its potential impact.
    - Suggest a practical remediation.

    If no issues are identified, explicitly state that.

    Do not claim that automated security tools were executed.
    Follow the supplied enterprise security policies.
    """

    response = generate_response(prompt)

    security_issues = [
        line.strip()
        for line in response.splitlines()
        if line.strip()
    ]

    return {
        "security_issues": security_issues
    }
