**AI Marketing Intelligence Assistant**

**About the Project**

The AI Marketing Intelligence Assistant is a Python-based application that helps website owners understand how their websites are performing from an SEO point of view.

It scans a website, checks for common SEO issues, calculates an overall SEO score and uses AI to suggest practical ways to improve the website.

The aim is to make basic SEO analysis easier to understand, even for people who do not have much technical knowledge.

**What Can This Project Do?**

- **Scan websites:** Visits internal pages and collects information from them.
- **Check SEO elements:** Looks at page titles, meta descriptions, H1 headings, canonical tags and structured data.
- **Find broken links:** Checks internal links and reports links that return errors.
- **Calculate an SEO score:** Gives each audited page a score out of 100 using the project's own scoring rules.
- **Generate AI suggestions:** Creates a 7-day action plan with suggestions arranged by priority.
- **Display results:** Shows audit results through a simple web dashboard.
- **Provide an API:** Allows other applications to submit a website URL and receive SEO audit results.

**How the SEO Score Works**

The application uses its own rule-based scoring system. Each of the five SEO checks can contribute up to 20 points, giving a maximum score of 100.

The score is calculated by Python using the audit results. AI is not used to calculate the score.

This is a project-specific SEO score. It is not an official Google SEO score or a Google ranking measurement.

The structured data check currently looks for JSON-LD scripts and checks whether their contents can be parsed as JSON. It does not perform a complete schema validation or check whether the website qualifies for Google's rich results.

**Technologies Used**

- **Python:** Main programming language.
- **BeautifulSoup:** Extracts information from website HTML.
- **Requests:** Accesses websites and checks internal links.
- **FastAPI:** Creates the API.
- **Streamlit:** Builds the dashboard.
- **Groq API:** Generates AI-powered SEO recommendations.
- **Pytest:** Tests the application.

**Project Folder Structure**

```text
ai-marketing-intelligence/
│
├── ai/
│   └── recommendations.py
│
├── analyzer/
│   ├── __init__.py
│   └── seo_analyzer.py
│
├── crawler/
│   ├── __init__.py
│   └── crawler.py
│
├── tests/
│   └── test_analyzer.py
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── RESULTS.md
├── DECISIONS.md
└── AI_USAGE.md
```

**How to Run the Project**

Follow these steps to run the application on your computer.

**1. Download the project**

Open a terminal and run:

```bash
git clone https://github.com/Dhushyanthi-06/ai-marketing-intelligence.git
```

**2. Open the project folder**

```bash
cd ai-marketing-intelligence
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install the required packages**

```bash
pip install -r requirements.txt
```

**6. Set up the Groq API key**

Create a file named `.env` in the main project folder.

Add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

Keep this file private. Do not upload it to GitHub.

**Starting the Application**

The application uses two terminals.

**First terminal – Start the backend**

```bash
python -m uvicorn main:app --reload
```

**Second terminal – Start the dashboard**

```bash
python -m streamlit run app.py
```

Once Streamlit starts, open this address in your browser:

http://localhost:8501

Enter a website URL and click **Analyze Website** to see the results.

**API Information**

The project also provides an API through FastAPI.

**API endpoint**

```text
POST http://127.0.0.1:8000/audit
```

Example input:

```json
{
  "url": "https://example.com"
}
```

The API returns the SEO score, page analysis results and AI-generated recommendations in JSON format.

To explore and test the API, open:

http://127.0.0.1:8000/docs

**Running the Tests**

Automated tests are included to check important parts of the SEO analysis.

Run this command from the project folder:

```bash
python -m pytest -q
```

**Current Limitations**

This project is a working prototype, so it has some limitations:

- It crawls a maximum of 10 pages per website.
- It checks five selected SEO metrics.
- It does not currently analyze backlinks or keyword rankings.
- It does not evaluate mobile responsiveness or page speed.
- Structured data checking is limited to JSON-LD parsing.
- AI recommendations require a working Groq API key and an internet connection.

**Final Note**

Building this project helped me understand how website crawling, SEO analysis, Python APIs and AI can be combined into one application.

The goal was to create a simple tool that not only identifies SEO problems but also helps users understand what they can do to improve their websites.
