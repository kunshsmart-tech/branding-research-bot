positive_keywords = {
    "trust": ["trusted", "reliable", "professional"],
    "fast service": ["quick", "fast", "speed"],
    "staff behavior": ["friendly", "helpful", "supportive"],
    "cleanliness": ["clean", "hygiene", "maintained"]
}

negative_keywords = {
    "waiting time": ["delay", "waiting", "slow"],
    "poor support": ["bad support", "unresponsive", "ignored"],
    "pricing": ["expensive", "costly", "overpriced"],
    "online response": ["no reply", "late reply", "not responding"]
}


def analyze_reviews(reviews):

    positive_themes = {}
    negative_themes = {}

    combined_reviews = " ".join(reviews).lower()

    for theme, words in positive_keywords.items():

        count = 0

        for word in words:
            count += combined_reviews.count(word)

        positive_themes[theme] = count

    for theme, words in negative_keywords.items():

        count = 0

        for word in words:
            count += combined_reviews.count(word)

        negative_themes[theme] = count

    sorted_positive = sorted(
        positive_themes.items(),
        key=lambda x: x[1],
        reverse=True
    )

    sorted_negative = sorted(
        negative_themes.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return {
        "positive": sorted_positive,
        "negative": sorted_negative
    }