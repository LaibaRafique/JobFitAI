import spacy
import re
from tika import parser as tika_parser
from transformers import pipeline

# Load SpaCy model
nlp = spacy.load("en_core_web_sm")

# Load HuggingFace NER pipeline
ner_pipeline = pipeline(
    "ner",
    model="dbmdz/bert-large-cased-finetuned-conll03-english",
    aggregation_strategy="simple"
)

def extract_links(text):
    linkedin = re.search(r'(https?://(www\.)?linkedin\.com/in/[^\s]+)', text)
    github = re.search(r'(https?://(www\.)?github\.com/[^\s]+)', text)
    website = re.search(r'(https?://(www\.)?[a-zA-Z0-9\-]+\.[^\s]+)', text)
    return {
        "LinkedIn": linkedin.group(0) if linkedin else "",
        "GitHub": github.group(0) if github else "",
        "Website": website.group(0) if website else ""
    }

def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    return match.group(0) if match else ""

def extract_phone(text):
    match = re.search(r'\+?\(?\d{2,4}\)?[-.\s]?\d{3,5}[-.\s]?\d{4,5}', text)
    return match.group(0) if match else ""

def extract_skills(text):
    known_skills = [
        "Python", "Flask", "Django", "JavaScript", "HTML", "CSS", "Angular",
        "PHP", "Laravel", "C", "C++", "Shell Script", "Git", "Machine Learning",
        "Deep Learning", "OpenCV", "Scikit-Learn", "NLP", "MongoDB", "MySQL",
        "SQLite", "GCP", "Azure", "DigitalOcean"
    ]
    skills = [skill for skill in known_skills if skill.lower() in text.lower()]
    return list(set(skills))

def extract_education(text):
    degree_keywords = {
        "bachelor": ["bachelor", "bachelors", "b.sc", "b.s", "b.e", "b.tech"],
        "master": ["master", "masters", "m.sc", "m.s", "m.e", "m.tech"],
        "phd": ["phd", "ph.d", "doctorate"]
    }

    lines = text.splitlines()
    results = []

    for line in lines:
        clean_line = line.strip('•').strip()
        if not clean_line:
            continue
        lower_line = clean_line.lower()

        for keywords in degree_keywords.values():
            if any(keyword in lower_line for keyword in keywords):
                if 5 <= len(clean_line.split()) <= 25: 
                    results.append({'degree': clean_line})
                    break

    return results

def extract_experience(text):
    lines = text.splitlines()
    results = []
    seen = set()
    
    known_positions = set([
        'software engineer', 'backend developer', 'frontend developer',
        'full stack developer', 'data engineer', 'data scientist',
        'ai engineer', 'ml engineer', 'deep learning engineer',
        'android developer', 'ios developer', 'web developer',
        'devops engineer', 'product manager', 'project manager',
        'technical lead', 'associate software engineer', 'junior developer',
        'senior developer', 'cloud engineer', 'research assistant',
        'research intern', 'mobile developer', 'qa engineer',
        'test engineer', 'security analyst', 'ui designer', 'ux designer',
        'full stack developer intern', 'software engineering intern'
    ])

    # Find index of first "Work Experience" or "Experience" heading
    start_index = -1
    for i, line in enumerate(lines):
        if re.search(r'\b(work experience|experience)\b', line.strip().lower()):
            start_index = i
            break

    if start_index == -1:
        return [] 

    # Only scan lines after that heading
    for line in lines[start_index+1:]:
        line_clean = line.strip().lower()

        # Skip lines that are empty, page numbers, or separators
        if not line_clean or line_clean in ["page", "continued", "---"]:
            continue

        # Match known positions in the line
        for title in known_positions:
            if title in line_clean and title not in seen:
                results.append({'position': title.title()})
                seen.add(title)
                break  

    return results

# Sample job requirements
def match_job_requirements(resume_data, job_title="Deep Learning Scientist"):
    job_specs = {
        "AI Engineer": {
            "required_skills": {'python', 'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'data analysis'},
            "relevant_positions": {
                'data scientist', 'ml engineer', 'ai engineer',
                'deep learning engineer', 'data engineer',
                'research assistant', 'research intern'
            }
        },
        "Full Stack Developer": {
            "required_skills": {'html', 'css', 'javascript', 'react', 'angular', 'python', 'flask', 'django', 'node.js', 'git'},
            "relevant_positions": {
                'full stack developer', 'software engineer', 'frontend developer',
                'backend developer', 'web developer', 'full stack developer intern'
            }
        },
        "Deep Learning Scientist": {
            "required_skills": {'deep learning', 'tensorflow', 'pytorch', 'opencv', 'cnn', 'rnn', 'nlp', 'scikit-learn'},
            "relevant_positions": {
                'deep learning engineer', 'research assistant', 'research intern',
                'ai engineer', 'ml engineer'
            }
        }
    }

    if job_title not in job_specs:
        return {"Error": f"Job title '{job_title}' is not defined in job_specs."}

    required_skills = job_specs[job_title]["required_skills"]
    relevant_positions = job_specs[job_title]["relevant_positions"]

    # Skill Score
    matched_skills = set(map(str.lower, resume_data.get('Skills', []))) & required_skills
    skill_score = len(matched_skills) / len(required_skills) * 100 if required_skills else 0

    # Education Score
    education_score = 0
    found_bachelor = False
    found_master = False
    found_phd = False

    for edu in resume_data.get('Education', []):
        degree = edu.get('degree', '').lower()
        if any(b in degree for b in ['bachelor', 'b.sc', 'b.s', 'b.e', 'b.tech']):
            found_bachelor = True
        if any(m in degree for m in ['master', 'm.sc', 'm.s', 'm.e', 'm.tech']):
            found_master = True
        if any(p in degree for p in ['phd', 'ph.d', 'doctorate']):
            found_phd = True

    if found_bachelor:
        education_score += 50
    if found_master:
        education_score += 30
    if found_phd:
        education_score += 20
    education_score = min(education_score, 100)

    # Experience Score
    matched_positions = 0
    for exp in resume_data.get('Experience', []):
        position = exp.get('position', '').lower()
        if position in relevant_positions:
            matched_positions += 1

    if matched_positions >= 2:
        experience_score = 100
    elif matched_positions == 1:
        experience_score = 50
    else:
        experience_score = 0

    # Final weighted score
    total_score = round((skill_score * 0.5 + education_score * 0.2 + experience_score * 0.3), 2)

    return {
        'Job Title Match': job_title,
        'Matched Skills': [skill.title() for skill in matched_skills],
        'Skill Score (%)': round(skill_score, 2),
        'Education Score (%)': education_score,
        'Experience Score (%)': experience_score,
        'Overall Fit Score (%)': total_score or 0
    }

def preprocess_text(text):
    # Basic preprocessing: remove extra spaces and newlines
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def parse_resume(pdf_path, job_title="Deep Learning Scientist"):
    raw = tika_parser.from_file(pdf_path)
    text = raw['content']

    # KEEP original text for line-based extraction
    original_text = text

    # Preprocess the text only for general usage 
    cleaned_text = preprocess_text(text)

    # Use SpaCy for basic NER
    doc = nlp(cleaned_text)
    name = ""
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text
            break

    # Use BERT for NER
    ner_results = ner_pipeline(cleaned_text)
    email = extract_email(cleaned_text)
    phone = extract_phone(cleaned_text)
    links = extract_links(cleaned_text)
    skills = extract_skills(cleaned_text)
    education = extract_education(original_text)  
    experience = extract_experience(original_text)

    resume_data = {
        "Name": name,
        "Email": email,
        "Phone": phone,
        "LinkedIn": links["LinkedIn"],
        "GitHub": links["GitHub"],
        "Website": links["Website"],
        "Skills": skills,
        "Education": education,
        "Experience": experience,
        "NER": ner_results
    }

    job_match_result = match_job_requirements(resume_data, job_title)
    resume_data.update(job_match_result)

    return resume_data
