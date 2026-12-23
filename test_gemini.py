
from agents.message_agent import analyze_message

test_message = """
Congratulations! You won a prize.
Click here and provide your bank details
to claim your reward.
"""

result = analyze_message(test_message)

print("\nSCAMSHIELD AI ANALYSIS")
print("======================")
print(result)
