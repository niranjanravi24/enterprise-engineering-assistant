
from app.services.knowledge_retrieval import search_knowledge

question = "What are the security guidelines for REST APIs?"

results = search_knowledge(question, top_k=5)

print("\nUser Question:", question)
print("\nRetrieved Results:", len(results))

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Document:", result["title"])
    print("Similarity Score:", result["score"])
    print("Content:")
    print(result["chunk_text"])
    print("-" * 60)
