from agents.url_agent import analyze_url

test_url = "http://192.0.2.10/verify-account"

print("\nSCAMSHIELD URL ANALYSIS")
print("=======================")

result = analyze_url(test_url)

print(result)