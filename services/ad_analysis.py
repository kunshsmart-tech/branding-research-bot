import random


def analyze_advertising(company_name):

    ad_platforms = [
        "Google Ads",
        "Instagram Promotions",
        "Facebook Ads",
        "YouTube Ads",
        "Influencer Marketing",
        "PR Campaigns"
    ]

    analysis = []

    for platform in ad_platforms:

        strength = random.choice([
            "High",
            "Moderate",
            "Low"
        ])

        analysis.append({
            "platform": platform,
            "strength": strength
        })

    return analysis