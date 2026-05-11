# Jinhao Zhao — Academic Personal Website (Flask)

A bilingual (English/中文) academic website built with Flask. English is the default; use the language switcher in the navbar to toggle.

## Features
- Flask app with pages: Home, CV, Publications, Teaching, Contact
- Bilingual UI using Flask-Babel; language stored in session
- Responsive minimal styling
- CV PDF linked from the CV page

## Setup

### 1) Create a virtual environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies
```powershell
pip install -r requirements.txt
```

### 3) Extract CV content from PDF (optional)
```powershell
# Chinese (default if --lang omitted)
python .\scripts\extract_cv.py --lang zh

# English
python .\scripts\extract_cv.py --lang en

# Specify a custom input path
python .\scripts\extract_cv.py --lang en --input .\CV-MyName-2025-en.pdf
```
This writes extracted text to `app/data/cv_{lang}.md` and copies the PDF into `app/static/cv/`.

### 4) Run the server
```powershell
python run.py
```
Then open http://127.0.0.1:5000 in your browser.

To display the site build date in the footer, set `BUILD_DATE` before starting the app:
```powershell
$env:BUILD_DATE="2026-05-10"
python run.py
```
If `BUILD_DATE` is not set, the app uses the date when the Flask app is created.

## Language switching
- Use the top-right links (English | 中文)
- English is default. Your selection is remembered in the session.

## Customize content
- Edit templates in `app/templates/*.html`
- Update styles in `app/static/css/style.css`
- Put your real email, office address, and content.

## Notes
- For full translations, add Babel message catalogs. Current setup uses inline `_()` strings and switches UI labels; content placeholders are provided for you to fill in.
