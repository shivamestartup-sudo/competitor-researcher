"""
Competitor Researcher
Streamlit interface for comparing your page with a competitor's ranking page.
"""
import streamlit as st
from concurrent.futures import ThreadPoolExecutor

from competitor_researcher_core import fetch_profile, compare, report_text

st.set_page_config(
    page_title="Competitor Researcher",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    .block-container {max-width: 1200px; padding-top: 2rem; padding-bottom: 3rem;}
    .hero {padding: 1.2rem 1.4rem; border-radius: 12px; background: #101827;
           color: white; margin-bottom: 1.2rem; border: 1px solid #263449;}
    .hero h1 {margin: 0 0 .35rem 0; color: white;}
    .hero p {margin: 0; color: #cbd5e1;}
    .section-title {padding: .65rem .9rem; border-left: 5px solid #2563eb;
                    background: rgba(37,99,235,.08); border-radius: 5px; margin-top: 1.1rem;}
    .gap {color:#dc2626; font-weight:700;} .todo {color:#d97706; font-weight:700;}
    .ahead {color:#16a34a; font-weight:700;}
    div[data-testid="stMetric"] {border:1px solid rgba(128,128,128,.25);
        padding: .8rem; border-radius: 10px;}
</style>
<div class="hero">
  <h1>🔎 Competitor Researcher</h1>
  <p>Compare your page with a competitor's ranking page and discover what your page is missing.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Enter page details")
with st.form("compare_form"):
    c1, c2 = st.columns(2)
    with c1:
        your_url = st.text_input("Your page URL", placeholder="https://example.com/your-page")
    with c2:
        competitor_url = st.text_input("Competitor's ranking page URL", placeholder="https://example.com/competitor-page")
    keyword = st.text_input("Target keyword (optional)", placeholder="Enter your target keyword")
    submitted = st.form_submit_button("Compare Pages", type="primary", use_container_width=True)

def normalize_url(url):
    url = (url or "").strip()
    if url and not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url

if submitted:
    your_url = normalize_url(your_url)
    competitor_url = normalize_url(competitor_url)
    if not your_url or not competitor_url:
        st.error("Please enter both page URLs.")
    else:
        try:
            with st.spinner("Reading both pages and preparing your comparison..."):
                with ThreadPoolExecutor(max_workers=2) as executor:
                    f1 = executor.submit(fetch_profile, your_url)
                    f2 = executor.submit(fetch_profile, competitor_url)
                    your_profile = f1.result()
                    competitor_profile = f2.result()
                sections = compare(your_profile, competitor_profile, keyword.strip())
                st.session_state["sections"] = sections
                st.session_state["your_url"] = your_url
                st.session_state["competitor_url"] = competitor_url
                st.session_state["report"] = report_text(your_url, competitor_url, sections)
        except requests_error_types() as exc:
            st.error(f"Could not read a page: {exc}")
        except Exception as exc:
            st.error(f"Could not complete the comparison: {exc}")

def requests_error_types():
    import requests
    return (requests.RequestException, ValueError)

if "sections" in st.session_state:
    sections = st.session_state["sections"]
    report = st.session_state["report"]
    your_url = st.session_state["your_url"]
    competitor_url = st.session_state["competitor_url"]

    st.divider()
    st.subheader("Comparison Results")
    st.caption(f"YOUR PAGE: {your_url}  |  COMPETITOR: {competitor_url}")

    hero = next((s for s in sections if s["kind"] == "hero"), None)
    if hero:
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Match score", f'{hero["pct"]}%')
        for col, chip in zip((m2, m3, m4), hero["chips"][:3]):
            col.metric(chip[0].title(), chip[1])
        st.info(hero["text"])

    only_gaps = st.toggle("Show only gaps and to-do items", value=False)

    for section in sections:
        if section["kind"] == "hero":
            continue
        if section["kind"] == "list":
            st.markdown(f'<div class="section-title"><b>{section["title"]}</b></div>', unsafe_allow_html=True)
            if section.get("sub"):
                st.caption(section["sub"])
            for item in section["items"]:
                st.markdown(f"- {item}")
            continue

        rows = section["rows"]
        if only_gaps:
            rows = [r for r in rows if r["verdict"] in ("gap", "todo")]
        with st.expander(f'{section["title"]} · {len(rows)} items', expanded=True):
            st.caption(section["sub"])
            if section.get("note"):
                st.info(section["note"])
            if not rows:
                st.success("No gaps in this group. Nice.")
            for row in rows:
                verdict = row["verdict"]
                status = {"gap": "🔴 GAP", "todo": "🟠 TO DO", "ahead": "🟢 AHEAD"}.get(verdict, "✅ OK")
                with st.container(border=True):
                    left, middle, right = st.columns([2.2, 1, 1])
                    left.markdown(f'**{row["label"]}**')
                    left.caption(row["why"])
                    middle.markdown("**YOUR PAGE**")
                    middle.write(row["you"])
                    right.markdown("**COMPETITOR**")
                    right.write(row["comp"])
                    st.caption(status)
                    if row.get("fix"):
                        st.warning(f'What to do: {row["fix"]}')

    st.download_button(
        "Download Full Comparison Report",
        data=report,
        file_name="competitor_research_report.txt",
        mime="text/plain",
        type="primary",
        use_container_width=True,
    )
else:
    st.caption("Enter both URLs and click Compare Pages to generate your report.")
