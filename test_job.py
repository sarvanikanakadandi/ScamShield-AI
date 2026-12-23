
from agents.job_agent import analyze_job_offer

sample_job = """
Earn ₹45,000 per week working from home.
No interview required.
Pay ₹1,999 as a registration fee to secure your job.
"""

print("SCAMSHIELD JOB SCAM ANALYSIS")
print("============================")

result = analyze_job_offer(sample_job)

print(result)
