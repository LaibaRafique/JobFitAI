from flask import render_template, request
from app import app
from app.parser import parse_resume
import os

UPLOAD_FOLDER = 'resumes'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def index():
    result = {}
    if request.method == 'POST':
        file = request.files['resume']
        job_role = request.form.get('job_role')  

        if file and job_role:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            result = parse_resume(filepath, job_role)  

            # Save result to outputs/prediction_results.txt
            output_path = os.path.join('outputs', 'prediction_results.txt')
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write("Resume Analysis Results:\n")
                for key, value in result.items():
                    f.write(f"{key}: {value}\n")

    return render_template('index.html', result=result)
