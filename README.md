# Tri9T AI Engineering Internship Assignment

## Overview

This project was developed as part of the **Tri9T AI Engineering Internship Assignment**.

The objective of the assignment is to build an end-to-end backend system capable of ingesting a technical medical device manual, reconstructing its hierarchical structure, managing multiple document versions, generating AI-assisted QA test cases from user-selected sections, and tracking whether previously generated outputs become stale when the underlying documentation changes.

The implementation uses the **CT-200 Home Blood Pressure Monitor Manual** as the source document and demonstrates document parsing, version-aware traceability, AI-assisted test generation, and impact analysis.

---

# Problem Statement

Engineering teams working with regulated technical documentation frequently generate QA test cases from product specifications. As documentation evolves, previously generated test cases may no longer represent the latest requirements.

The goal of this project is to build a backend that can:

- Parse technical PDF documents into a hierarchical tree.
- Preserve document versions.
- Detect changes between versions.
- Generate QA test cases using an LLM.
- Maintain traceability between generated outputs and document content.
- Automatically identify stale generated outputs after document updates.

---

# Key Features

## Document Processing

- Upload technical PDF manuals
- Parse document structure using PyMuPDF
- Detect headings and paragraphs
- Build hierarchical parent-child relationships
- Store structured document nodes in SQLite

---

## Document Versioning

- Preserve multiple versions of the same document
- Generate SHA-256 hash for every uploaded document
- Generate content hashes for every document node
- Detect:
  - New sections
  - Removed sections
  - Modified sections

---

## Hierarchical Document Storage

Each document is represented as a tree.

Each node stores:

- Heading
- Content
- Hierarchy level
- Parent node
- Child nodes
- Version
- Content hash

---

## Selection Management

Users can create named selections containing multiple document nodes.

Selections are version-pinned, ensuring traceability remains valid even after newer document versions are uploaded.

---

## AI-powered Test Case Generation

Selected document content is reconstructed and sent to Google Gemini.

The system generates:

- QA Test Cases
- Objective
- Test Steps
- Expected Results

Generated outputs are stored in MongoDB.

---

## Staleness Detection

Whenever a new document version is uploaded:

- Node hashes are compared
- Modified sections are identified
- Related selections are located
- Previously generated outputs are automatically marked as stale

No automatic regeneration is performed, matching the assignment requirements.

---

# System Architecture

```

                         CT-200 PDF
                               │
                               ▼
                     PDF Parser (PyMuPDF)
                               │
                               ▼
                  Heading Classification
                               │
                               ▼
                  Hierarchy Reconstruction
                               │
                               ▼
                        SQLite Database
      ┌────────────────────────┴────────────────────────┐
      ▼                                                 ▼
Document Versioning                             Browse & Selection
      │
      ▼
 Version Comparator
      │
      ▼
 Selected Sections
      │
      ▼
 Google Gemini API
      │
      ▼
 MongoDB Storage
      │
      ▼
 Retrieval API
      │
      ▼
 Staleness Detection

```

---

# Technology Stack

| Component | Technology |
|------------|------------|
| Backend Framework | FastAPI |
| Programming Language | Python 3.14 |
| ORM | SQLAlchemy |
| Relational Database | SQLite |
| NoSQL Database | MongoDB |
| LLM | Google Gemini |
| PDF Processing | PyMuPDF |
| Data Validation | Pydantic |
| Version Control | Git |

---

# Project Structure

```

tri9t-ai-assignment/

│

├── app/
│   ├── api/
│   ├── builders/
│   ├── classifiers/
│   ├── config/
│   ├── database/
│   ├── llm/
│   ├── models/
│   ├── mongodb/
│   ├── parsers/
│   ├── repositories/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   ├── versioning/
│   └── main.py
│
├── documents/
│
├── storage/
│
├── tests/
│
├── requirements.txt
│
└── README.md

```

---

# High-Level Workflow

```

Upload PDF

↓

Extract PDF Blocks

↓

Heading Classification

↓

Hierarchy Reconstruction

↓

SQLite Storage

↓

Create Selection

↓

Generate QA Test Cases (Gemini)

↓

Store Generated Output (MongoDB)

↓

Upload New Version

↓

Version Comparison

↓

Detect Modified Nodes

↓

Mark Generated Outputs as Stale

```
# Database Design

The project uses a hybrid database architecture.

## SQLite

SQLite stores all structured document information, version history, hierarchy, and selections.

### Tables

### Documents

Stores uploaded document metadata.

| Field | Description |
|--------|-------------|
| id | Primary Key |
| filename | Original PDF filename |

---

### Versions

Stores every uploaded version of a document.

| Field | Description |
|--------|-------------|
| id | Primary Key |
| document_id | Parent document |
| version_number | Version number |
| pdf_path | Stored PDF location |
| document_hash | SHA-256 hash of uploaded PDF |

---

### Document Nodes

Stores the reconstructed document hierarchy.

| Field | Description |
|--------|-------------|
| id | Primary Key |
| version_id | Associated document version |
| parent_node_id | Parent node |
| title | Section heading |
| content | Section body |
| level | Heading level |
| node_hash | SHA-256 content hash |

---

### Selections

Represents user-created document selections.

| Field | Description |
|--------|-------------|
| id | Primary Key |
| name | Selection name |
| version_id | Document version |
| created_at | Timestamp |

---

### Selection Nodes

Maps document nodes to selections.

| Field | Description |
|--------|-------------|
| selection_id | Selection |
| node_id | Selected document node |

---

## MongoDB

MongoDB stores AI-generated outputs independently of the document hierarchy.

Database

```
tri9t_ai
```

Collection

```
generated_testcases
```

Example Document

```json
{
    "selection_id": 1,
    "version_id": 2,
    "generated_at": "2026-07-18T13:54:57",
    "is_stale": false,
    "generated_testcases": "..."
}
```

Separating generated outputs from the relational document model keeps the structured document data independent from AI-generated content.

---

# Installation

## 1. Clone Repository

```bash
git clone <repository-url>

cd tri9t-ai-assignment
```

---

## 2. Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
DATABASE_URL=sqlite:///./tri9t.db

GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## 5. Configure MongoDB

Start MongoDB locally.

Default connection string:

```
mongodb://localhost:27017
```

The application automatically creates

```
Database:
tri9t_ai

Collection:
generated_testcases
```

---

# Running the Application

Start FastAPI

```bash
uvicorn app.main:app --reload
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Document API

### Upload Document

```
POST /documents/upload
```

Uploads a PDF and creates a new document version.

---

## Selection API

### Create Selection

```
POST /selections
```

Creates a version-pinned selection from document nodes.

Example Request

```json
{
    "name": "Blood Pressure Workflow",
    "version_id": 2,
    "node_ids": [8, 9, 10, 11]
}
```

---

## Generation API

### Generate QA Test Cases

```
POST /generation/{selection_id}
```

Uses Google Gemini to generate QA test cases for the selected document sections.

---

### Retrieve Generated Test Cases

```
GET /generation/{selection_id}
```

Returns previously generated test cases together with:

- Selection ID
- Version ID
- Generated timestamp
- Staleness status
- Generated test cases

---

# Testing

The project includes multiple test scripts for validating individual components.

## Hierarchy Reconstruction

```bash
python -m tests.test_hierarchy_processor
```

---

## Version Comparison

```bash
python -m tests.test_comparator
```

---

## Gemini Integration

```bash
python -m tests.test_gemini
```

---

## MongoDB Integration

```bash
python -m tests.test_mongo
```

---

## Hash Validation

```bash
python -m tests.test_hash
```

---

## Staleness Detection

```bash
python -m tests.test_stale_qa
```

---

# Environment Requirements

- Python 3.14
- MongoDB Community Server
- MongoDB Compass (optional)
- Google Gemini API Key

# End-to-End Workflow

The following workflow demonstrates the complete lifecycle of the system.

## Step 1 – Upload Version 1

The CT-200 manual is uploaded through the Document Upload API.

```
POST /documents/upload
```

The system:

- Stores the original PDF
- Computes a SHA-256 document hash
- Parses the document
- Reconstructs the document hierarchy
- Stores the hierarchy in SQLite

---

## Step 2 – Create a Selection

Users create a version-pinned selection containing the document sections from which QA test cases should be generated.

Example

```json
{
    "name": "Blood Pressure Workflow",
    "version_id": 2,
    "node_ids": [8,9,10,11]
}
```

---

## Step 3 – Generate QA Test Cases

The selected document content is reconstructed and sent to the Google Gemini API.

```
POST /generation/{selection_id}
```

Gemini generates structured QA test cases containing:

- Test Title
- Objective
- Test Steps
- Expected Result

The generated output is stored inside MongoDB.

---

## Step 4 – Upload Version 2

A modified CT-200 manual is uploaded.

The system:

- Creates a new document version
- Preserves Version 1
- Generates hashes for every node
- Compares both versions

---

## Step 5 – Detect Changes

The Version Comparator identifies:

- New nodes
- Removed nodes
- Modified nodes

Only nodes whose content hash has changed are treated as modified.

---

## Step 6 – Mark Generated Outputs as Stale

If any modified node belongs to a previously generated selection,

the generated MongoDB document is automatically updated.

Example

Before

```json
{
    "selection_id":1,
    "is_stale":false
}
```

After Version Comparison

```json
{
    "selection_id":1,
    "is_stale":true
}
```

This allows users to identify generated QA artifacts that no longer reflect the latest document.

---

# Design Decisions

Several engineering decisions were made while implementing the system.

## SQLite for Structured Data

SQLite stores:

- Documents
- Versions
- Document hierarchy
- Selections

A relational database is well suited for hierarchical relationships and version management.

---

## MongoDB for AI Outputs

LLM-generated content is semi-structured and evolves independently of document metadata.

MongoDB was selected because it provides flexible document storage without requiring schema migrations.

---

## Hash-based Change Detection

Every document node stores a SHA-256 hash generated from its content.

Instead of comparing entire documents, the system compares hashes between versions.

Benefits

- Fast comparison
- Minimal storage overhead
- Deterministic change detection

---

## Version-pinned Selections

Selections always reference a specific document version.

This ensures generated QA artifacts remain traceable to the exact document content from which they were created.

---

## No Automatic Regeneration

Generated QA artifacts are marked as stale instead of being regenerated automatically.

This follows the assignment requirement and preserves traceability.

---

# Known Limitations

The current implementation intentionally prioritizes correctness for the supplied CT-200 manuals over building a generic document processing framework.

Current limitations include:

- Optimized for digitally generated PDFs rather than scanned documents.
- Version matching is primarily title/content-hash based and may not correctly align heavily restructured documents.
- LLM output is stored as plain text rather than structured JSON.
- Tables and figures are preserved only where supported by the parser.
- OCR was not integrated because the provided CT-200 manuals contain extractable text.

These trade-offs are discussed further in the accompanying Approach Document.

---

# Future Improvements

Given additional development time, the following improvements would be considered:

- OCR support for scanned PDFs
- Semantic version matching using embeddings
- Structured JSON parsing of LLM responses
- Automatic retry and validation for malformed LLM output
- Rich document diff visualization
- Docker deployment
- CI/CD pipeline
- Authentication and role-based access
- Batch document ingestion
- Automatic regeneration workflow (currently out of scope)

---

# Repository

The repository contains:

- Incremental Git commit history
- Backend implementation
- Unit tests
- README
- Approach Document

---
# Acknowledgements

This project was developed as part of the **Tri9T AI Engineering Internship Assignment**.

The implementation demonstrates document parsing, hierarchy reconstruction, document versioning, AI-assisted QA generation, traceability preservation, and stale impact detection using FastAPI, SQLite, MongoDB, and Google Gemini.

---
# Author

Sachin MN
