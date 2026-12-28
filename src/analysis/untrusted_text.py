import re

RESUME_START = "<<<RESUME_START>>>"
RESUME_END = "<<<RESUME_END>>>"
JOB_START = "<<<JOB_START>>>"
JOB_END = "<<<JOB_END>>>"
_FORGED_MARKER = re.compile(r"<+\s*(?:RESUME|JOB)[\s_]*(?:START|END)\s*>+", re.IGNORECASE)


def _wrap(text, start, end):
    """Mark text as untrusted data, neutralizing any forged markers in it."""
    # Substitute text rather than deleting, so nested markers cannot re-form.
    safe_text = _FORGED_MARKER.sub("[marker removed]", text)
    return f"{start}\n{safe_text}\n{end}"


def wrap_resume(text):
    return _wrap(text, RESUME_START, RESUME_END)


def wrap_job(text):
    return _wrap(text, JOB_START, JOB_END)
