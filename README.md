# User Interview Question Bank Builder

A Streamlit app that generates structured, JTBD-style user interview guides using the Claude API.

Built as a portfolio project to demonstrate API integration, product thinking, and rapid tool development.

## What it does

Give it a product description, target user type, and research goal — it generates a complete interview guide with:
- Screener criteria (who to interview)
- Section-by-section questions with time allocation
- JTBD-framed probes and situation questions
- Moderator notes on what to listen for
- Closing questions and follow-up probes

## Local setup

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/interview-builder
cd interview-builder
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your API key
Create a file at `.streamlit/secrets.toml`:
```toml
ANTHROPIC_API_KEY = "sk-ant-..."
```
Get a key at: https://console.anthropic.com

### 4. Run locally
```bash
streamlit run app.py
```

Opens at http://localhost:8501

---

## Deploy to Streamlit Cloud (free, 5 minutes)

1. Push this repo to GitHub (make sure `.streamlit/secrets.toml` is in `.gitignore`)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
3. Click **New app** → select your repo → set `app.py` as the main file
4. Under **Advanced settings → Secrets**, add:
   ```
   ANTHROPIC_API_KEY = "sk-ant-..."
   ```
5. Click **Deploy** — live in ~60 seconds

Your shareable link will be: `https://YOUR_USERNAME-interview-builder-app-HASH.streamlit.app`

---

## Project structure

```
interview-builder/
├── app.py              # Main app (all logic in one file)
├── requirements.txt    # anthropic + streamlit
├── .streamlit/
│   ├── config.toml     # Theme config (committed)
│   └── secrets.toml    # API key (NOT committed — add to .gitignore)
└── README.md
```

## Customization ideas

- Add a "tone" selector (exploratory vs. validation vs. churn investigation)
- Export as PDF instead of Markdown
- Add a "previous guides" history using `st.session_state`
- Let users rate individual questions to improve the prompt over time

---

Built by [Your Name] · [Your portfolio link]
