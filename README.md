# Agentic Coding Interview Coach & Code Verification API

A two-stage LangGraph AI agent exposed via FastAPI that evaluates candidate DSA solutions using sandboxed Python execution, FAISS semantic retrieval over curated interview notes, and Pydantic structured JSON outputs.

# Architecture

1. Offline Ingestion (ingest.py): Chunks markdown pattern notes (RecursiveCharacterTextSplitter) and indexes dense embeddings (all-MiniLM-L6-v2) into a local FAISS vector store.
2. Tool-Calling Agent (agent.py, tools.py): Uses a LangGraph ReAct loop equipped with:
	• run_python_code: Executes candidate solutions against edge-case assertions in a timeout-protected subprocess (3s).
	• retrieve_interview_notes: Queries FAISS to ground feedback in pattern-specific hint templates without revealing full answers.
3. Structured Output & REST API (app.py): Decouples tool execution from json_mode Pydantic parsing (CoachFeedback) and exposes POST /evaluate with auto-generated Swagger docs (/docs).
4. Evaluation Harness (eval.py): Benchmarks bug-detection accuracy, tool-routing accuracy, and end-to-end latency (eval_report.json).

# Benchmark Results (eval_report.json)

• Bug Detection Accuracy: 100% (4/4 edge-case DSA benchmarks)
• Tool Routing Accuracy: 75% (3/4 multi-tool traces)

Quickstart

bash
python -m venv venv
source venv/bin/activate  ( Windows: .\venv\Scripts\Activate.ps1)
pip install -r requirements.txt
(Add GROQ_API_KEY=... to .env)
python ingest.py
uvicorn app:app --reload
