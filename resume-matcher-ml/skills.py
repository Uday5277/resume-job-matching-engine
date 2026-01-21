import re
SKILL_DB = {
    # Languages
    "python", "java", "javascript", "typescript", "c++", "c", "c#", "go", "rust", "php",
    # Frameworks
    "react", "angular", "vue", "next.js", "node.js", "express", "django", "flask", "spring boot",
    # Databases
    "postgresql", "mongodb", "mysql", "redis", "oracle", "cassandra", "firebase",
    # Cloud/DevOps
    "aws", "azure", "gcp", "docker", "kubernetes", "git", "jenkins", "terraform",
    # Specialties
    "machine learning", "data science", "nlp", "rest api", "graphql", "microservices"
}

def get_skills(text):
    found_skills = set()
    for skill in SKILL_DB:
        if re.search(r'\b' + re.escape(skill) + r'\b', text):
            found_skills.add(skill)
    return found_skills