
import streamlit as st
import requests

st.set_page_config(
    page_title="AI Marketing Intelligence Assistant",
    page_icon="📊",
    layout="wide"
)

st.title("AI Marketing Intelligence Assistant")
st.write("Analyze your website's SEO performance.")

website_url = st.text_input(
    "Enter your website URL",
    placeholder="https://example.com"
)

if st.button("Analyze Website"):
    if website_url:
        with st.spinner("Analyzing website..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/audit",
                    json={"url": website_url},
                    timeout=180
                )

                if response.status_code == 200:
                    data = response.json()

                    st.success("SEO audit completed!")

                    st.metric(
                        "Overall SEO Score",
                        f'{data["overall_seo_score"]}/100'
                    )

                    st.write(
                        "Pages crawled:",
                        data["pages_crawled"]
                    )

                    st.subheader("AI-Powered SEO Action Plan")

                    st.markdown(
                        data.get(
                            "ai_recommendations",
                            "No recommendations available."
                        )
                    )

                    for page in data["page_results"]:
                        with st.expander(page["url"]):
                            st.write(
                                "SEO Score:",
                                page["seo_score"]
                            )
                            st.json(page)

                else:
                    st.error(response.text)

            except requests.RequestException as error:
                st.error(f"Connection error: {error}")

    else:
        st.warning("Please enter your website URL.")
