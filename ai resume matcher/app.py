from flask import Flask, render_template, request
import os
from difflib import SequenceMatcher

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

def match_score(text1, text2):
    return round(SequenceMatcher(None, text1, text2).ratio() * 100, 2)

@app.route('/', methods=['GET', 'POST'])
def index():
    score = None
    if request.method == 'POST':
        job_description = request.form['job']
        resume_text = request.form['resume']
        if job_description and resume_text:
            score = match_score(job_description.lower(), resume_text.lower())
    return render_template('index.html', score=score)

if __name__ == '__main__':
    app.run(debug=True)
