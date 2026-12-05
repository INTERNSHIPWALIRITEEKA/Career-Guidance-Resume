# Project Report: AI-Powered Career Guidance and Resume Intelligence System

## 1. Introduction
The project demonstrates resume text extraction, NLP-based skill identification, content-based career recommendation, job matching and optional Generative AI career assistance through a command-line application.

## 2. Problem Statement and Objectives
The system accepts PDF resumes, extracts candidate information, recommends career paths, compares a resume with a job description, identifies matching and missing skills, and provides improvement guidance.

## 3. Methodology and Workflow
PDF text is extracted with PyMuPDF. Text is normalized and tokenized. A transparent skill dictionary identifies known skills. TF-IDF and cosine similarity compare the candidate profile with a role catalogue and job description. Optional Gemini integration provides generated suggestions and chatbot responses.

## 4. Dataset / Sample Data
The project includes a sample job description. It does not include real candidate resumes. Test using consented sample resumes and document their origin and permission.

## 5. Implementation
- `src/resume_parser.py`: PDF validation and text extraction.
- `src/text_preprocessing.py`: normalization and tokenization.
- `src/skill_extraction.py`: skill and section detection.
- `src/career_recommendation.py`: TF-IDF career ranking.
- `src/job_matching.py`: job similarity and skill-gap report.
- `src/ai_suggestions.py`: optional Gemini API integration.
- `src/chatbot.py`: interactive career chatbot.
- `main.py`: terminal interface.

## 6. Testing and Results
Test with several resumes and job descriptions. Record detected skills, recommended roles, text similarity, matching skills, missing skills and AI prompt/response examples. Do not claim accuracy or model evaluation scores for this similarity-based prototype unless a labelled evaluation dataset and a defined metric are used.

## 7. Security
API keys are loaded from a local `.env` file and excluded from Git using `.gitignore`. Do not upload real resumes or secrets to a public repository.

## 8. Limitations
Scanned PDFs are not OCR processed; skill identification is dictionary-based; the role catalogue is limited; similarity is not a probability of getting hired; live AI responses require a valid API key and quota.

## 9. Conclusion and Future Enhancements
The project provides an explainable baseline for resume intelligence. Future enhancements include OCR, larger validated skill taxonomies, curated role data, multilingual extraction, user consent controls and measured evaluation on an annotated dataset.
