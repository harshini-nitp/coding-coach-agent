import subprocess
import sys
from langchain_core.tools import tool
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load our saved FAISS index once when the module starts (fast!)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = FAISS.load_local(
    "faiss_index", embeddings, allow_dangerous_deserialization=True
)


@tool
def retrieve_interview_notes(query: str) -> str:
    """Search curated DSA and System Design interview notes for patterns, common mistakes, and hint templates."""
    results = vectorstore.similarity_search(query, k=2)
    return "\n\n".join([doc.page_content for doc in results])


@tool
def run_python_code(code: str) -> str:
    """Execute a Python snippet with test assertions to verify if the user's code passes or throws an error."""
    try:
        # Run in a separate subprocess with a 3-second timeout so infinite loops can't freeze our app
        result = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=3,
        )
        if result.returncode == 0:
            return f"SUCCESS:\n{result.stdout.strip() or 'All assertions passed!'}"
        else:
            return f"RUNTIME/ASSERTION ERROR:\n{result.stderr.strip()}"
    except subprocess.TimeoutExpired:
        return "ERROR: Code timed out (possible infinite loop or O(N^2) TLE)."
