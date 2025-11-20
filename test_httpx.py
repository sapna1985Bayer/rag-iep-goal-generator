import httpx

try:
    response = httpx.get("https://api.openai.com/v1/models", timeout=10)
    print("HTTPX request succeeded:", response.status_code)
except Exception as e:
    print("HTTPX request error:", e)
