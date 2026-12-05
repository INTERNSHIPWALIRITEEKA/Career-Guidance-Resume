# AI-Powered Career Guidance and Resume Intelligence System

A Python command-line application that extracts text from PDF resumes, identifies skills, recommends career paths using TF-IDF and cosine similarity, matches resumes to job descriptions, reports skill gaps and optionally uses Google's Gemini Generative AI API for career assistance.

## Requirements
- Python 3.10+
- A text-based (selectable text) PDF resume
- Gemini API key is optional for deterministic NLP/ML features and required only for live generative responses

## Installation
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your own Gemini API key if available. Never commit `.env`.

## Run
```bash
python main.py
```
Enter a resume PDF path. Then choose job matching, AI suggestions, chatbot or exit.

## Features and methodology
1. **PDF parsing:** PyMuPDF extracts selectable text; files are limited to 8 MB and 15 pages.
2. **NLP preprocessing:** lowercase normalization, punctuation cleanup and tokenization.
3. **Skill identification:** dictionary-based keyword matching for a transparent baseline.
4. **Career recommendations:** TF-IDF vectors and cosine similarity against a small editable career-role catalogue.
5. **Job matching:** TF-IDF text similarity plus matching/missing skills and a skill-gap report.
6. **Generative AI:** optional Gemini API call; key loaded from `.env` using environment variables. Errors are handled without exposing the key.
7. **Interactive chatbot:** accepts multiple career questions using extracted profile context.

## Data and privacy
The project does not ship with personal resumes. Use sample or consented resumes only. Resume text is processed locally for extraction and matching. If Gemini is configured, the resume context is sent to Google's API when requesting AI suggestions/chat. Review the provider's terms and privacy settings before sending personal data.

## Limitations
- Scanned image-only PDFs are not OCR processed.
- Skill extraction uses a fixed keyword dictionary and may miss synonyms or infer context imperfectly.
- Career catalogue is a small demonstration set, not a live vacancy database.
- TF-IDF similarity is not a hiring probability or guarantee of suitability.
- Live Generative AI requires a valid API key, network access, an available model and quota. Without a key, core non-generative features still run.

## Suggested evaluation
Test with at least three consented/sample resumes and multiple job descriptions. Record detected skills, recommendations, similarity and missing skills. Discuss false positives/negatives and limitations in the report.
