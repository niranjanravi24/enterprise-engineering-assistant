from pinecone import DenseVectorQuery

from app.services.gemini_service import generate_embedding
from app.services.pinecone_service import get_index


NAMESPACE = "engineering-knowledge"


def search_knowledge(
    question: str,
    top_k: int = 5
) -> list[dict]:

    # Generate embedding for the user's question
    query_embedding = generate_embedding(
        question,
        task_type="RETRIEVAL_QUERY"
    )

    index = get_index()

    # Search Pinecone using semantic similarity
    response = index.documents.search(
        namespace=NAMESPACE,
        top_k=top_k,
        score_by=[
            DenseVectorQuery(
                field="Dense_vector",
                values=query_embedding
            )
        ],
        include_fields=["title", "chunk_text"]
    )

    results = []

    for match in response.matches:
        results.append({
            "id": match.id,
            "score": match.score,
            "title": match.get("title"),
            "chunk_text": match.get("chunk_text")
        })

    return results


def inspect_search_result(question: str):
    query_embedding = generate_embedding(
        question,
        task_type="RETRIEVAL_QUERY"
    )

    index = get_index()

    response = index.documents.search(
        namespace=NAMESPACE,
        top_k=5,
        score_by=[
            DenseVectorQuery(
                field="Dense_vector",
                values=query_embedding
            )
        ],
        include_fields=["title", "chunk_text"]
    )

    match = response.matches[0]

    print("Object type:", type(match))
    print("Object representation:", repr(match))
    print("Available attributes:", dir(match))
    print("Object dictionary:", getattr(match, "__dict__", "Not available"))