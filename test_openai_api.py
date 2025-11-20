from openai import OpenAI
import httpx

# Initialize OpenAI client with your API key
client = OpenAI(api_key="your_openai_api_key_here")

def test_openai_api():
    # Patch the underlying httpx transport to disable SSL verification (for debugging ONLY)
    transport = httpx.HTTPTransport(verify=False)
    client._client._transport = transport

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello, this is a test with patched SSL"}],
            max_tokens=10,
        )
        print("Success:", response.choices[0].message.content)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    test_openai_api()
