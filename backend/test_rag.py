
from app.services.rag_service import ask_knowledge_base

question = "What security practices should we follow when developing REST APIs?"

result = ask_knowledge_base(question)

print("\nUSER QUESTION:")
print(result["question"])

print("\nGENERATED ANSWER:")
print(result["answer"])

print("\nSOURCE DOCUMENTS:")
for source in result["sources"]:
    print("-", source)
