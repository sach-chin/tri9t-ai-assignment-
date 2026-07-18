from app.parsers.pdf_parser import PDFParser
from app.classifiers.heading_classifier import HeadingClassifier
from app.builders.hierarchy_builder import HierarchyBuilder


class DocumentPipeline:

    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path

    def process(self):

        parser = PDFParser(self.pdf_path)

        pages = parser.extract_blocks()

        classified_blocks = []

        for page in pages:

            for block in page["blocks"]:

                if block["type"] != 0:
                    continue

                result = HeadingClassifier.classify(block)

                if result:
                    classified_blocks.append(result)

        builder = HierarchyBuilder()

        tree = builder.build(classified_blocks)

        return tree