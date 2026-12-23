
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.message_agent import analyze_message
from agents.url_agent import analyze_url
from agents.job_agent import analyze_job_offer


# 1. Define workflow state
class ScamState(TypedDict):
    scan_type: str
    user_input: str
    result: str


# 2. Message analysis node
def message_node(state: ScamState):
    result = analyze_message(
        state["user_input"],
        scan_type="Message / SMS"
    )
    return {"result": result}


# 3. URL analysis node
def url_node(state: ScamState):
    result = analyze_url(state["user_input"])
    return {"result": result}


# 4. Job offer analysis node
def job_node(state: ScamState):
    result = analyze_job_offer(state["user_input"])
    return {"result": result}


# 5. Select the correct agent
def route_scan(state: ScamState):
    scan_type = state["scan_type"]

    if scan_type == "Message / SMS":
        return "message"

    elif scan_type == "Website URL":
        return "url"

    elif scan_type == "Job Offer":
        return "job"

    return "message"


# 6. Build LangGraph workflow
builder = StateGraph(ScamState)

builder.add_node("message", message_node)
builder.add_node("url", url_node)
builder.add_node("job", job_node)

builder.add_conditional_edges(
    START,
    route_scan,
    {
        "message": "message",
        "url": "url",
        "job": "job"
    }
)

builder.add_edge("message", END)
builder.add_edge("url", END)
builder.add_edge("job", END)


# 7. Compile workflow
scam_workflow = builder.compile()


# 8. Function to run workflow
def run_scam_workflow(scan_type, user_input):

    initial_state = {
        "scan_type": scan_type,
        "user_input": user_input,
        "result": ""
    }

    final_state = scam_workflow.invoke(initial_state)

    return final_state["result"]
