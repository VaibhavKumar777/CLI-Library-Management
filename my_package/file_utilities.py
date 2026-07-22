import os
from pathlib import Path
def load_file(text):
    try:
        with open(text, 'r') as file:
            return file.readlines()
    except FileNotFoundError:
        return None

def save_file(text,a_list):
    try:
        with open(text, 'w') as file:
            file.writelines(a_list)
    except FileNotFoundError:
        return None
def rename(old_file,new_file):
    try:
        os.rename(old_file,new_file)
    except FileNotFoundError:
        return None

def create_directory(text):
    directory = Path(text)
    directory.mkdir(parents=True,exist_ok=True)