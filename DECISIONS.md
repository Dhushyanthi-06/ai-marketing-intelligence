**Project Decisions – AI Marketing Intelligence Assistant**

**Introduction**

While building this project, I made decisions about the tools, features and approach to use. My aim was to keep the application simple, useful and easy to understand.

**1. Why I Chose Python**

I chose Python because it is beginner-friendly and has useful libraries for web scraping, data analysis, API development and AI integration.

**2. Why I Used BeautifulSoup and Requests**

I used Requests to access website pages and BeautifulSoup to extract information from the HTML content. These tools helped me collect the information needed for the SEO audit.

**3. Why I Selected These Five SEO Metrics**

I decided to check five important SEO areas:

- Page titles and meta descriptions.
- H1 headings.
- Canonical tags.
- Structured data.
- Broken internal links.

I selected these metrics because they help identify common technical and on-page SEO issues.

**4. How the SEO Score Is Calculated**

I decided to calculate the SEO score using Python instead of AI. Each of the five SEO checks can contribute up to 20 points, making the maximum score 100.

For the broken-link check, points are awarded only when at least one internal link has been checked and none of the checked links are broken. If no internal links are checked, those points are not awarded.

This makes the scoring process more meaningful because the application does not assume that links are working when none have actually been checked.

The score is based on the project's own rules and is not an official Google SEO score.

**5. Why I Used FastAPI and Streamlit**

I used FastAPI to create an API that accepts a website URL and returns the audit results.

I chose Streamlit to build a simple dashboard where users can enter a website URL and view the results without needing to use the API directly.

**6. Why I Used Groq API**

I used the Groq API to generate an AI-powered 7-day SEO improvement plan. The AI uses the audit results to suggest practical improvements and arrange them by priority.

**7. Why I Used Pytest**

I used Pytest to check whether the main SEO analysis functions were working correctly. This helped me identify problems and verify that the tested functions behaved as expected.

**Conclusion**

These decisions helped me build a simple SEO auditing application by combining website crawling, Python-based analysis, API development and AI-powered recommendations.
