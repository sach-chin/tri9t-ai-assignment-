from app.database.database import SessionLocal

from app.models.document import Document
from app.models.version import Version
from app.models.document_node import DocumentNode

from app.parsers.pdf_parser import PDFParser
from app.classifiers.heading_classifier import HeadingClassifier
from app.builders.hierarchy_builder import HierarchyBuilder
from app.processors.hierarchy_processor import HierarchyProcessor

parser = PDFParser("documents/ct200_manual.pdf")

pages = parser.extract_blocks()

classified = []

for page in pages:

    for block in page["blocks"]:

        if block["type"] != 0:
            continue

        result = HeadingClassifier.classify(block)

        if result:
            classified.append(result)

builder = HierarchyBuilder()

tree = builder.build(classified)

db = SessionLocal()

processor = HierarchyProcessor(db)

processor.save(tree, version_id=1)

db.close()