
from workflow.scam_workflow import run_scam_workflow

sample_message = """
Congratulations! You won ₹50,000.
Click this link immediately to claim your prize.
"""

result = run_scam_workflow(
    "Message / SMS",
    sample_message
)

print("\nSCAMSHIELD LANGGRAPH RESULT")
print("===========================")
print(result)
