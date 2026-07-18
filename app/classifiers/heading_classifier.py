import re

from app.classifiers.list_classifier import ListClassifier


class HeadingClassifier:

    @staticmethod
    def classify(block):
        """
        Classify a PDF text block as:
        - title
        - heading
        - list
        - content
        """

        text = ""
        font_size = 0

        # Build the complete text of the block
        for line in block["lines"]:
            for span in line["spans"]:
                text += span["text"] + " "
                font_size = max(font_size, span["size"])

        text = " ".join(text.split())

        if not text:
            return None

        # -----------------------------
        # Document Title
        # -----------------------------
        if font_size >= 20:
            return {
                "type": "title",
                "level": 0,
                "text": text,
                "font_size": font_size
            }

        # -----------------------------
        # Numbered List
        # Example:
        # 1. Normal:
        # 2. Elevated:
        # -----------------------------
        if ListClassifier.is_list(text) and font_size <= 12:
            return {
                "type": "list",
                "level": None,
                "text": text,
                "font_size": font_size
            }

        # -----------------------------
        # Headings
        # Examples:
        # 1. Device Overview
        # 1.1 Intended Use
        # 2.1.1.1 Battery Life
        # -----------------------------
        match = re.match(r"^(\d+(?:\.\d+)*)\.?\s+", text)

        if match:

            number = match.group(1)

            level = len(number.split("."))

            return {
                "type": "heading",
                "level": level,
                "text": text,
                "font_size": font_size
            }

        # -----------------------------
        # Default -> Paragraph/Content
        # -----------------------------
        return {
            "type": "content",
            "level": None,
            "text": text,
            "font_size": font_size
        }