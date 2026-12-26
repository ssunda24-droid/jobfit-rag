def calculate_score(statuses):
    """Return the match score (0-100): SUPPORTED = 1, PARTIAL = 0.5, MISSING = 0."""
    if not statuses:
        return 0
    supported = statuses.count("SUPPORTED")
    partial = statuses.count("PARTIAL")
    return (supported + 0.5 * partial) / len(statuses) * 100
