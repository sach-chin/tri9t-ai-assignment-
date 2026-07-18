from pprint import pprint

from app.pipeline.document_pipeline import DocumentPipeline

pipeline = DocumentPipeline(
    "documents/ct200_manual.pdf"
)

tree = pipeline.process()

pprint(tree, width=120)