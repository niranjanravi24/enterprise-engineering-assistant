
from app.agents.state import EngineeringState
from app.services.gemini_service import generate_response


def developer_agent(state: EngineeringState) -> dict:

    requirements = state["requirements"]
    architecture = state["architecture"]
    retrieved_context = state["retrieved_context"]

    prompt = f"""
    You are a senior software developer.

    Generate application code based on the requirements
    and approved architecture provided below.

    REQUIREMENTS:
    {requirements}

    SYSTEM ARCHITECTURE:
    {architecture}

    ENTERPRISE CODING GUIDELINES:
    {retrieved_context}

    Your tasks:
    1. Generate a suitable project structure.
    2. Implement the important application components.
    3. Include relevant API endpoints and database interactions.
    4. Follow the supplied coding standards and architecture.
    5. Include basic error handling and input validation.
    6. Add comments where they improve code clarity.

    Return the generated code with filenames and language-specific
    code blocks.

    Do not claim that the generated code has been executed or tested.
    If any requirement is unclear, state your assumptions explicitly.
    """

    generated_code = generate_response(prompt)

    return {
        "generated_code": generated_code
    }
