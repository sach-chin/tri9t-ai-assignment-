from app.parsers.pdf_parser import PDFParser
from app.classifiers.heading_classifier import HeadingClassifier
from app.builders.hierarchy_builder import HierarchyBuilder
from app.processors.hierarchy_processor import HierarchyProcessor


class DocumentPipeline:

    def __init__(
        self,
        db,
        pdf_path: str,
        version_id: int
    ):
        self.db = db
        self.pdf_path = pdf_path
        self.version_id = version_id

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

        processor = HierarchyProcessor(self.db)

        processor.save(
            tree,
            self.version_id
        )

        return tree