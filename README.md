# 🚀 AI Resume Analyzer Pro

An AI-powered Resume Analyzer built with **Python**, **Streamlit**, **Google Gemini API**, and **Plotly**. This application helps users evaluate their resumes by providing ATS scores, AI-generated feedback, skill analysis, job description matching, and downloadable PDF reports.

---

## 📌 Features

- 📄 Upload Resume in PDF format
- 🤖 AI-powered Resume Analysis using Google Gemini
- 📊 ATS Score Estimation
- 📝 Resume Summary Generation
- 💪 Strength Identification
- ❌ Missing Skills Detection
- 💡 Personalized Improvement Suggestions
- 🎯 Job Description Matching
- 📈 Interactive Dashboard with Plotly Charts
- 📥 Downloadable PDF Analysis Report
- 🎨 Modern Streamlit User Interface

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Frontend | Streamlit |
| AI Model | Google Gemini API |
| PDF Processing | PyPDF2 |
| Visualization | Plotly |
| PDF Report | ReportLab |
| Styling | CSS |

---

## 🏗️ Project Architecture

```
                    User
                      │
                      ▼
             Upload Resume PDF
                      │
                      ▼
               pdf_reader.py
          (Extract Resume Text)
                      │
          ┌───────────┴───────────┐
          ▼                       ▼
   ats_parser.py          analyzer.py
 (Rule-Based ATS)      (Gemini AI Analysis)
          │                       │
          └───────────┬───────────┘
                      ▼
              app.py (Dashboard)
                      │
         ┌────────────┴────────────┐
         ▼                         ▼
  Plotly Dashboard        PDF Report Generator
```

---

## 📂 Project Structure

```
AI-Resume-Analyzer-Pro/
│
├── app.py
├── analyzer.py
├── pdf_reader.py
├── ats_parser.py
├── job_matcher.py
├── dashboard.py
├── charts.py
├── report_generator.py
├── style.css
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
└── assets/
    ├── dashboard.png
    ├── upload.png
    └── report.png
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/abhijit384/AI-Resume-Analyzer-Pro.git
```

---

### 2. Open Project

```bash
cd AI-Resume-Analyzer-Pro
```

---

### 3. Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 5. Create Environment File

Create a file named `.env`

```text
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

### 6. Run Application

```bash
streamlit run app.py
```

---

## 📊 Application Workflow

1. User uploads Resume PDF
2. Resume text is extracted using PyPDF2
3. ATS Parser performs rule-based analysis
4. Google Gemini analyzes the resume
5. Skills and missing skills are identified
6. Resume is matched against Job Description
7. Interactive dashboard displays results
8. User downloads detailed PDF report

---

## 📈 Modules

### app.py
Main Streamlit application that manages the UI and application workflow.

### pdf_reader.py
Extracts text from uploaded PDF resumes.

### analyzer.py
Communicates with the Google Gemini API to perform AI-based resume analysis.

### ats_parser.py
Performs rule-based ATS evaluation, skill extraction, and missing section detection.

### job_matcher.py
Calculates resume-job description similarity and identifies missing keywords.

### dashboard.py
Creates ATS Gauge visualization using Plotly.

### charts.py
Generates interactive charts for detected skills.

### report_generator.py
Creates downloadable PDF reports using ReportLab.

---

## 💻 Example Features

✅ Resume Summary

✅ ATS Score

✅ Skills Detection

✅ Missing Skills

✅ Resume Suggestions

✅ Technology Recommendations

✅ Interview Questions

✅ Job Description Matching

✅ Interactive Dashboard

✅ PDF Report Download

---

## 🚀 Future Improvements

- Resume Ranking
- Resume Comparison
- Company-specific ATS Analysis
- Multi-language Resume Support
- Resume Template Suggestions
- Cover Letter Generator
- Authentication System
- Database Integration
- Resume Version History
- Cloud Deployment

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building AI-powered applications
- Working with Google Gemini API
- Prompt Engineering
- Streamlit Web Development
- PDF Parsing
- Data Visualization with Plotly
- Modular Software Architecture
- Report Generation using ReportLab
- ATS Resume Evaluation
- Python Project Organization

---

## 👨‍💻 Author

**Abhijit Bhattacharjya**

B.Tech Computer Science & Engineering

GitHub: https://github.com/abhijit384

LinkedIn: https://www.linkedin.com/in/abhijit-bhattacharjya

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!