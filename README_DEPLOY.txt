COMPETITOR RESEARCHER — DEPLOYMENT GUIDE
========================================

FILES
-----
app.py
    Streamlit user interface.

competitor_researcher_core.py
    Page fetching, SEO comparison logic, gap detection, and report generation.

requirements.txt
    Python packages installed by Streamlit Community Cloud.

DEPLOY ON GITHUB + STREAMLIT
----------------------------
1. Create a new GitHub repository named competitor-researcher.
2. Upload these three files to the repository root:
      app.py
      competitor_researcher_core.py
      requirements.txt
   You can also upload this README_DEPLOY.txt file.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Click "Create app" / "Deploy an app".
5. Select your repository, branch (usually main), and Main file path:
      app.py
6. Click Deploy.

HOW TO USE
----------
1. Enter your page URL.
2. Enter the competitor's ranking page URL.
3. Optionally enter your target keyword.
4. Click Compare Pages.
5. Review the high-, medium-, and low-impact findings.
6. Download the full comparison report.

NOTES
-----
- This app compares the HTML content returned by the websites. Some pages that
  rely heavily on JavaScript may not expose all content to this type of crawler.
- A website may block automated requests or return an error. If that happens,
  the app will show the error rather than inventing results.
- Comparison scores are based on the checks in the supplied source code; they
  are not Google ranking scores or a guarantee of ranking improvements.
