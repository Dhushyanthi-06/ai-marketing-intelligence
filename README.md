AI Marketing Intelligence Assistant

About the Project

The AI Marketing Intelligence Assistant is a Python-based project that helps website owners understand how well their websites are performing from an SEO point of view.

The tool scans a website, checks for common SEO problems, calculates an overall SEO score, and uses AI to suggest practical ways to improve the website.

The main idea behind this project is to make SEO analysis easier, especially for people who may not have much technical knowledge.

What Can This Project Do?

- **Scan websites:** Visits internal pages and collects information from them.
- **Check SEO elements:** Looks at page titles, meta descriptions, headings, canonical tags and structured data.
- **Find broken links:** Checks internal links and reports links that return errors.
- **Calculate an SEO score:** Gives the website a score out of 100 based on the audit results.
- **Generate AI suggestions:** Creates a 7-day action plan with suggestions arranged by priority.
- **Display results:** Shows the audit results through a simple web dashboard.
- **Provide an API:** Allows other applications to send a website URL and receive SEO audit results.

Technologies Used

This project was built using:

- Python – Main programming language.
- BeautifulSoup – Used to extract information from website pages.
- Requests – Used to access websites and check links.
- FastAPI – Used to create the API.
- Streamlit – Used to build the dashboard.
- Groq API – Used to generate AI-powered SEO recommendations.
- Pytest – Used to test the application.

Project Folder Structure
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

How to Run the Project

Follow these steps to run the application on your computer.

1. Download the project

Open a terminal and run:
git clone https://github.com/Dhushyanthi-06/ai-marketing-intelligence.git

2. Open the project folder:
cd ai-marketing-intelligence

3. Create a virtual environment:
python -m venv venv

4. Activate the virtual environment

For Windows PowerShell:
.\venv\Scripts\Activate.ps1
5. Install the required packages:
pip install -r requirements.txt
6. Set up the Groq API key

Create a file named .env in the main project folder.

Add your Groq API key:
GROQ_API_KEY=your_groq_api_key
Keep this file private. Do not upload it to GitHub.

Starting the Application

The application uses two terminals.

First terminal – Start the backend:
python -m uvicorn main:app --reload
Second terminal – Start the dashboard:
python -m streamlit run app.py
Once Streamlit starts, open this address in your browser:
http://localhost:8501
Enter a website URL and click **Analyze Website** to see the results.
API Information
The project also provides an API through FastAPI.
API endpoint:
POST http://127.0.0.1:8000/audit

Example input:
{
  "url": "https://example.com"
}
The API returns the SEO score, page analysis results and AI-generated recommendations in JSON format.

To explore and test the API, open:

http://127.0.0.1:8000/docs

Running the Tests

Automated tests are included to check important parts of the SEO analysis.

Run the following command:
python -m pytest -q
Current Limitations

This project is a working prototype, so it has some limitations:

- It crawls a maximum of 10 pages per website.
- It checks five selected SEO metrics.
- It does not currently analyze backlinks or keyword rankings.
- It does not evaluate mobile responsiveness or page speed.
- AI recommendations require a working Groq API key and internet connection.

Final Note

Building this project helped me understand how website crawling, SEO analysis, Python APIs and AI can be combined into one application.

The goal was to create a simple tool that not only identifies SEO problems but also helps users understand what they can do to improve their websites.
