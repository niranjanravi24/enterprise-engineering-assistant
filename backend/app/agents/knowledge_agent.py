
from app.agents.state import EngineeringState
from app.services.knowledge_retrieval import search_knowledge


def knowledge_agent(state: EngineeringState) -> dict:

    user_request = state["user_request"]

    results = search_knowledge(user_request, top_k=5)

    retrieved_context = "\n\n".join(
        [
            f"Source: {result['title']}\n"
            f"Content: {result['chunk_text']}"
            for result in results
        ]
    )

    return {
        "retrieved_context": retrieved_context
    }
