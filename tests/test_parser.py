from pprint import pprint

from app.parsers.pdf_parser import PDFParser
from app.classifiers.heading_classifier import HeadingClassifier
from app.builders.hierarchy_builder import HierarchyBuilder

parser = PDFParser("documents/ct200_manual.pdf")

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

pprint(tree, width=120)