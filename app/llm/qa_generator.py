from app.llm.gemini_client import GeminiClient


class QAGenerator:

    def __init__(self):

        self.llm = GeminiClient()

    def generate(
        self,
        title: str,
        content: str
    ):

        prompt = f"""
    You are an expert technical documentation assistant.

    Generate exactly ONE question and ONE answer from the following document section.

    Section Title:
    {title}

    Section Content:
    {content}

    Return ONLY in this format:

    Question: ...
    Answer: ...

    Do not use markdown.
    Do not include bullet points.
    Do not include explanations.
    """

        response = self.llm.generate(prompt)

        question = ""
        answer = ""

        lines = [
            line.strip()
            for line in response.splitlines()
            if line.strip()
        ]

        i = 0

        while i < len(lines):

            line = lines[i]

            if line.startswith("Question:"):

                question = line.replace(
                    "Question:",
                    ""
                ).strip()

                if not question and i + 1 < len(lines):
                    question = lines[i + 1]
                    i += 1

            elif line.startswith("Answer:"):

                answer = line.replace(
                    "Answer:",
                    ""
                ).strip()

                if not answer and i + 1 < len(lines):
                    answer = lines[i + 1]
                    i += 1

            i += 1

        return {
            "question": question,
            "answer": answer
        }