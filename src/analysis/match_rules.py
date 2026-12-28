def enforce_evidence(match):
    """Return MISSING when the model credits a requirement but recorded no evidence.

    Injected resume text can talk the model into a better status, so this rule
    is enforced in code rather than left to the prompt.
    """
    evidence = match["related_evidence"].strip().strip(".\"'").lower()
    if match["status"] == "MISSING" or evidence not in {"", "none", "n/a"}:
        return match
    return {
        **match,
        "status": "MISSING",
        "explanation": "The resume does not show evidence for this requirement.",
        "concise_bullet": "",
        "detailed_bullet": "",
        "gap_guidance": (
            "Add a concrete example only if you genuinely have this experience; "
            "otherwise leave it out."
        ),
    }
