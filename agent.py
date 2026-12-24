import time
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from tools import retrieve_interview_notes, run_python_code

load_dotenv(override=True)

# 1. Strict JSON output contract
class CoachFeedback(BaseModel):
    is_buggy: bool = Field(description="True if the submitted code fails any edge case or has a logic flaw.")
    pattern_detected: str = Field(description="Algorithmic pattern identified (e.g., Sliding Window, Two Pointers, Dynamic Programming).")
    bug_summary: str = Field(description="One-sentence summary of what failed during execution, or 'All edge cases passed.'")
    hint: str = Field(description="Targeted coaching hint grounded in our notes without giving away the full corrected code.")

# 2. Initialize LLM + dedicated structured-output parser (decoupled from tool calling)
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
structured_llm = llm.with_structured_output(CoachFeedback, method="json_mode")


SYSTEM_PROMPT = """You are a strict, encouraging technical interview coach.
When a candidate submits code or asks for help:
1. Run `run_python_code` ONCE with a comprehensive batch of edge-case assertions to verify if their code works.
2. Call `retrieve_interview_notes` to ground your feedback in our official pattern notes and hint templates.
3. NEVER give away the full corrected code. Summarize what failed and give a targeted hint."""

tools = [retrieve_interview_notes, run_python_code]
agent = create_agent(llm, tools=tools, system_prompt=SYSTEM_PROMPT)

def ask_coach(user_message: str) -> dict:
    """Two-stage pipeline: (1) Tool-calling agent verifies & retrieves, (2) Pydantic enforces JSON."""
    start_time = time.perf_counter()

    # Stage 1: Run tool-calling agent
    result = agent.invoke({"messages": [("user", user_message)]})
    raw_analysis = result["messages"][-1].content

    # Stage 2: Convert analysis into strict Pydantic JSON
    structured: CoachFeedback = structured_llm.invoke(
        f"Return a valid JSON object matching keys (is_buggy, pattern_detected, bug_summary, hint) for this evaluation:\n\n{raw_analysis}"
    )

    latency_ms = round((time.perf_counter() - start_time) * 1000, 2)

    tools_called = []
    for msg in result["messages"]:
        if hasattr(msg, "tool_calls") and msg.tool_calls:
            for call in msg.tool_calls:
                tools_called.append(call["name"])

    return {
        "feedback": structured.model_dump(),
        "tools_called": tools_called,
        "latency_ms": latency_ms,
    }
