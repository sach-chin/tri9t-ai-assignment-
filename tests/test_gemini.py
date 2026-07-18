from app.llm.gemini_client import GeminiClient

client = GeminiClient()

response = client.generate(
    "What is Artificial Intelligence?"
)

print(response)