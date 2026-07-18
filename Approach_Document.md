# Approach Document

## Tri9T AI Engineering Internship Assignment

---

# 1. Introduction

This document describes the engineering approach used to design and implement the backend system for the Tri9T AI Engineering Internship Assignment.

The objective of the project was to build an end-to-end backend capable of ingesting a technical medical-device manual, reconstructing its hierarchical structure, managing document versions, generating AI-assisted QA test cases from selected sections, and preserving traceability as the documentation evolves.

Rather than focusing only on producing a working implementation, the development process emphasized correctness, traceability, modularity, and maintainability.

---

# 2. Problem Understanding

The supplied CT-200 Home Blood Pressure Monitor manual represents a structured technical document containing multiple levels of headings, paragraphs, procedural instructions, warnings, and tables.

The primary engineering challenge is not simply extracting text from the PDF, but reconstructing the logical hierarchy while preserving relationships between sections.

A second challenge is maintaining traceability across multiple document revisions. Test cases generated from Version 1 should remain associated with the exact document content they were generated from, while also allowing the system to determine whether those test cases become outdated after Version 2 is uploaded.

Therefore, the project was divided into five major components:

- Document Parsing
- Hierarchy Reconstruction
- Version Management
- AI-assisted Test Case Generation
- Staleness Detection

---

# 3. Overall System Architecture

The implemented architecture consists of two independent storage systems.

## SQLite

SQLite stores structured document information including:

- Documents
- Versions
- Document hierarchy
- Selections

These entities have well-defined relationships, making a relational database suitable.

---

## MongoDB

MongoDB stores generated QA artifacts.

Generated outputs are semi-structured and independent of document hierarchy. Using a document database allows generated outputs to evolve without affecting the relational schema.

---

The overall workflow is shown below.

```

                     CT-200 Manual
                             │
                             ▼
                    PDF Parsing Pipeline
                             │
                             ▼
                 Hierarchy Reconstruction
                             │
                             ▼
                     SQLite Persistence
                             │
                 ┌───────────┴───────────┐
                 ▼                       ▼
         Version Comparison       User Selection
                 │
                 ▼
            Google Gemini
                 │
                 ▼
           MongoDB Storage
                 │
                 ▼
         Retrieval & Staleness

```

---

# 4. Data Model

The relational model consists of the following entities.

## Document

Represents a logical document independent of its versions.

---

## Version

Each uploaded PDF creates a new version while preserving all previous versions.

Each version stores:

- Document identifier
- Version number
- File path
- SHA-256 document hash

---

## DocumentNode

Represents one node in the reconstructed hierarchy.

Each node stores:

- Title
- Content
- Parent node
- Hierarchy level
- Version identifier
- SHA-256 content hash

The node hash is later used for version comparison.

---

## Selection

Represents a user-defined group of document sections.

Selections are version-pinned, ensuring that generated outputs remain associated with the exact document version from which they were created.

---

## MongoDB Document

Generated QA artifacts are stored as MongoDB documents.

Each generated record contains:

- Selection ID
- Version ID
- Generation timestamp
- Generated QA test cases
- Staleness flag

This separation avoids coupling generated AI output with relational document metadata.

---

# 5. PDF Parsing Strategy

The supplied CT-200 manuals contain digitally extractable text.

For this reason, PyMuPDF was selected instead of an OCR-based pipeline.

PyMuPDF provides access to low-level PDF blocks together with font metadata and positional information, enabling reconstruction of the document hierarchy while preserving formatting.

Each page is processed block by block.

For every text block, the parser extracts:

- Bounding box
- Font size
- Font style
- Raw text

These features are later used by the heading classifier.

The parser intentionally processes the document sequentially to preserve the original reading order.

This reduces the risk of incorrectly merging unrelated sections.

# 6. Hierarchy Reconstruction Strategy

Reconstructing the document hierarchy was the most important part of the project because every downstream component—including versioning, selections, and QA generation—depends on the correctness of the tree.

Instead of treating the document as plain text, every extracted text block was classified according to its structural role.

The reconstruction pipeline consisted of three stages:

1. PDF Block Extraction
2. Heading Classification
3. Hierarchy Construction

The parser first extracted all text blocks from the PDF while preserving their original order.

Each block was then passed through a heading classifier, which identified whether the block represented a heading or normal content.

The hierarchy builder maintained a stack of parent headings. Whenever a heading of a higher level appeared, the stack was updated accordingly, allowing parent-child relationships to be reconstructed without manually defining every section.

This approach produced a hierarchical tree representing the logical structure of the CT-200 manual.

---

# 7. Structural Inconsistencies Identified

Before implementing the parser, the supplied document was manually inspected.

Several structural variations were identified:

- Multiple heading levels
- Nested subsections
- Long paragraphs spanning multiple lines
- Bullet lists
- Tables
- Varying spacing between sections
- Different font sizes for different heading levels

Although the CT-200 manual is relatively consistent, assumptions were intentionally minimized so that unsupported cases would remain visible rather than silently producing an incorrect hierarchy.

---

# 8. Initial Implementation Challenges

The initial implementation relied primarily on font size to identify headings.

This worked well for top-level headings but produced incorrect results for certain subsection headings whose formatting was similar to body text.

The initial hierarchy builder also attached some nodes to incorrect parents when heading levels changed unexpectedly.

These issues resulted in an incorrect document tree, which would later affect version comparison and QA generation.

---

# 9. Improvements Made

Several improvements were introduced after validating the initial implementation.

These included:

- Improved heading classification rules.
- Better parent tracking using a stack-based hierarchy builder.
- Explicit handling of heading levels.
- Content hashing for every reconstructed node.
- Validation against the original PDF after every parser modification.

These changes significantly improved hierarchy reconstruction quality.

---

# 10. Validation Methodology

Hierarchy reconstruction was validated using multiple techniques.

## Manual Validation

The reconstructed hierarchy was compared directly against the original CT-200 manual.

This ensured:

- Section ordering was preserved.
- Parent-child relationships were correct.
- Headings were not merged.
- Content was assigned to the correct section.

---

## Functional Validation

Several test scripts were created during development to validate individual components.

These included:

- Hierarchy reconstruction tests
- Version comparison tests
- SHA-256 hashing tests
- Gemini integration tests
- MongoDB integration tests
- Staleness detection tests

Testing each component independently simplified debugging and reduced regression risk.

---

# 11. Version Matching Strategy

The assignment requires semantically unchanged sections to be recognized across document versions.

The implemented strategy combines section titles with content hashing.

For every uploaded version:

- Every node receives a SHA-256 hash generated from its content.
- Nodes are matched primarily using their heading titles.
- Matching nodes are compared using their content hashes.

If:

- The title exists in both versions.
- The hashes are identical.

The node is considered unchanged.

If the hashes differ, the node is classified as modified.

Sections appearing only in the newer version are classified as new.

Sections missing from the newer version are classified as removed.

This strategy provides deterministic comparison while remaining computationally efficient.

---

# 12. Known Failure Modes of Version Matching

The chosen strategy performs well for the supplied CT-200 manuals but has known limitations.

For example:

If a section heading is renamed without changing its content, the current implementation will classify it as one removed node and one new node rather than recognizing them as the same logical section.

Similarly, if large structural changes reorder sections while preserving identical text, title-based matching may no longer produce optimal results.

A production system would likely incorporate semantic similarity or embedding-based matching to address these cases.

# 13. LLM Prompt Design

Google Gemini was selected as the Large Language Model for generating QA test cases.

The prompt was designed to constrain the model to produce practical and structured outputs rather than free-form summaries.

The prompt provides:

- The section title
- The reconstructed section content
- Instructions to generate between three and five QA test cases
- A fixed output format consisting of:
  - Test Title
  - Objective
  - Test Steps
  - Expected Result

Providing clear structural instructions significantly improved response consistency compared to unconstrained prompting.

---

# 14. Handling Malformed LLM Output

Large Language Models do not always produce responses in the requested format.

To reduce this risk, the prompt explicitly specifies the desired structure.

The current implementation validates that a response is successfully received before storing it in MongoDB.

If no response is generated, the request is treated as unsuccessful rather than storing incomplete data.

A production implementation would introduce additional safeguards such as:

- Structured JSON output
- Schema validation
- Automatic retry with exponential backoff
- Response quality validation
- Human review for critical medical documentation

---

# 15. MongoDB Storage Strategy

The assignment requires generated outputs to survive document version updates.

For this reason, generated QA artifacts are stored separately from the relational document database.

Each generated document stores:

- Selection ID
- Version ID
- Generation timestamp
- Generated test cases
- Staleness status

This separation keeps AI-generated artifacts independent of the document hierarchy while preserving traceability.

---

# 16. Staleness Detection Strategy

Staleness detection is implemented using content hashes.

Each document node stores a SHA-256 hash generated from its content.

When a new version of the document is uploaded:

1. Nodes from both versions are matched.
2. Content hashes are compared.
3. Modified nodes are identified.
4. Selections containing modified nodes are located.
5. Related MongoDB documents are updated by setting:

```json
{
    "is_stale": true
}
```

Previously generated QA artifacts are intentionally preserved.

Instead of automatically regenerating content, the system informs users that regeneration may be required.

This preserves traceability while avoiding silent replacement of historical outputs.

---

# 17. What I Would Improve With More Time

Although the current implementation satisfies the assignment requirements, several improvements would strengthen the system.

These include:

- OCR support for scanned PDF documents.
- Semantic section matching using embeddings instead of title-based matching.
- Structured JSON output validation for LLM responses.
- Rich document difference visualization.
- Automatic parser validation against annotated ground truth.
- Docker-based deployment.
- CI/CD integration.
- Comprehensive unit and integration testing.
- Support for multiple document types beyond CT-200.

---

# 18. Decision Log

## 1. What is the one part of this system most likely to silently give wrong results without erroring? How would you catch it?

The hierarchy reconstruction stage is the component most likely to silently produce incorrect results.

If a heading is classified incorrectly, every child section beneath it may be attached to the wrong parent while the parser still completes successfully.

To detect this, I validated the reconstructed hierarchy against the original PDF and created dedicated test scripts for hierarchy reconstruction and version comparison. Manual inspection of the generated tree was also used during development to identify incorrect parent-child relationships.

---

## 2. Where did you choose simplicity over correctness because of time, and what would break first if this went to production?

The version matching strategy prioritizes simplicity by matching sections primarily using heading titles and content hashes.

This approach works well for the supplied CT-200 manuals but may fail if headings are renamed or if large sections are reorganized while preserving similar content.

A production system would likely replace this approach with semantic similarity or embedding-based matching to improve robustness.

---

## 3. Name one input that your system does not handle, and what happens when it encounters it.

The current implementation assumes digitally generated PDFs containing extractable text.

Scanned PDFs consisting only of images are not supported because OCR was not integrated.

If such a document is provided, the parser will extract little or no usable text, resulting in an incomplete document hierarchy. The failure becomes visible through missing nodes rather than silently generating an incorrect structure.

---

# Conclusion

This project demonstrates an end-to-end backend system for document understanding, version-aware traceability, AI-assisted QA generation, and stale impact detection.

The implementation emphasizes modularity, traceability, and maintainability while remaining faithful to the assignment requirements.

The final solution combines:

- FastAPI for backend APIs
- SQLite for structured document storage
- MongoDB for AI-generated artifacts
- Google Gemini for QA generation
- SHA-256 hashing for version comparison
- Version-aware selections for traceability
- Automated stale detection for generated outputs

Although the implementation intentionally prioritizes correctness for the supplied CT-200 manuals over general-purpose document processing, the overall architecture is modular and can be extended to support more advanced parsing, semantic matching, and production-scale deployments.