def build_report_data(company, top_companies, all_companies, city, search_type):
    top_competitor = top_companies[0] if top_companies else None

    rating_gap = 0
    review_gap = 0

    if top_competitor:
        rating_gap = round((top_competitor.get("rating", 0) or 0) - (company.get("rating", 0) or 0), 2)
        review_gap = (top_competitor.get("reviews", 0) or 0) - (company.get("reviews", 0) or 0)

    positive_points = [
        "Visible in local search results.",
        "Has basic online presence through maps/listings.",
        "Can improve ranking further with stronger branding, PR, and review strategy."
    ]

    negative_points = [
        "Lower ranking compared to top listed competitors.",
        "Lower Share of Voice compared to stronger local brands.",
        "Needs stronger PR visibility and local media mentions.",
        "Needs better trust-building assets like testimonials, awards, case studies, and review campaigns.",
        "Website and content presence may require improvement."
    ]

    recommendations = [
        "Improve Google Business Profile with updated photos, services, posts, FAQs, and accurate business details.",
        "Increase review count through a structured customer feedback campaign.",
        f"Create local SEO pages targeting '{search_type} in {city}' and related search terms.",
        "Publish educational blogs, guides, and service-specific content.",
        "Run PR activities such as local news coverage, award mentions, events, sponsorships, and collaborations.",
        "Get listed on trusted local directories and industry platforms.",
        "Build brand trust using testimonials, case studies, certifications, and success stories.",
        "Improve social media consistency across Instagram, Facebook, LinkedIn, and Google posts.",
        "Track competitor PR activities and replicate successful campaigns with better positioning.",
        "Improve website speed, mobile experience, and contact conversion flow."
    ]

    return {
        "company": company,
        "city": city,
        "search_type": search_type,
        "top_companies": top_companies,
        "all_companies": all_companies,
        "top_competitor": top_competitor,
        "rating_gap": rating_gap,
        "review_gap": review_gap,
        "positive_points": positive_points,
        "negative_points": negative_points,
        "recommendations": recommendations,
    }