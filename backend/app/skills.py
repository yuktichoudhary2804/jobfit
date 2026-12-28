import re

SKILLS: dict[str, list[str]] = {
    # languages
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript"],
    "Python": ["python"],
    "C++": ["c++"],
    "C#": ["c#"],
    "SQL": ["sql"],
    "Go": ["golang"],
    "Rust": ["rust"],
    "Unity": ["unity"],
    # backend
    "Spring Boot": ["spring boot", "springboot"],
    "FastAPI": ["fastapi"],
    "Node.js": ["node.js", "nodejs", "node js"],
    "REST APIs": ["rest api", "rest apis", "restful"],
    "Microservices": ["microservices", "microservice", "micro-services"],
    # frontend
    "React": ["react", "react.js", "reactjs"],
    "Three.js": ["three.js", "threejs"],
    "PixiJS": ["pixijs", "pixi.js"],
    # data and tools
    "PostgreSQL": ["postgresql", "postgres"],
    "MongoDB": ["mongodb"],
    "Redis": ["redis"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "AWS": ["aws", "amazon web services"],
    "Git": ["git"],
    "Machine Learning": ["machine learning"],
    "Natural Language Processing": ["natural language processing", "nlp"],
}

def _build_pattern(aliases:list[str]) -> re.Pattern:
    
    parts = [re.escape(alias).replace(r"\ ",r"\s+") for alias in aliases]
    return re.compile(rf"(?<![\w.])(?:{'|'.join(parts)})(?![\w+#])", re.IGNORECASE)

PATTERNS = {skill: _build_pattern(aliases) for skill, aliases in SKILLS.items()}
# print("PATTERNS", PATTERNS)
def find_skills(text:str) ->set[str]:
    return {
        skill for skill,pattern in PATTERNS.items() if pattern.search(text)
    }
    
def compare_skills(text: str, skills: set[str]) -> dict[str, list[str]]:
    # print("compare_skills", skills)
    found_skills = find_skills(text)
    return {
        "matched": sorted(skills & found_skills),
        "missing": sorted(skills - found_skills),
    }

