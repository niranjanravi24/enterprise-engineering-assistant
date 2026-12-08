from app.services.knowledge_retrieval import search_knowledge
from app.services.gemini_service import generate_response


def ask_knowledge_base(question: str) -> dict:
    """
    Retrieve relevant knowledge and generate
    an answer using Gemini.
    """

    # Step 1: Retrieve relevant document chunks
    retrieved_chunks = search_knowledge(
        question,
        top_k=5
    )

    # Step 2: Prepare context from retrieved documents
    context = ""

    for chunk in retrieved_chunks:
        context += (
            f"\nSource: {chunk['title']}\n"
            f"Content: {chunk['chunk_text']}\n"
        )

    # Step 3: Build the prompt
    prompt = f"""
    You are an Enterprise Software Engineering Assistant.

    Answer the user's question using only the
    provided enterprise knowledge-base context.

    Instructions:
    - Use the retrieved context as your source.
    - Do not invent policies or guidelines.
    - If the context does not contain the answer,
      clearly say that the available knowledge base
      does not provide enough information.
    - Keep the answer clear and structured.
    - Mention the source document names.

    Knowledge Base Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    # Step 4: Generate answer
    answer = generate_response(prompt)

    return {
        "question": question,
        "answer": answer,
        "sources": list({
            chunk["title"] for chunk in retrieved_chunks
        })
    }