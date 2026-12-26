# 🔍 Research Insight Synthesizer

Turns raw, messy user-research notes into structured product insight: recurring themes, contradictions worth digging into, and the most specific verbatim quotes.

**[▶ Try the live app](https://research-insight-synthesizer-9kbxyslebf5lawpqhfc2gt.streamlit.app/)** · Built with Python, Streamlit and the Google Gemini API

<!-- Add a screenshot or GIF of the app here after uploading it to this repo, e.g. ![Demo](demo.png) -->

## TL;DR

- **Problem:** After every round of interviews, synthesizing notes by hand is slow and inconsistent.
- **Solution:** Paste your notes and get a structured synthesis in one click.
- **Built to:** Surface contradictions and specific quotes, not just generic summaries.

## Why this exists

While doing user research for my product management case studies, I kept manually prompting ChatGPT or Claude the same way after every round of interviews: paste the notes, ask it to cluster themes, flag contradictions, and surface the sharpest quotes. This project turns that repeatable manual habit into an actual tool.

## What it does

1. Paste raw research notes (interview summaries, call transcripts, support tickets, reviews) into the app.
2. The app sends them to the Gemini API with a structured prompt.
3. It returns a Markdown synthesis with seven sections:
   - **Key themes:** recurring patterns, grounded in what people actually said
   - **User pain points:** most severe first
   - **Key insights:** non-obvious takeaways, each backed by evidence in the notes
   - **Opportunities and next steps:** prioritized and actionable
   - **Contradictions:** where users disagree with each other or with their own stated behavior (the most valuable and most often ignored signal)
   - **Key quotes:** the sharpest, most specific lines, not the vaguest ones
   - **Open questions:** what the notes do not answer yet

## Product decisions

- **Evidence-only rule:** the prompt tells the model to use only what is in the notes and not invent facts.
- **Contradictions and quotes are separate sections.** Generic summaries hide these, and they are what a PM needs most.
- **"None found" is an allowed answer,** so the model is not pushed to invent a contradiction or a quote.
- **Bring your own key:** the app works with a key stored as a secret or typed into the sidebar, so no shared key is exposed.

## How I checked the output

AI summaries can sound confident and still be wrong, so I compared each synthesis against the source notes. The failure I looked for most was the model overweighting the loudest signal (the most repeated or most emotional comment) instead of the most important one. I also checked that quotes appeared in the notes word for word.

## Limitations

- Quality depends on the quality and length of the notes you paste.
- The model can paraphrase when asked for exact quotes, so verify quotes against your source.
- Notes are sent to Google's Gemini API, so do not paste confidential or personal data.
- The free tier has rate limits, and model names can change over time.

## Run it yourself

```bash
pip install -r requirements.txt
export GEMINI_API_KEY=your_key_here
streamlit run app.py
```

You can also skip the environment variable and paste your key into the app's sidebar. Get a free key at [aistudio.google.com](https://aistudio.google.com).

If you deploy it on Streamlit Community Cloud, add `GEMINI_API_KEY` under **App settings, Secrets**. Never commit your key to the repo.

## Stack

Python · Streamlit · Google Gemini API

## Author

Sneha Chikhalkar · [Portfolio](https://motley-addition-c57.notion.site/PM-Portfolio-379bf0e805db80878fedc8be1ff7f8eb) · [LinkedIn](http://www.linkedin.com/in/sneha-chikhalkar) · [GitHub](https://github.com/SnehaChikhalkar)
