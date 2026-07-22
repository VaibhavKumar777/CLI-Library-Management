
def clean_space(text):
    return " ".join(text.split()).strip().title()
def to_upper(text):
    return text.upper()
def to_lower(text):
    return text.lower()

def maketitle(text):
    return text.title()

def search_text(text,the_list):
    for i,st in enumerate(the_list):
        if st==text:
            return i
    return None