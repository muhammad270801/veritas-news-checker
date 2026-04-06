# VERITAS v2 — AI-Powered News Fact Checker

A real-time fact-checking web app powered by **Claude AI + Live Web Search**. Unlike basic ML models, VERITAS actually searches the internet to verify news claims against current, real-world sources.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)
![Claude AI](https://img.shields.io/badge/Claude-AI-orange)
![Live Search](https://img.shields.io/badge/Web_Search-Live-green)

---

## What Makes This Different

Most fake news detectors use simple keyword matching or small ML models that only detect *writing style* — they cannot verify actual facts. VERITAS uses Claude AI with live web search to:

- **Search real news sources** in real-time
- **Cross-check multiple outlets** for the same claim
- **Return 4 verdict types**: REAL / FAKE / MISLEADING / UNVERIFIED
- **Explain its reasoning** with sources cited

## Features
- Live web search via Claude AI
- 4-level verdict system with confidence score
- Source transparency — shows which sources were checked
- Loading animation with step-by-step progress
- Session history of last 5 checks
- `Ctrl + Enter` shortcut

## Tech Stack
| Component | Technology |
|-----------|-----------|
| Backend | Python, Flask |
| AI Engine | Claude claude-opus-4-5 (Anthropic) |
| Web Search | Claude's built-in web search tool |
| Frontend | HTML, CSS, Vanilla JS |
| Fonts | Oswald, IBM Plex Mono |

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/muhammad270801/veritas-news-checker.git
cd veritas-news-checker
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get your free API key
- Go to https://console.anthropic.com
- Sign up (free) → Create API Key → Copy it

### 4. Set your API key
**Windows:**
```bash
set ANTHROPIC_API_KEY=your_key_here
```
**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY=your_key_here
```

### 5. Run the app
```bash
python app.py
```
Open `http://127.0.0.1:5000`

## Project Structure
```
veritas/
├── app.py              # Flask routes + Claude API integration
├── requirements.txt
├── README.md
├── .env.example        # API key template
├── templates/
│   └── index.html      # Full UI
└── static/
    └── style.css       # Styles
```

## What I Learned
- Integrating real AI APIs into web applications
- Using Claude's web search tool for live fact verification
- Building production-grade AI-powered apps with Flask
- Handling async AI responses and error states
- Designing for real-world use cases beyond simple ML

## Author
**Muhammad Bin Ansar**
- GitHub: [@muhammad270801](https://github.com/muhammad270801)
- BS Artificial Intelligence — 6th Semester
