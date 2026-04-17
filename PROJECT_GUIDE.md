# Chronic Kidney Disease Prediction - Project Guide

## 1) Project Overview
This project is a Flask web application that predicts whether a person is likely to have Chronic Kidney Disease (CKD) using a machine learning model.

Users enter 8 medical inputs in a web form, submit them, and get an instant prediction result page.

## 2) Tech Stack
- Python
- Flask
- scikit-learn
- NumPy
- Pandas
- HTML/CSS

## 3) Main Files
- `app.py` - Flask server and prediction endpoint
- `model.py` - model training script and `Kidney.pkl` generation
- `Kidney_data.csv` - dataset used for training
- `templates/index.html` - input form page
- `templates/result.html` - prediction result page
- `requirements.txt` - Python dependencies
- `Procfile` - production process command

## 4) How to Run Locally (Linux/macOS)
Run these commands from the project folder:

```bash
cd /home/abhishek/DSBDA_mini/Chronic-Kidney-Disease-Prediction-Project
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python model.py
python app.py
```

Then open this in browser:

```text
http://127.0.0.1:5000/
```

## 5) How Prediction Works
1. User submits form data from `index.html`.
2. `app.py` reads values from POST request.
3. Trained model (`Kidney.pkl`) predicts class (`0` or `1`).
4. `result.html` displays the diagnosis message.

## 6) Files to Push to GitHub
Push source files and project assets:
- Python files (`app.py`, `model.py`)
- Templates and static files
- `requirements.txt`, `README.md`, `PROJECT_GUIDE.md`, `Procfile`
- Dataset (`Kidney_data.csv`) if you want reproducible training

## 7) Files NOT to Push
Ignored via `.gitignore`:
- Virtual environments (`venv/`, `.venv/`)
- Cache/compiled files (`__pycache__/`, `*.pyc`)
- Local env files (`.env`)
- Editor/system junk (`.vscode/`, `.idea/`, `.DS_Store`)
- Generated model artifact (`Kidney.pkl`) since it can be recreated

## 8) Git Commands for First Push
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

## 9) Notes
- Always run the app using Flask (`python app.py`), not by opening HTML files directly.
- If model loading fails due to version mismatch, regenerate it with:

```bash
python model.py
```
