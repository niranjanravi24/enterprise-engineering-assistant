
from app.agents.state import EngineeringState
from app.services.gemini_service import generate_response


def architect_agent(state: EngineeringState) -> dict:

    requirements = state["requirements"]
    retrieved_context = state["retrieved_context"]

    prompt = f"""
    You are a senior software solution architect.

    Design a suitable software architecture based on the
    requirements and enterprise guidelines below.

    REQUIREMENTS:
    {requirements}

    ENTERPRISE KNOWLEDGE AND GUIDELINES:
    {retrieved_context}

    Your tasks:
    1. Recommend an appropriate technology stack.
    2. Identify the major system components and their responsibilities.
    3. Explain how the components communicate.
    4. Recommend a suitable database design at a high level.
    5. Identify important security and scalability considerations.

    Follow the supplied enterprise guidelines wherever relevant.
    Explain your decisions clearly.
    Do not invent enterprise policies that are not provided.
    """

    architecture = generate_response(prompt)

    return {
        "architecture": architecture
    }
