import re

# name: (level, pattern). Level 1 = diploma, 2 = bachelor's, 3 = master's, 4 = PhD.
# The short forms BE, ME, BS and MS must be in capitals, so "be" and "me" don't match.
DEGREES: dict[str, tuple[int, str]] = {
    "Diploma": (1, r"(?i:diploma)"),
    "B.Tech": (2, r"(?i:b\.?\s?tech|bachelors? of technology)"),
    "B.E.": (2, r"B\.\s?E\b|BE(?=\s*(?:[/,(]|in\b))|(?i:bachelors? of engineering)"),
    "B.Sc / BS": (2, r"(?i:b\.?\s?sc|bachelors? of science)|B\.S\b|BS(?=\s*(?:[/,(]|in\b))"),
    "BCA": (2, r"(?i:bca|bachelors? of computer applications?)"),
    "Bachelor's degree": (2, r"(?i:bachelor['’]?s?\s+(?:degree|in\b)|undergraduate degree)"),
    "M.Tech": (3, r"(?i:m\.?\s?tech|masters? of technology)"),
    "M.E.": (3, r"M\.\s?E\b|ME(?=\s*(?:[/(]|in\b))|(?i:masters? of engineering)"),
    "M.Sc / MS": (3, r"(?i:m\.?\s?sc|masters? of science)|M\.S\b|MS(?=\s*(?:[/,(]|in\b))"),
    "MCA": (3, r"(?i:mca|masters? of computer applications?)"),
    "MBA": (3, r"(?i:mba|masters? of business administration)"),
    "Master's degree": (3, r"(?i:master['’]?s\s+(?:degree|in\b)|master\s+degree|postgraduate degree)"),
    "PhD": (4, r"(?i:ph\.?\s?d|doctorate)"),
}

FIELDS: dict[str, str] = {
    "Computer Science": r"computer\s+science|computer\s+engineering|\bcse?\b(?!\s*:)",
    "Information Technology": r"information\s+technology",
    "AI and ML": (
        r"artificial\s+intelligence|machine\s+learning"
        r"|ai\s*(?:&|and|/)\s*ml|aiml"
    ),
    "Data Science": r"data\s+science",
    "Software Engineering": r"software\s+engineering",
    "Electronics": r"electronics|\bece\b",
    "Game Development": r"game\s+(?:design|development|technology)",
    "Mathematics": r"mathematics",
}

DEGREE_PATTERNS = {
    name: (level, re.compile(rf"(?<!\w)(?:{pattern})(?!\w)"))
    for name, (level, pattern) in DEGREES.items()
}
FIELD_PATTERNS = {name: re.compile(p, re.IGNORECASE) for name, p in FIELDS.items()}


def find_degrees(text: str) -> dict[str, int]:
    return {name: level for name, (level, p) in DEGREE_PATTERNS.items() if p.search(text)}


def find_fields(text: str) -> list[str]:
    """Study fields, read only from the text just after a degree."""
    nearby = " ".join(
        text[match.start() : match.end() + 80]
        for _, pattern in DEGREE_PATTERNS.values()
        for match in pattern.finditer(text)
    )
    return [name for name, pattern in FIELD_PATTERNS.items() if pattern.search(nearby)]


def compare_education(resume_text: str, jd_text: str) -> dict:
    found = find_degrees(resume_text)
    required = find_degrees(jd_text)
    # "B.Tech / MCA" means any one of them, so compare with the lowest level.
    meets = None
    if required:
        meets = bool(found) and max(found.values()) >= min(required.values())
    return {
        "required": list(required),
        "found": list(found),
        "fields": find_fields(resume_text),
        "meets_requirement": meets,
    }