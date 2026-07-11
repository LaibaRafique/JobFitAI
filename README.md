# 🤖 JobFit AI – Resume Parser & Job Role Matcher

JobFit AI is a Flask-based web application that analyzes PDF resumes, extracts important candidate information using Natural Language Processing (NLP), and evaluates how well a resume matches a selected job role.

The application automatically extracts details such as personal information, skills, education, experience, and online profiles, then calculates an overall job fit score based on predefined requirements for different roles.

---

## ✨ Features

- 📄 Upload resumes in PDF format
- 🤖 AI-powered resume parsing
- 👤 Extract candidate name
- 📧 Extract email address
- 📞 Extract phone number
- 🔗 Detect LinkedIn profile
- 💻 Detect GitHub profile
- 🌐 Detect personal website
- 🛠️ Extract technical skills
- 🎓 Extract education details
- 💼 Extract work experience
- 🎯 Match resumes against selected job roles
- 📊 Calculate skill, education, and experience scores
- 🏆 Generate an overall job fit score
- 📝 Save analysis results to a text file

---

## 🧠 Supported Job Roles

The application currently evaluates resumes for:

- 🤖 AI Engineer
- 💻 Full Stack Developer
- 🧠 Deep Learning Scientist

---

## 🛠️ Technologies Used

### Backend

- Python
- Flask

### AI / NLP

- SpaCy
- Hugging Face Transformers (BERT NER)
- Apache Tika
- Regular Expressions (Regex)

### Frontend

- HTML5
- CSS3
- JavaScript

### Machine Learning Libraries

- PyTorch
- Transformers
- Scikit-Learn
- NumPy
- Pandas

---

## 📂 Project Structure

```
JOB-FIT-AI/
│
├── app/
│   ├── templates/
│   │   └── index.html
│   ├── __init__.py
│   ├── parser.py
│   └── routes.py
│
├── outputs/
│   └── prediction_results.txt
│
├── resumes/
│   └── Tech Resume.pdf
│
├── static/
│   ├── favicon.ico
│   └── style.css
│
├── requirements.txt
├── run.py
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/LaibaRafique/job-fit-ai.git
```

### 2. Navigate to the project folder

```bash
cd JobFitAI
```

### 3. Create a virtual environment (Optional)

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

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install the SpaCy English model

```bash
python -m spacy download en_core_web_sm
```

### 6. Run the application

```bash
python run.py
```

Open your browser and visit:

```
http://127.0.0.1:5000/
```

---

## 🚀 How It Works

1. Upload a PDF resume.
2. Select the desired job role.
3. The application extracts resume information using NLP techniques.
4. Skills, education, and experience are analyzed.
5. The resume is compared against predefined job requirements.
6. Individual scores are calculated.
7. An overall fit score is generated and displayed.
8. The results are also saved in:

```
outputs/prediction_results.txt
```

---

## 📊 Scoring System

The overall fit score is calculated using weighted components:

| Component | Weight |
|-----------|--------|
| Skills | 50% |
| Experience | 30% |
| Education | 20% |

---

## 📋 Information Extracted

- Name
- Email Address
- Phone Number
- LinkedIn Profile
- GitHub Profile
- Personal Website
- Technical Skills
- Education
- Work Experience
- Matched Skills
- Job Role Match
- Skill Score
- Education Score
- Experience Score
- Overall Fit Score

---

## 📸 User Interface

The web application includes:

- Clean and responsive design
- Drag-and-drop PDF upload
- Job role selection
- Resume analysis dashboard
- Detailed scoring breakdown
- Extracted resume information display

---

## 📌 Future Improvements

- Support for additional job roles
- Resume ranking against multiple candidates
- ATS compatibility score
- Skill gap recommendations
- Resume improvement suggestions
- Support for DOCX resumes
- Export reports as PDF
- Database integration
- User authentication and history

---

## 👩‍💻 Author

**Laiba Rafiq**

Software Engineering Student | AI & Machine Learning Enthusiast

---

## 📄 License

This project is intended for educational and portfolio purposes.
