
from app.agents.state import EngineeringState
from app.services.gemini_service import generate_response


def devops_agent(state: EngineeringState) -> dict:

    architecture = state["architecture"]
    generated_code = state["generated_code"]
    retrieved_context = state["retrieved_context"]

    prompt = f"""
    You are a senior DevOps engineer.

    Prepare a deployment plan for the following application.

    SYSTEM ARCHITECTURE:
    {architecture}

    GENERATED APPLICATION CODE:
    {generated_code}

    ENTERPRISE DEVOPS GUIDELINES:
    {retrieved_context}

    Your tasks:
    1. Recommend suitable deployment infrastructure.
    2. Explain how the application should be packaged and deployed.
    3. Provide a Docker configuration outline where appropriate.
    4. Design a CI/CD pipeline covering build, testing, and deployment.
    5. Recommend environment variable and secrets management.
    6. Suggest logging, monitoring, and health checks.
    7. Explain rollback and recovery considerations.

    Follow the supplied enterprise DevOps guidelines.
    Clearly identify assumptions and recommendations.
    Do not claim that deployment or pipeline execution has occurred.
    """

    deployment_plan = generate_response(prompt)

    return {
        "deployment_plan": deployment_plan
    }
