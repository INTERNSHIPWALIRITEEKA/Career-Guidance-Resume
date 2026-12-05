import os
from pathlib import Path
from dotenv import load_dotenv
from src.resume_parser import extract_pdf_text
from src.skill_extraction import extract_skills, extract_sections, extract_email
from src.career_recommendation import recommend_careers
from src.job_matching import match_job
from src.ai_suggestions import generate_ai_response
from src.chatbot import chat

def main():
    load_dotenv()
    print("=" * 64)
    print(" AI-POWERED CAREER GUIDANCE AND RESUME INTELLIGENCE SYSTEM")
    print("=" * 64)
    pdf_path = input("Enter resume PDF path: ").strip().strip('"')
    try:
        resume = extract_pdf_text(pdf_path)
    except ValueError as exc:
        print("Resume error:", exc)
        return
    skills = extract_skills(resume)
    sections = extract_sections(resume)
    email = extract_email(resume)
    context = f"Detected email: {email}\nSkills: {', '.join(skills)}\nSections: {sections}\nResume text: {resume[:5000]}"
    print("\n--- RESUME PROFILE ---")
    print("Email:", email)
    print("Detected skills:", ", ".join(skills) if skills else "No known skills detected")
    print("Detected section headings:", sections)
    print("\n--- TOP CAREER RECOMMENDATIONS (content similarity) ---")
    for role, score in recommend_careers(skills):
        print(f"{role}: {score*100:.1f}% profile similarity")
    while True:
        print("\nChoose: 1) Match job description  2) AI resume/career suggestions  3) Career chatbot  4) Exit")
        choice = input("Selection: ").strip()
        if choice == "1":
            job_path = input("Job description .txt path (or leave blank to paste): ").strip()
            if job_path:
                try: job_text = Path(job_path).read_text(encoding="utf-8")
                except OSError as exc:
                    print("Could not read file:", exc); continue
            else:
                print("Paste job description; enter a line containing END when finished:")
                lines = []
                while True:
                    line = input()
                    if line.strip() == "END": break
                    lines.append(line)
                job_text = "\n".join(lines)
            if not job_text.strip():
                print("Job description is empty."); continue
            result = match_job(resume, job_text)
            print(f"\nText similarity: {result['similarity_percent']}%")
            print("Matching skills:", ", ".join(result["matched_skills"]) or "None detected")
            print("Missing skills:", ", ".join(result["missing_skills"]) or "None detected")
        elif choice == "2":
            task = input("What should be improved? (e.g. professional summary, project wording, learning roadmap): ")
            print("\n", generate_ai_response(task, context))
        elif choice == "3":
            chat(context)
        elif choice == "4":
            print("Good luck with your career journey!")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()
