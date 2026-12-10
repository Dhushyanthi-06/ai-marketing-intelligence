
from bs4 import BeautifulSoup
from types import SimpleNamespace

from analyzer.seo_analyzer import (
    analyze_title_and_meta,
    analyze_h1,
    analyze_canonical,
    analyze_structured_data,
    analyze_broken_links
)


def test_title_and_meta():
    soup = BeautifulSoup("""
    <html>
        <head>
            <title>Example Website for SEO Testing</title>
            <meta name="description"
            content="This is a sample description for SEO testing purposes.">
        </head>
    </html>
    """, "html.parser")

    result = analyze_title_and_meta(soup)

    assert result["title"]["present"] is True
    assert result["meta_description"]["present"] is True


def test_h1():
    soup = BeautifulSoup("<h1>Welcome</h1>", "html.parser")

    result = analyze_h1(soup)

    assert result["has_h1"] is True
    assert result["exactly_one_h1"] is True


def test_canonical():
    soup = BeautifulSoup(
        '<link rel="canonical" href="https://example.com/">',
        "html.parser"
    )

    result = analyze_canonical(soup)

    assert result["present"] is True
    assert result["valid"] is True


def test_structured_data():
    soup = BeautifulSoup("""
    <script type="application/ld+json">
    {"@context": "https://schema.org", "@type": "WebPage"}
    </script>
    """, "html.parser")

    result = analyze_structured_data(soup)

    assert result["present"] is True
    assert result["valid_count"] == 1
    assert result["invalid_count"] == 0


def test_broken_links(monkeypatch):
    soup = BeautifulSoup(
        '<a href="/missing">Missing page</a>',
        "html.parser"
    )

    def mock_get(*args, **kwargs):
        return SimpleNamespace(status_code=404)

    monkeypatch.setattr(
        "analyzer.seo_analyzer.requests.get",
        mock_get
    )

    result = analyze_broken_links(
        "https://example.com/",
        soup
    )

    assert result["broken_count"] == 1
    assert result["broken_links"][0]["status_code"] == 404
