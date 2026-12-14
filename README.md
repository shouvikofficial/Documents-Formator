![Documents Formator](docs/cover.svg)

# AI Document Formatter

An AI-powered document generator and formatter that converts structured input or GPT output into professional DOCX, PDF and PPTX files.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black)
![DOCX](https://img.shields.io/badge/DOCX-2B579A?style=flat-square)
![PDF](https://img.shields.io/badge/PDF-EC1C24?style=flat-square)
![PPTX](https://img.shields.io/badge/PPTX-D24726?style=flat-square)

## Overview

Documents Formator turns structured form input — or raw GPT output pasted in — into polished, ready-to-submit documents instead of formatting them by hand. It targets the documents students and professionals produce most often: assignments, lab reports, project reports and presentations.

## Key features

- **Dynamic forms** for four document types: Assignment, Lab Report, Project Report and Presentation
- **GPT integration** — paste AI-generated content and convert it into a formatted document, with prompt management to streamline the AI-output-to-document workflow
- **Multiple university formats** — switch between formats such as DIU and generic templates (`backend/templates_docs/`)
- **Professional formatting** — headings, tables, bullet points and references formatted automatically
- **Three output formats** — DOCX, PDF and PPTX

## Tech stack

| Layer | Tools |
| --- | --- |
| Frontend | React, HTML, CSS, JavaScript (`frontend/`) |
| Backend | Python, Flask (`backend/app.py`) |
| File generation | `python-docx`, `python-pptx`, `reportlab` (generators in `backend/generators/`) |
| Data handling | JSON |

## Project structure

```text
.
├── backend/
│   ├── app.py            # Flask server
│   ├── generators/       # Document generators
│   ├── templates_docs/   # Document templates (e.g. university formats)
│   └── requirements.txt
└── frontend/
    ├── src/              # React application source
    ├── public/
    └── package.json
```

## Getting started

```bash
git clone https://github.com/shouvikofficial/Documents-Formator.git
cd Documents-Formator
```

Backend (Flask):

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Frontend (React), in a second terminal:

```bash
cd frontend
npm install
npm start
```

## Author

**Shouvik Dhali** — CSE graduate, research & development

- GitHub: https://github.com/shouvikofficial
- Portfolio: https://shouvikdhali.vercel.app/
- LinkedIn: https://www.linkedin.com/in/mehshouvik420
