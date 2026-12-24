from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# 1. Load your markdown notes directly with Python (no deprecated loader needed!)
with open("notes.md", "r", encoding="utf-8") as f:
    raw_text = f.read()

# 2. Split into focused chunks with overlap
splitter = RecursiveCharacterTextSplitter(chunk_size=350, chunk_overlap=40)
chunks = splitter.create_documents([raw_text])
print(f"Created {len(chunks)} chunks.")

# 3. Generate embeddings locally (downloads ~90MB model once, runs free offline!)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(chunks, embeddings)

# 4. Save the FAISS index locally
vectorstore.save_local("faiss_index")
print("Saved FAISS index to ./faiss_index")

# 5. Test semantic search
query = "My subarray solution is getting Time Limit Exceeded with nested loops"
results = vectorstore.similarity_search(query, k=2)

print("\n--- Top Retrieved Chunk ---")
print(results[0].page_content)
