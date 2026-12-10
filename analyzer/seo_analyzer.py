import json
import requests
from urllib.parse import urljoin, urlparse
def analyze_title_and_meta(soup):
    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    meta_tag = soup.find(
        "meta",
        attrs={"name": "description"}
    )
    description = (
        meta_tag.get("content", "").strip()
        if meta_tag else ""
    )

    return {
        "title": {
            "text": title,
            "length": len(title),
            "present": bool(title),
            "length_ok": 30 <= len(title) <= 60
        },
        "meta_description": {
            "text": description,
            "length": len(description),
            "present": bool(description),
            "length_ok": 70 <= len(description) <= 160
        }
    }

def analyze_h1(soup):
    h1_tags = soup.find_all("h1")
    headings = [
        heading.get_text(strip=True)
        for heading in h1_tags
    ]

    return {
        "count": len(headings),
        "headings": headings,
        "has_h1": len(headings) > 0,
        "exactly_one_h1": len(headings) == 1
    }

def analyze_canonical(soup):
    canonical_tag = soup.find(
        "link",
        attrs={"rel": lambda value: value and "canonical" in value}
    )

    canonical_url = (
        canonical_tag.get("href", "").strip()
        if canonical_tag else ""
    )

    return {
        "present": bool(canonical_url),
        "url": canonical_url,
        "valid": canonical_url.startswith(("http://", "https://"))
    }


def analyze_structured_data(soup):
    scripts = soup.find_all(
        "script",
        attrs={"type": "application/ld+json"}
    )

    valid_items = []
    invalid_count = 0

    for script in scripts:
        try:
            data = json.loads(script.string or script.get_text())
            valid_items.append(data)
        except (json.JSONDecodeError, TypeError):
            invalid_count += 1

    return {
        "present": len(scripts) > 0,
        "count": len(scripts),
        "valid_count": len(valid_items),
        "invalid_count": invalid_count,
        "data": valid_items
    }


def analyze_broken_links(page_url, soup):
    broken_links = []
    checked_links = set()

    domain = urlparse(page_url).netloc

    for link in soup.find_all("a", href=True):
        target_url = urljoin(page_url, link["href"])
        parsed_url = urlparse(target_url)

        if parsed_url.netloc != domain:
            continue

        if target_url in checked_links:
            continue

        checked_links.add(target_url)

        try:
            response = requests.get(
                target_url,
                timeout=10,
                headers={"User-Agent": "SEOAuditBot/1.0"}
            )

            if response.status_code >= 400:
                broken_links.append({
                    "url": target_url,
                    "status_code": response.status_code
                })

        except requests.RequestException:
            broken_links.append({
                "url": target_url,
                "status_code": "Request failed"
            })

    return {
        "checked_count": len(checked_links),
        "broken_count": len(broken_links),
        "broken_links": broken_links
    }

def analyze_page(page_url, soup):
    title_meta = analyze_title_and_meta(soup)
    h1 = analyze_h1(soup)
    canonical = analyze_canonical(soup)
    structured_data = analyze_structured_data(soup)
    broken_links = analyze_broken_links(page_url, soup)
    score = 0

    if (
        title_meta["title"]["present"]
        and title_meta["title"]["length_ok"]
        and title_meta["meta_description"]["present"]
        and title_meta["meta_description"]["length_ok"]
    ):
        score += 20

    if h1["exactly_one_h1"]:
        score += 20

    if canonical["present"] and canonical["valid"]:
        score += 20

    if (
        structured_data["present"]
        and structured_data["invalid_count"] == 0
    ):
        score += 20

    if broken_links["broken_count"] == 0:
        score += 20

    return {
        "url": page_url,
        "seo_score": score,
        "title_meta": title_meta,
        "h1_analysis": h1,
        "canonical_analysis": canonical,
        "structured_data": structured_data,
        "broken_links": broken_links
    }

