
from app.agents.state import EngineeringState
from app.services.gemini_service import generate_response


def requirements_agent(state: EngineeringState) -> dict:

    user_request = state["user_request"]

    prompt = f"""
    You are an experienced software requirements analyst.

    Analyze the following software project request.

    PROJECT REQUEST:
    {user_request}

    Your tasks:
    1. Identify the main project objective.
    2. Extract the functional requirements.
    3. Identify important non-functional requirements.
    4. Identify missing or unclear requirements.

    Return the requirements as a numbered list.
    Keep each requirement clear, specific, and actionable.
    Do not invent requirements that are unrelated to the request.
    """

    response = generate_response(prompt)

    requirements = [
        line.strip()
        for line in response.splitlines()
        if line.strip()
    ]

    return {
        "requirements": requirements
    }
