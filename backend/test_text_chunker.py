from app.services.text_chunker import split_text

sample_text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 100

chunks = split_text(
    sample_text,
    chunk_size=1000,
    overlap=200
)

print("Total characters:", len(sample_text))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}")
    print("Length:", len(chunk))
    print("First 50 characters:", chunk[:50])
    print("Last 50 characters:", chunk[-50:])