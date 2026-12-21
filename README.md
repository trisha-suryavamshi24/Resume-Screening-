# TalentLens — Resume Screening System

A Streamlit web application that compares candidate resumes with a job description using TF-IDF text similarity and predefined skill matching.

## Features
- Upload multiple PDF, DOCX and TXT resumes.
- Extract text from uploaded documents.
- Detect skills from a predefined list.
- Calculate TF-IDF cosine similarity.
- Calculate skill coverage and a combined final score.
- Display a ranked comparison table and chart.
- Download results as CSV.

## Scoring formula
`Final Score = (Similarity Score × 0.60) + (Skill Score × 0.40)`

Scores are comparison indicators only. They are not probabilities of job success and must not be used as automatic hiring decisions. Always review original resumes and assess candidates fairly.

## Project structure
```text
Resume_Screening_System/
├── app.py
├── style.css
├── requirements.txt
└── README.md
```

## Run locally (Windows / VS Code)
```powershell
py -m venv myenv
myenv\Scripts\activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If PowerShell blocks activation, run this in the current terminal session:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Deploy
Upload `app.py`, `style.css`, `requirements.txt` and `README.md` to GitHub. In Streamlit Community Cloud, create an app from the repository, select the `main` branch and set the main file path to `app.py`.

## Limitations
- Scanned/image-only PDFs are not OCR processed.
- Skill detection is limited to the built-in list.
- Text similarity does not evaluate context, experience quality or actual skill proficiency.
- Use fictional sample resumes for public demonstrations; do not publish personal candidate information.
