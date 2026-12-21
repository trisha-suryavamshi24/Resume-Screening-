# TalentLens – Resume Screening and Candidate Comparison System

### An Intelligent Resume Analysis and Job Matching Web Application Using Python and Streamlit
🚀 **Live Website:** [Try TalentLens – Resume Screening System](https://8r2h8wdvwvg4tmpcoglunf.streamlit.app/)
## Project Overview

RoleMatch is a web-based Resume Screening and Candidate Comparison System developed using Python and Streamlit. The application helps simplify the initial resume review process by comparing candidate resumes with a given job description.

Users can enter job requirements and upload multiple resumes in PDF, DOCX, or TXT format. The system extracts relevant information from the uploaded documents and evaluates how closely each resume matches the specified job requirements.

Using TF-IDF vectorization and cosine similarity, along with predefined skill matching, the application calculates comparison scores and generates a ranked list of candidates.

## Key Features

- **Multiple Resume Upload:** Upload multiple resumes simultaneously.
- **Document Text Extraction:** Extract text from PDF, DOCX, and TXT files.
- **Job Description Analysis:** Compare candidate information against specified job requirements.
- **TF-IDF Matching:** Identify textual similarity between resumes and job descriptions.
- **Skill Identification:** Detect relevant technical and professional skills.
- **Candidate Ranking:** Arrange candidates according to their final comparison scores.
- **Performance Visualization:** Display candidate scores through graphical representations.
- **CSV Export:** Download screening results for further reference.
- **Interactive Interface:** Simple and user-friendly Streamlit dashboard.

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- PyMuPDF (Fitz)
- Python-docx
- HTML and CSS

## Methodology

The application follows these major steps:

1. The user enters a job description containing the required qualifications and skills.
2. Multiple candidate resumes are uploaded through the application.
3. Text is extracted from the uploaded resume documents.
4. TF-IDF vectorization converts the job description and resume content into numerical representations.
5. Cosine similarity measures the textual similarity between the documents.
6. The system identifies matched and missing skills using a predefined skill list.
7. Similarity and skill scores are combined to calculate the final comparison score.
8. Candidates are ranked and presented in the results dashboard.

## Scoring Mechanism

The system calculates the final comparison score using the following formula:

**Final Score = (Similarity Score × 0.60) + (Skill Score × 0.40)**

- Similarity Score: 60% weightage.
- Skill Score: 40% weightage.

The final score provides a numerical indication of how closely a resume matches the entered job description.

## Project Structure

```text
Resume_Screening_System_V2/
│
├── app.py
├── style.css
├── requirements.txt
├── README.md
└── myenv/
```

## Future Enhancements

- Expand the predefined skill database.
- Support additional resume formats.
- Introduce more detailed candidate comparison reports.
- Improve document extraction capabilities.
- Add options for filtering candidates based on specific skills.

## Conclusion

RoleMatch provides a simple and interactive approach to resume analysis and candidate comparison. By combining text similarity techniques with skill-based evaluation, the application helps organize candidate information and makes the initial resume review process more structured.

The project demonstrates the practical application of Python, Natural Language Processing techniques, data analysis, and web application development in the recruitment domain.
