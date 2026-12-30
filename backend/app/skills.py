import re
from app.skills_data import SKILL_GROUPS, AMBIGUOUS_NAMES, IMPLIES

def _build_pattern(name: str, aliases: list[str]) -> re.Pattern:
    words = aliases if name in AMBIGUOUS_NAMES else [name, *aliases]
    parts = [re.escape(word).replace(r"\ ", r"\s+") for word in words]
    return re.compile(rf"(?<![\w.])(?:{'|'.join(parts)})(?![\w+#])", re.IGNORECASE)

PATTERNS = {
    name: _build_pattern(name, aliases)
    for group in SKILL_GROUPS.values()
    for name, aliases in group.items()
}

# print("PATTERNS", PATTERNS)
def find_skills(text: str) -> set[str]:
    return {skill for skill, pattern in PATTERNS.items() if pattern.search(text)}
def add_implied(skills: set[str])->set[str]:
    return skills | {implied for skill in skills for implied in IMPLIES.get(skill, [])}    

def compare_skills(resume_text: str, jd_text: str) -> dict[str, list[str]]:
    resume_skills = add_implied(find_skills(resume_text))
    jd_skills = find_skills(jd_text)
    return {
        "matched": sorted(jd_skills & resume_skills),
        "missing": sorted(jd_skills - resume_skills),
    }

