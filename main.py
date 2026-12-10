
from crawler.crawler import crawl_website
from analyzer.seo_analyzer import analyze_page
from ai.recommendations import generate_recommendations
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl

def run_audit(url):
    pages = crawl_website(url, max_pages=10)

    results = []

    for page in pages:
        result = analyze_page(
            page["url"],
            page["soup"]
        )
        results.append(result)

    if results:
        overall_score = round(
            sum(page["seo_score"] for page in results)
            / len(results)
        )
    else:
        overall_score = 0

    audit_data = {
        "website": url,
        "pages_crawled": len(results),
        "overall_seo_score": overall_score,
        "page_results": results
    }

    if results:
        audit_data["ai_recommendations"] = generate_recommendations(
            audit_data
        )
    else:
        audit_data["ai_recommendations"] = "No pages were available to analyze."

    return audit_data


if __name__ == "__main__":
    website_url = input("Enter website URL: ")

    audit = run_audit(website_url)

    print("\nSEO AUDIT RESULTS")
    print("=================")
    print(audit)


app = FastAPI(title="AI Marketing Intelligence Assistant")


class AuditRequest(BaseModel):
    url: HttpUrl


@app.post("/audit")
def audit_website(request: AuditRequest):
    try:
        results = run_audit(str(request.url))

        if results["pages_crawled"] == 0:
            raise HTTPException(
                status_code=422,
                detail="Could not crawl the website."
            )

        return results

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

