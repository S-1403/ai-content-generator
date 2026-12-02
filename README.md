# AI Content & Marketing Copy Generator

A Streamlit web app that turns a short product description into ready-to-use marketing content: an SEO blog post, social media captions, email subject lines, and ad copy. Everything can be downloaded as a formatted Word file.

**Live demo:** https://ai-content-generator-2026.streamlit.app/

![App screenshot](screenshots/app.png)

## Features

- **Four content types from one description:** SEO blog post, social captions, email subject lines, and ad copy
- **Content picker:** generate only the types you need
- **Tone and word count controls** to match your brand voice
- **Regenerate** button to get a fresh version without retyping
- **Word (.docx) export** with clean headings and spacing
- **Demo mode:** runs the full flow with sample content and uses no API quota, so you can test the app freely
- **Reliable API calls:** automatic retries when Gemini returns a temporary 503 "high demand" error
- **Clean output:** a helper function converts Gemini's block-based response into plain text

## Tech stack

| Area | Tools |
|---|---|
| Language | Python |
| UI | Streamlit |
| Prompting | LangChain prompt templates |
| AI model | Google Gemini (free tier) |
| Export | python-docx |
| Config | python-dotenv |

## Project structure

```
ai-content-generator/
├── app.py            # Streamlit interface
├── prompts.py        # LangChain prompt templates for the 4 outputs
├── generator.py      # Calls Gemini, cleans the response, retries on 503
├── exporter.py       # Builds the Word file
├── requirements.txt  # Python dependencies
├── .env              # API key (not committed)
└── .gitignore
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/S-1403/ai-content-generator.git
cd ai-content-generator
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

### 3. Add your Gemini API key

Get a free key from [Google AI Studio](https://aistudio.google.com/), then create a file named `.env` in the project folder:

```
GEMINI_API_KEY=your_key_here
```

> Never commit `.env` or share your key publicly.

### 4. Run the app

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

## How to use

1. Type or paste a product description.
2. Choose the content types, tone, and word count.
3. Click **Generate**.
4. Use **Regenerate** for a new version, or **Download** to save everything as a Word file.

To try the app without using any API quota, tick **Demo mode**.

## Notes on API limits

The Gemini free tier has a daily request limit per model (about 20 requests per day at the time of building). If you see a quota (429) error, wait for the limit to reset or use Demo mode. Temporary 503 errors are retried automatically.

## Deployment

The app is deployed on Streamlit Community Cloud. The API key is stored in the app's **Secrets** settings instead of a `.env` file:

```toml
GEMINI_API_KEY = "your_key_here"
```

## What I learned

- Writing reusable prompt templates with LangChain
- Handling real API problems: retries for 503 errors, response cleaning, and quota limits
- Building a usable interface with Streamlit, including a demo mode for safe testing
- Generating formatted Word documents from Python
- Keeping secrets out of Git and deploying a web app

## Author

**Shruti**
Computer Science & Engineering student, SIPNA College of Engineering & Technology, Amravati
GitHub: [S-1403](https://github.com/S-1403)