# Resume Skill Extractor using NLTK and spaCy

## About
A Python-based resume analyzer that extracts names, locations,
organizations, and technical skills from resume text using
NLTK and spaCy's Named Entity Recognition.

## Technologies Used
- Python 3.x
- spaCy (Named Entity Recognition)
- NLTK (Text Processing)
- en_core_web_sm (spaCy English Model)

## How to Run

1. Install dependencies:
pip install spacy nltk
python -m spacy download en_core_web_sm
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

2. Run the script:
python resume_extractor.py

## Output
Name, Location, Organization and Detected Skills extracted from resume

## Assignment
Built as part of Assignment M5 - AI/ML Course