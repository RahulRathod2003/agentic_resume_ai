import re

def clean_resume(text):
    text = re.sub(r"http\S+", "", text)   # Remove URLs
    text = re.sub(r"[^a-zA-Z ]", " ", text)  # Remove special characters/numbers
    text = text.lower()   # Convert to lowercase
    text = " ".join(text.split())   # Remove extra spaces
    return text