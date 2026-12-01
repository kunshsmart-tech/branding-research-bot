from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import random
import os
import json

app = FastAPI()

# =========================
# STATIC + TEMPLATES
# =========================

if not os.path.exists("static"):
    os.makedirs("static")

if not os.path.exists("templates"):
    os.makedirs("templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# =========================
# SAMPLE REVIEWS
# =========================

sample_reviews = [

    "Trusted hospital with clean facilities",
    "Very professional doctors and friendly staff",
    "Waiting time was too long",
    "Good cleanliness and fast service",
    "Online support is very slow",
    "Helpful and supportive staff",
    "Pricing feels expensive",
    "Fast response from reception",
    "Professional management and trusted doctors",
    "Bad online response from support team"

]

# =========================
# REVIEW ANALYSIS
# =========================

positive_keywords = {
    "Trust": ["trusted", "reliable", "professional"],
    "Fast Service": ["quick", "fast", "speed"],
    "Staff Behavior": ["friendly", "helpful", "supportive"],
    "Cleanliness": ["clean", "hygiene", "maintained"]
}

negative_keywords = {
    "Waiting Time": ["delay", "waiting", "slow"],
    "Poor Support": ["bad support", "unresponsive", "ignored"],
    "Pricing": ["expensive", "costly", "overpriced"],
    "Online Response": ["no reply", "late reply", "not responding"]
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


# =========================
# ADVERTISING ANALYSIS
# =========================

def analyze_advertising(company_name):

    platforms = [

        "Google Ads",
        "Instagram Promotions",
        "Facebook Ads",
        "YouTube Ads",
        "Influencer Marketing",
        "PR Campaigns"

    ]

    results = []

    for platform in platforms:

        results.append({

            "platform": platform,

            "strength": random.choice([
                "High",
                "Moderate",
                "Low"
            ])

        })

    return results


# =========================
# COMPANY GENERATOR
# =========================

def generate_companies(search_type, city, count):

    companies = []

    for i in range(count):

        company = {

            "name": f"{search_type} {i+1}",

            "rank": i + 3,

            "rating": round(
                random.uniform(3.5, 4.9),
                1
            ),

            "reviews": random.randint(
                100,
                5000
            ),

            "score": random.randint(
                40,
                95
            ),

            "sov": random.randint(
                10,
                80
            ),

            "pr_mentions": random.randint(
                1,
                10
            )

        }

        companies.append(company)

    return companies


# =========================
# HOME PAGE
# =========================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(

        "index.html",

        {

            "request": request

        }

    )


# =========================
# GENERATE REPORTS
# =========================

@app.post("/generate", response_class=HTMLResponse)
async def generate(

    request: Request,

    city: str = Form(...),

    search_type: str = Form(...),

    company_count: int = Form(...)

):

    companies = generate_companies(

        search_type,
        city,
        company_count

    )

    reports = []

    for company in companies:

        review_analysis = analyze_reviews(
            sample_reviews
        )

        advertising_analysis = analyze_advertising(
            company["name"]
        )

        recommendations = [

            "Improve Google review acquisition strategy",

            "Run local PR campaigns and media features",

            "Increase Instagram and Facebook branding activity",

            "Collaborate with influencers for visibility",

            "Optimize local SEO and Google Business profile",

            "Run Google Ads for local visibility growth"

        ]

        report = {

            "city": city,

            "search_type": search_type,

            "company": company,

            "all_companies": companies,

            "recommendations": recommendations,

            "review_analysis": review_analysis,

            "advertising_analysis": advertising_analysis

        }

        reports.append(report)

    return templates.TemplateResponse(

        "reports_list.html",

        {

            "request": request,

            "reports": reports

        }

    )


# =========================
# SINGLE REPORT PAGE
# =========================

@app.get("/report/{company_name}", response_class=HTMLResponse)
async def report_page(

    request: Request,

    company_name: str

):

    companies = generate_companies(
        "Business",
        "Pune",
        5
    )

    company = companies[0]

    review_analysis = analyze_reviews(
        sample_reviews
    )

    advertising_analysis = analyze_advertising(
        company_name
    )

    recommendations = [

        "Increase PR visibility in local media",

        "Improve review management and response rate",

        "Run targeted Instagram advertising campaigns",

        "Improve local SEO optimization",

        "Focus on influencer and video marketing"

    ]

    report = {

        "city": "Pune",

        "search_type": "Business",

        "company": company,

        "all_companies": companies,

        "recommendations": recommendations,

        "review_analysis": review_analysis,

        "advertising_analysis": advertising_analysis

    }

    return templates.TemplateResponse(

        "report.html",

        {

            "request": request,

            "report": report

        }

    )