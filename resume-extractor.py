import spacy
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Ensure required NLTK data is available
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

# Load spaCy's English language model
nlp = spacy.load("en_core_web_sm")
# Define a list of technical skills to look for
SKILLS_LIST = [
    'python', 'tensorflow', 'keras', 'aws', 'docker',
    'kubernetes', 'machine learning', 'deep learning',
    'mysql', 'mongodb', 'apache spark', 'django',
    'git', 'linux', 'javascript', 'react', 'nodejs',
    'sql', 'tableau', 'power bi', 'opencv', 'nltk', 'spacy'
]
# Function to extract skills from a resume
def read_resume(file_path):
    """Read resume text from a .txt file"""
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()
    return text
# Function to extract skills from the resume text using Spacy 
def extract_entities(text):
    """Extract Name, Location, and Organization using spaCy NER"""
    doc = nlp(text)

    name = None
    location = None
    organization = None

    for entity in doc.ents:
        if entity.label_ == "PERSON" and name is None:
            name = entity.text
        elif entity.label_ == "GPE" and location is None:
            location = entity.text
        elif entity.label_ == "ORG" and organization is None:
            organization = entity.text

    return name, location, organization
# Function to extract skills from the resume using NLTK 
def extract_skills(text):
    """Extract technical skills using NLTK tokenization and keyword matching"""

    # Convert text to lowercase for matching
    text_lower = text.lower()

    # Tokenize the text into words
    tokens = word_tokenize(text_lower)

    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [word for word in tokens if word not in stop_words]

    # Match tokens against our skills list
    found_skills = []
    for skill in SKILLS_LIST:
        if skill in text_lower and skill not in found_skills:
            found_skills.append(skill.title())

    return found_skills
# Main function to process the resume and extract information
def main():
    # Read the resume file
    print("Reading resume...")
    resume_text = read_resume("Sample-Resume.txt")

    # Extract entities using spaCy
    print("Analyzing resume with spaCy NER...")
    name, location, organization = extract_entities(resume_text)

    # Extract skills using NLTK
    print("Extracting skills with NLTK...")
    skills = extract_skills(resume_text)

    # Print results
    print("\n" + "="*40)
    print("        RESUME ANALYSIS RESULTS")
    print("="*40)
    print(f"Name:          {name}")
    print(f"Location:      {location}")
    print(f"Organization:  {organization}")
    print(f"Detected Skills: {skills}")
    print("="*40)
if __name__ == "__main__":
    main()

