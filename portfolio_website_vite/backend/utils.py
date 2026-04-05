import os
from pathlib import Path

ROOT_DIR = Path(__file__).parent
STATIC_DIR = ROOT_DIR / 'static'
RESUME_PATH = STATIC_DIR / 'resume.pdf'

# Ensure static directory exists
STATIC_DIR.mkdir(exist_ok=True)


def get_resume_path():
    """Get the path to the resume file"""
    return RESUME_PATH


def resume_exists():
    """Check if resume file exists"""
    return RESUME_PATH.exists()


def get_resume_last_modified():
    """Get last modified time of resume"""
    if resume_exists():
        return os.path.getmtime(RESUME_PATH)
    return None
