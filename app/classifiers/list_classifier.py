import re


class ListClassifier:

    @staticmethod
    def is_list(text: str):

        return bool(
            re.match(
                r"^\d+\.\s+[A-Za-z]",
                text
            )
        )