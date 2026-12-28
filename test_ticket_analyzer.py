# Import the project data and reusable functions.
from ticket_analyzer import (
    SAMPLE_TICKETS,
    normalize_words,
    prepare_ticket,
    build_report
)


# Verify case normalization and punctuation replacement.
assert normalize_words("  LOGIN,error!  ") == ["login", "error"]

# Verify punctuation-only input is empty.
assert normalize_words("...") == []

# Verify repeated words remain present.
assert normalize_words("ERROR error") == ["error", "error"]


# Verify missing required text is rejected.
assert prepare_ticket({
    "id": "A",
    "team": " Billing "
}) is None

# Verify valid fields are cleaned correctly.
assert prepare_ticket({
    "id": " A ",
    "team": " Billing ",
    "text": "OK"
}) == ("A", "billing", ["ok"])


# Verify non-dictionary input is rejected.
assert prepare_ticket(None) is None


# Generate the complete sample report.
report = build_report(SAMPLE_TICKETS)

# Confirm accepted records preserve their original order.
assert report["accepted_ids"] == [
    "T-101", "T-102", "T-103", "T-107"
]

# Confirm duplicate detection works.
assert report["duplicate_ids"] == ["T-101"]

# Confirm the invalid row positions.
assert report["rejected_rows"] == [5, 6, 7, 8]

# Verify the exact expected word frequencies.
assert report["word_counts"] == {
    "login": 3,
    "error": 3,
    "failed": 2,
    "payment": 3,
    "slow": 1,
    "delayed": 1
}

# Verify the exact expected team statistics.
assert report["teams"] == {
    "authentication": {
        "tickets": 2,
        "with_error": 2
    },
    "billing": {
        "tickets": 2,
        "with_error": 1
    }
}

# Verify the total number of processed word occurrences.
assert sum(report["word_counts"].values()) == 13

# Verify that every original row is accounted for.
assert (
    len(report["accepted_ids"])
    + len(report["duplicate_ids"])
    + len(report["rejected_rows"])
    == len(SAMPLE_TICKETS)
)

# Verify that empty input produces an empty report.
assert build_report([]) == {
    "accepted_ids": [],
    "duplicate_ids": [],
    "rejected_rows": [],
    "word_counts": {},
    "teams": {}
}

# Verify that an invalid first occurrence does not block
# a later valid record with the same identifier.
assert build_report([
    {"id": "A", "team": "IT", "text": ""},
    {"id": "A", "team": "IT", "text": "error error"},
    {"id": "A", "team": "IT", "text": "ignored"}
]) == {
    "accepted_ids": ["A"],
    "duplicate_ids": ["A"],
    "rejected_rows": [1],
    "word_counts": {"error": 2},
    "teams": {
        "it": {
            "tickets": 1,
            "with_error": 1
        }
    }
}

# Display success only if all preceding assertions passed.
print("All checks passed.")