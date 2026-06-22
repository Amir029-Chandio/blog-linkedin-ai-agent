def review_post(post):

    issues = []

    if len(post) < 200:
        issues.append("Post is too short")

    if "#" not in post:
        issues.append("Missing hashtags")

    if "?" not in post:
        issues.append("No engagement hook detected")

    return {
        "score": 100 - len(issues) * 10,
        "issues": issues,
        "approved": len(issues) == 0
    }