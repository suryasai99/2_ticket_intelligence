## Customer Support Ticket Intelligence Pipeline

A lightweight, rule-based data preprocessing and analytics pipeline that transforms raw customer support tickets into structured, actionable statistics using core Python data structures and algorithms.

This project is part of my **AI Engineering — Beginner to Production** learning series. It focuses on developing algorithmic thinking and reliable software engineering foundations before introducing machine learning, NLP and agentic AI frameworks.

## Table of Contents

- [Problem Statement](#problem-statement)
- [Learning Objectives](#learning-objectives)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Data Structures and Algorithm Design](#data-structures-and-algorithm-design)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Example Input and Output](#example-input-and-output)
- [Testing and Validation](#testing-and-validation)
- [Complexity Analysis](#complexity-analysis)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)

## Problem Statement

Customer support systems frequently receive inconsistent, duplicated and incomplete records from multiple sources. Processing these records without validation can produce misleading statistics and unreliable downstream AI predictions.

The objective is to build a deterministic pipeline that validates incoming tickets, normalizes text, removes duplicate ticket identifiers while preserving arrival order, and generates word-frequency and team-level statistics.

## Learning Objectives

| Topic | Concepts |
|---|---|
| Strings | Unicode case normalization, indexing, slicing, immutability, tokenization |
| Lists and tuples | Ordered collections, mutability, unpacking, references and shallow copies |
| Sets | Hashability, membership checks, deduplication, set operations |
| Dictionaries | Key-value mappings, nested structures, safe lookup, frequency counting |
| Algorithms | Linear search, order-preserving deduplication, aggregation |
| Complexity | Big O notation, time-space trade-offs, average-case hash-table behavior |
| Software reliability | Input validation, edge cases, assertions and debugging |

## Features

- Validates required fields and their data types.
- Normalizes capitalization and selected punctuation.
- Preserves repeated words for frequency analysis.
- Rejects empty or malformed records.
- Detects duplicate ticket IDs using a set.
- Preserves the order of accepted tickets.
- Aggregates word frequencies and team-level statistics.
- Counts tickets containing the exact normalized word `error`.
- Requires no external libraries, API keys or GPU.

## System Architecture

```mermaid
flowchart TD
    A[Raw support tickets] --> B[Validate and normalize]
    B --> C{Valid record?}
    C -->|No| D[Record rejected row]
    C -->|Yes| E{ID already seen?}
    E -->|Yes| F[Record duplicate ID]
    E -->|No| G[Accept ticket and update seen set]
    G --> H[Word frequency aggregation]
    G --> I[Team statistics aggregation]
    D --> J[Structured report]
    F --> J
    H --> J
    I --> J
```

Each incoming record follows one of three paths: accepted, duplicate or rejected. Only accepted records contribute to analytical statistics. The final report is returned after all records have been processed.

## Data Structures and Algorithm Design

| Data structure | Application | Reason |
|---|---|---|
| List | Incoming records, accepted IDs, normalized words | Preserves order and repetition |
| Tuple | Prepared ticket | Groups related return values |
| Set | Previously accepted IDs | Average O(1) membership checks |
| Dictionary | Word counts | Maps each word to its frequency |
| Nested dictionary | Team statistics | Groups related metrics by team |

### Logic-first development

The implementation follows a requirement-driven approach: define inputs and outputs, identify constraints, select data structures, decompose the problem, trace the algorithm manually, implement, test and refine.

### Order-preserving deduplication

```python
def unique_in_order(items):
    # Track previously encountered identifiers.
    seen = set()
    # Preserve the order of first appearances.
    result = []

    # Process each identifier once.
    for item in items:
        if item not in seen:
            # Remember the identifier and retain its position in the result.
            seen.add(item)
            result.append(item)

    return result
```

For input `['A', 'B', 'A', 'C']`:

| Iteration | Item | Decision | Result |
|---|---|---|---|
| 1 | A | Accept | A |
| 2 | B | Accept | A, B |
| 3 | A | Skip duplicate | A, B |
| 4 | C | Accept | A, B, C |

This algorithm reduces expected processing time from quadratic to linear compared with repeated list membership checks, at the cost of an additional lookup set.

### Core functions

| Function | Responsibility |
|---|---|
| `normalize_words(text)` | Normalize case, replace supported punctuation and split text into words |
| `prepare_ticket(record)` | Validate fields and return a prepared tuple or `None` |
| `build_report(records)` | Deduplicate records and aggregate statistics |

### Business rules

Ticket IDs are case-sensitive after trimming. Team names are case-insensitive. The first valid occurrence of an ID wins. Invalid records are rejected before duplicate detection. Error detection uses exact normalized word matching rather than substring matching.

## Repository Structure

```text
customer-support-ticket-intelligence/
├── ticket_analyzer.py       # Sample data and pipeline implementation
├── test_ticket_analyzer.py  # Automated correctness and edge-case checks
└── README.md                # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.12 (reference version)
- Terminal or a Python-compatible IDE
- macOS, Linux or Windows with Python installed

No third-party dependencies are required.

### Run the pipeline

Open a terminal in the project directory containing the Python source files.

```bash
# Verify the installed Python version.
python3 --version

# Execute the sample ticket-processing pipeline.
python3 ticket_analyzer.py

# Run automated correctness checks.
python3 test_ticket_analyzer.py
```

On Windows, use `python` instead of `python3` if required by your installation.

## Example Input and Output

### Sample input

```python
# Two valid tickets and a repeated identifier.
records = [
    {"id": "T-101", "team": " Authentication ", "text": "Login ERROR! login failed."},
    {"id": "T-102", "team": "Billing", "text": "Payment failed, ERROR."},
    {"id": "T-101", "team": "Billing", "text": "payment failed"},
]
```

### Expected output for the full nine-record lab dataset

```text
Accepted: ['T-101', 'T-102', 'T-103', 'T-107']
Duplicates: ['T-101']
Rejected rows: [5, 6, 7, 8]
Word counts: {'login': 3, 'error': 3, 'failed': 2, 'payment': 3, 'slow': 1, 'delayed': 1}
Team stats: {'authentication': {'tickets': 2, 'with_error': 2}, 'billing': {'tickets': 2, 'with_error': 1}}
```

### Sample dataset summary

| Metric | Expected result |
|---|---:|
| Incoming records | 9 |
| Accepted tickets | 4 |
| Duplicate records | 1 |
| Rejected records | 4 |
| Total word occurrences | 13 |
| Unique words | 6 |
| Accepted tickets containing `error` | 3 |

## Testing and Validation

The lab includes assertion-based checks for:

- Case normalization and punctuation replacement.
- Preservation of repeated words.
- Missing fields, incorrect types and non-dictionary records.
- Empty and punctuation-only messages.
- Duplicate detection and stable accepted-record ordering.
- Exact word frequencies and team statistics.
- Empty input and invalid-first duplicate scenarios.
- Accounting for every incoming record.

Expected test output:

```text
All checks passed.
```

Run the checks without Python's `-O` flag, which can disable assertions. Explicit validation is used for runtime input handling.

## Complexity Analysis

| Algorithm or operation | Time complexity | Auxiliary space |
|---|---|---|
| Linear search | O(n) worst case | O(1) |
| List-based deduplication | O(n²) worst case | O(n) including result |
| Set-based deduplication | O(n) expected | O(n) |
| Word frequency counting | O(w) expected | O(v) |
| Set membership | O(1) average | O(1) per lookup |
| Dictionary lookup | O(1) average | O(1) per lookup |

Here, `n` is the number of records or items, `w` is the number of processed words, and `v` is the number of distinct words. Hash-table estimates assume typical hashing behavior and bounded key-operation costs.

The overall pipeline has expected time complexity approximately **O(n + c + w)**, where `c` represents the total number of input characters processed. Memory usage depends on accepted and rejected records, unique identifiers, vocabulary size, team count and temporary text-processing data.

## Relevance to AI Engineering

| Application | Transferable concept |
|---|---|
| NLP | Text normalization, tokenization and frequency counting |
| Machine learning | Data validation and preprocessing |
| RAG | Document deduplication and metadata processing |
| Agentic AI | State management, tool membership checks and structured records |
| MLOps | Deterministic processing and automated data-quality checks |

## Limitations

- This is a rule-based preprocessing component, not a trained ML model or an LLM-powered system.
- The punctuation policy handles only six specified characters (`.,!?;:`).
- Keyword matching does not understand context, negation, synonyms or semantic meaning.
- Duplicate detection is based on exact normalized identifiers, not message similarity.
- Records and aggregation state are processed in memory; there is no persistent storage or streaming infrastructure.
- Rejected records are identified by row number rather than detailed rejection reasons.
- The sample dataset is synthetic and intended for learning and validation.

## Future Improvements

- [ ] Add configurable text normalization and stop-word filtering.
- [ ] Calculate document frequency and TF-IDF features.
- [ ] Record detailed validation failure reasons.
- [ ] Support CSV and JSON ingestion.
- [ ] Introduce formal unit tests with pytest.
- [ ] Benchmark deduplication on larger datasets.
- [ ] Integrate an ML-based ticket classifier.
- [ ] Expose the pipeline through a FastAPI service.

## References

- [Python — Built-in Types](https://docs.python.org/3.12/library/stdtypes.html)
- [Python — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- [Python — collections](https://docs.python.org/3.12/library/collections.html)

## Author

**Surya Sai Kadali**

AI Engineering | Machine Learning | Agentic AI | MLOps

[GitHub Profile](https://github.com/suryasai99)

---
