import streamlit as st
from generator import generate_one
from exporter import build_docx, SECTION_TITLES

st.set_page_config(page_title="AI Content Generator", page_icon="✍️")

DEMO_RESULTS = {
    "blog": "# Stay Cold All Day\n\nThis bottle keeps drinks **ice cold** for 24 hours.\n\n* Double-wall steel\n* Leak-proof lid\n\nOrder yours today!",
    "social": "LinkedIn: Hydration meets smart design.\nTwitter: Cold for 24 hours. Zero compromise.\nInstagram: Stay cool all day #hydrate #bottle #summer #fitness #lifestyle",
    "email": "1. Keep your cool for 24 hours\n2. Ice-cold all day, guaranteed\n3. Meet your new hydration buddy\n4. Say goodbye to warm water\n5. Your bottle upgrade is here",
    "ads": "Headline: Never Warm Again\nBody: 24-hour cold, guaranteed.\n\nHeadline: Sip Cold, Stay Cool\nBody: Steel bottle, all-day chill.\n\nHeadline: Cold Lasts Longer\nBody: Built for heat, built to last.",
}


def run_generation(kinds, product, tone, word_count, demo):
    """Return a dictionary of results for the chosen content types."""
    if demo:
        return {k: DEMO_RESULTS[k] for k in kinds}
    return {k: generate_one(k, product, tone, word_count) for k in kinds}


st.title("✍️ AI Content & Marketing Copy Generator")
st.write("Describe your product and get a blog post, social captions, email subject lines and ad copy.")

product = st.text_area(
    "Product description",
    placeholder="e.g. A reusable water bottle that keeps drinks cold for 24 hours",
    height=100,
)

col1, col2 = st.columns(2)
with col1:
    tone = st.selectbox("Tone", ["Friendly", "Professional", "Witty", "Persuasive", "Luxury"])
with col2:
    word_count = st.slider("Blog word count", 200, 1000, 500, step=50)

labels = {v: k for k, v in SECTION_TITLES.items()}
chosen = st.multiselect(
    "What to generate (each type uses 1 API request)",
    options=list(SECTION_TITLES.values()),
    default=list(SECTION_TITLES.values()),
)
kinds = [labels[c] for c in chosen]

demo = st.checkbox("Demo mode (sample text, uses no API requests)", value=True)


def generate():
    if not product.strip() and not demo:
        st.warning("Please enter a product description first.")
        return
    if not kinds:
        st.warning("Pick at least one content type.")
        return
    try:
        with st.spinner("Generating..."):
            st.session_state["results"] = run_generation(
                kinds, product, tone, word_count, demo
            )
            st.session_state["meta"] = (product or "Demo product", tone)
    except Exception as e:
        if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
            st.error("Free daily quota used up. Try again later or turn on Demo mode.")
        else:
            st.error(f"Something went wrong: {e}")


btn1, btn2 = st.columns(2)
btn1.button("Generate", type="primary", on_click=generate)
if "results" in st.session_state:
    btn2.button("🔄 Regenerate", on_click=generate)

if "results" in st.session_state:
    results = st.session_state["results"]
    meta_product, meta_tone = st.session_state["meta"]

    for kind, title in SECTION_TITLES.items():
        if kind in results:
            st.subheader(title)
            st.markdown(results[kind])

    st.download_button(
        "⬇️ Download as Word file",
        data=build_docx(results, meta_product, meta_tone),
        file_name="marketing_content.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )