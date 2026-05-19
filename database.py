GITHUB_RESOURCES = {
    "machine learning": [
        "• [Alexu System Design Interview](https://github.com/alexxu21/system-design-interview)",
        "• [Khangwong / Machine Learning Interview Resource](https://github.com/khangwong/machine-learning-interview)"
    ],
    "software engineer": [
        "• [Donnemartin / System Design Primer](https://github.com/donnemartin/system-design-primer)",
        "• [Jwasham / Coding Interview University](https://github.com/jwasham/coding-interview-university)"
    ],
    "default": [
        "• [Tech Interview Handbook](https://github.com/yangshun/tech-interview-handbook)",
        "• [System Design Primer](https://github.com/donnemartin/system-design-primer)"
    ]
}

def fetch_curated_links(role: str) -> list:
    role_lower = role.lower()
    if "machine learning" in role_lower or "ml" in role_lower:
        return GITHUB_RESOURCES["machine learning"]
    elif "software" in role_lower or "swe" in role_lower or "developer" in role_lower:
        return GITHUB_RESOURCES["software engineer"]
    return GITHUB_RESOURCES["default"]