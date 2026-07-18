from app.llm.gemini_client import GeminiClient


class TestCaseGenerator:

    def __init__(self):

        self.llm = GeminiClient()

    def generate(
        self,
        content: str
    ):

        prompt = f"""
You are an expert QA engineer.

Generate 3 to 5 comprehensive test cases from the following medical device documentation.

Documentation:

{content}

For each test case include:

Title:
Objective:
Steps:
Expected Result:

Return plain text.
"""

        return self.llm.generate(prompt)