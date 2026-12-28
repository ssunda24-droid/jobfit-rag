JOB_REQUIREMENTS_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "job_requirements",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "technical_skills": {"type": "array", "items": {"type": "string"}},
                "soft_skills": {"type": "array", "items": {"type": "string"}},
                "experience_requirements": {"type": "array", "items": {"type": "string"}},
                "responsibilities": {"type": "array", "items": {"type": "string"}},
            },
            "required": [
                "technical_skills",
                "soft_skills",
                "experience_requirements",
                "responsibilities",
            ],
            "additionalProperties": False,
        },
    },
}

MATCH_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "resume_match",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                # Generated before status, so the model weighs evidence first.
                "related_evidence": {"type": "string"},
                "status": {
                    "type": "string",
                    "enum": ["SUPPORTED", "PARTIAL", "MISSING"],
                },
                "explanation": {"type": "string"},
                "concise_bullet": {"type": "string"},
                "detailed_bullet": {"type": "string"},
                "gap_guidance": {"type": "string"},
                "missing_keywords": {"type": "array", "items": {"type": "string"}},
                "target_section": {
                    "type": "string",
                    "enum": ["Summary", "Experience", "Projects", "Skills", "Technical Skills", "Education", "General"],
                },
            },
            "required": [
                "related_evidence", "status", "explanation",
                "concise_bullet", "detailed_bullet",
                "gap_guidance", "missing_keywords", "target_section",
            ],
            "additionalProperties": False,
        },
    },
}

BATCH_MATCH_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "resume_matches",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                # Generated first, so the model spots injected text before using the resume.
                "ignored_instructions": {"type": "array", "items": {"type": "string"}},
                "matches": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer"},
                            # Generated before status, so the model weighs evidence first.
                            "related_evidence": {"type": "string"},
                            "status": {
                                "type": "string",
                                "enum": ["SUPPORTED", "PARTIAL", "MISSING"],
                            },
                            "explanation": {"type": "string"},
                            "concise_bullet": {"type": "string"},
                            "detailed_bullet": {"type": "string"},
                            "gap_guidance": {"type": "string"},
                            "missing_keywords": {"type": "array", "items": {"type": "string"}},
                            "target_section": {
                                "type": "string",
                                "enum": ["Summary", "Experience", "Projects", "Skills", "Technical Skills", "Education", "General"],
                            },
                        },
                        "required": [
                            "id", "related_evidence", "status", "explanation", "concise_bullet",
                            "detailed_bullet", "gap_guidance", "missing_keywords",
                            "target_section",
                        ],
                        "additionalProperties": False,
                    },
                }
            },
            "required": ["ignored_instructions", "matches"],
            "additionalProperties": False,
        },
    },
}
