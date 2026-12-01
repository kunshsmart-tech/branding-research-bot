def calculate_score(company):
    website_score = company.get("website_score", 50)

    rating = company.get("rating", 0) or 0
    reviews = company.get("reviews", 0) or 0
    pr_count = company.get("pr_count", 0) or 0
    feedback_count = company.get("feedback_count", 0) or 0
    rank = company.get("rank", 10)

    rating_score = min((rating / 5) * 100, 100) if rating else 40
    review_score = min((reviews / 500) * 100, 100)
    pr_score = min(pr_count * 18, 100)
    feedback_score = min(feedback_count * 15, 100)
    rank_score = max(100 - (rank * 8), 25)

    final_score = (
        rating_score * 0.20 +
        review_score * 0.20 +
        website_score * 0.20 +
        pr_score * 0.15 +
        feedback_score * 0.10 +
        rank_score * 0.15
    )

    return round(final_score)


def calculate_sov(company_score, total_score):
    if total_score == 0:
        return 0

    return round((company_score / total_score) * 100, 2)