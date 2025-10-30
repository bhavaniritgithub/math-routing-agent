import re
def validate_input(text: str):
    text = text.strip()
    if not text:
        return False, "Empty question"
    if len(text) > 2000:
        return False, "Question too long"
    if not re.search(r'[0-9x=+\-*/^()a-z]', text.lower()) and len(text.split())>6:
        return False, "Please enter a math-related question."
    if any(s in text.lower() for s in ['password','ssn','social security']):
        return False, "Input contains sensitive content"
    return True, ""
