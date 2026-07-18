class QAGenerator:

    def generate(
        self,
        title: str,
        content: str
    ):

        question = f"What is {title}?"

        answer = content[:300]

        return {
            "question": question,
            "answer": answer
        }