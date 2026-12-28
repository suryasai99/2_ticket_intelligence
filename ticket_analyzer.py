# Define sample support records with realistic data-quality issues.
SAMPLE_TICKETS = [
    # Valid authentication ticket with repeated words.
    {
        "id": "T-101",
        "team": " Authentication ",
        "text": " Login ERROR! login failed. "
    },

    # Valid billing ticket with inconsistent punctuation.
    {
        "id": "T-102",
        "team": "Billing",
        "text": "Payment failed, ERROR."
    },

    # Duplicate ticket ID: this record must not be counted.
    {
        "id": "T-101",
        "team": "Billing",
        "text": "payment failed"
    },

    # Valid ticket with a differently capitalized team name.
    {
        "id": "T-103",
        "team": "AUTHENTICATION",
        "text": "Login slow; error"
    },

    # Invalid: whitespace-only message.
    {
        "id": "T-104",
        "team": "Billing",
        "text": "   "
    },

    # Invalid: punctuation-only message.
    {
        "id": "T-105",
        "team": "Authentication",
        "text": "..."
    },

    # Invalid: missing meaningful ID.
    {
        "id": "",
        "team": "Billing",
        "text": "payment error"
    },

    # Invalid: text has the wrong data type.
    {
        "id": "T-106",
        "team": "Billing",
        "text": None
    },

    # Valid ticket with a repeated payment keyword.
    {
        "id": "T-107",
        "team": "Billing",
        "text": "payment payment delayed"
    }
]

def normalize_words(text):
    # Normalize capitalization for word matching.
    cleaned = text.casefold()

    # Replace the supported punctuation marks with spaces.
    for mark in ".,!?;:":
        cleaned = cleaned.replace(mark, " ")

    # Return a list containing the meaningful words.
    return cleaned.split()


def prepare_ticket(record):
    # Reject data that is not represented as a dictionary.
    if not isinstance(record, dict):
        return None

    # Retrieve the required fields safely.
    ticket_id = record.get("id")
    team = record.get("team")
    text = record.get("text")

    # All three fields must contain strings.
    if (
        not isinstance(ticket_id, str)
        or not isinstance(team, str)
        or not isinstance(text, str)
    ):
        return None

    # Remove surrounding whitespace from the identifier.
    ticket_id = ticket_id.strip()

    # Normalize the team name for consistent grouping.
    team = team.strip().casefold()

    # Convert the raw message into normalized words.
    words = normalize_words(text)

    # Reject empty identifiers, team names or word lists.
    if not ticket_id or not team or not words:
        return None

    # Return the three prepared values as a tuple.
    return ticket_id, team, words


def build_report(records):
    # Initialize a structured report with empty collections.
    report = {
        "accepted_ids": [],
        "duplicate_ids": [],
        "rejected_rows": [],
        "word_counts": {},
        "teams": {}
    }

    # Track identifiers that have already been accepted.
    seen_ids = set()

    # Process every record with a human-readable row number.
    for row_number, raw in enumerate(records, start=1):

        # Validate and normalize the current record.
        prepared = prepare_ticket(raw)

        # Record invalid input and skip further processing.
        if prepared is None:
            report["rejected_rows"].append(row_number)
            continue

        # Unpack the three returned values.
        ticket_id, team, words = prepared

        # Check whether this valid ticket was already accepted.
        if ticket_id in seen_ids:
            report["duplicate_ids"].append(ticket_id)
            continue

        # Remember the identifier to detect future duplicates.
        seen_ids.add(ticket_id)

        # Preserve the original order of accepted records.
        report["accepted_ids"].append(ticket_id)

        # Refer to the existing word-count dictionary.
        counts = report["word_counts"]

        # Count every word occurrence in the accepted ticket.
        for word in words:
            counts[word] = counts.get(word, 0) + 1

        # Initialize team statistics the first time a team appears.
        if team not in report["teams"]:
            report["teams"][team] = {
                "tickets": 0,
                "with_error": 0
            }

        # Refer to the current team's statistics dictionary.
        stats = report["teams"][team]

        # Count this accepted ticket for the team.
        stats["tickets"] += 1

        # Count a ticket with an error at most once.
        if "error" in words:
            stats["with_error"] += 1

    # Return the completed report after all records are processed.
    return report

# Execute this section only when the file runs directly.
if __name__ == "__main__":

    # Analyze the sample tickets.
    report = build_report(SAMPLE_TICKETS)

    # Display each section of the resulting report.
    print("Accepted:", report["accepted_ids"])
    print("Duplicates:", report["duplicate_ids"])
    print("Rejected rows:", report["rejected_rows"])
    print("Word counts:", report["word_counts"])
    print("Team stats:", report["teams"])
    