import os
import time

import streamlit as st
from google import genai

# Change this one line if Google retires or renames the model.
MODEL = "gemini-3.8-flash"
# Used automatically if the main model is overloaded or unavailable.
FALLBACK_MODEL = "gemini-2.5-flash"

st.set_page_config(page_title="Research Insight Synthesizer", page_icon="🔍", layout="wide")

# ---------- API key: Streamlit secret, then environment variable, else sidebar ----------
secret_key = None
try:
    secret_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    secret_key = None
if not secret_key:
    secret_key = os.getenv("GEMINI_API_KEY")

with st.sidebar:
    st.header("Setup")
    if secret_key:
        st.success("API key loaded. You can use the app directly.")
        api_key = secret_key
    else:
        api_key = st.text_input(
            "Gemini API Key",
            type="password",
            help="Get a free key at aistudio.google.com",
        )
    st.divider()
    st.markdown(
        "**Why this project:** automates a manual research-synthesis "
        "workflow I used across my product case studies."
    )

# ---------- Main page ----------
st.title("🔍 Research Insight Synthesizer")
st.caption("Paste raw research notes (interviews, feedback, observations) and get structured insights.")

notes = st.text_area("Paste raw research notes here", height=300)

PROMPT = """You are a senior product research analyst.
From the raw research notes below, produce a structured synthesis in Markdown:

## Key Themes
(3-5 themes, each with a one-line explanation)

## User Pain Points
(bullet list, most severe first)

## Key Insights
(non-obvious takeaways, each backed by evidence from the notes)

## Opportunities / Recommended Next Steps
(prioritized, actionable)

## Contradictions
(where users disagree with each other, or what they say differs from what they do; write "None found" if there are none)

## Key Quotes
(the most specific lines, copied word for word from the notes; write "None found" if there are none)

## Open Questions
(what the notes do not answer yet)

Only use information present in the notes. Do not invent facts.

NOTES:
{notes}
"""

col1, col2 = st.columns([1, 3])
with col1:
    run = st.button("Synthesize", type="primary", use_container_width=True)
with col2:
    st.caption("Uses Google Gemini (free tier). Do not paste confidential or personal data.")

if run:
    if not api_key:
        st.warning("Add your Gemini API key in the sidebar first.")
    elif not notes.strip():
        st.warning("Paste some research notes first.")
    else:
        client = genai.Client(api_key=api_key)
        result_text = None
        last_error = None
        with st.spinner("Synthesizing... (retries automatically if Gemini is busy)"):
            for model_name in (MODEL, FALLBACK_MODEL):
                for attempt in range(3):
                    try:
                        response = client.models.generate_content(
                            model=model_name,
                            contents=PROMPT.format(notes=notes),
                        )
                        result_text = response.text
                        break
                    except Exception as e:
                        last_error = e
                        busy = any(code in str(e) for code in ("503", "429", "UNAVAILABLE"))
                        if busy and attempt < 2:
                            time.sleep(2 * (attempt + 1))  # wait 2s, then 4s
                            continue
                        break  # not a busy error, or retries used up: try the next model
                if result_text:
                    break
        if result_text:
            st.markdown(result_text)
        else:
            st.error(
                "Gemini is busy or unavailable right now. Please try again in a minute. "
                f"Details: {last_error}"
            )

st.divider()
st.caption("Built by Sneha Chikhalkar")
