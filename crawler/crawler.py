
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


def crawl_website(start_url, max_pages=10):
    visited = set()
    pages = []
    to_visit = [start_url]

    domain = urlparse(start_url).netloc

    while to_visit and len(visited) < max_pages:
        current_url = to_visit.pop(0)

        if current_url in visited:
            continue

        try:
            response = requests.get(
                current_url,
                timeout=10,
                headers={"User-Agent": "SEOAuditBot/1.0"}
            )

            visited.add(current_url)

            if response.status_code >= 400:
                continue

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            pages.append({
                "url": current_url,
                "status_code": response.status_code,
                "html": response.text,
                "soup": soup
            })

            for link in soup.find_all("a", href=True):
                absolute_url = urljoin(
                    current_url,
                    link["href"]
                )

                parsed_url = urlparse(absolute_url)

                if (
                    parsed_url.scheme in ["http", "https"]
                    and parsed_url.netloc == domain
                    and absolute_url not in visited
                    and absolute_url not in to_visit
                ):
                    to_visit.append(absolute_url)

        except requests.RequestException as error:
            print(f"Error crawling {current_url}: {error}")

    return pages
