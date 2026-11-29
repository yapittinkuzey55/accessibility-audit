import requests
from bs4 import BeautifulSoup

def analyze_accessibility(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        issues = []
        if not soup.find('h1'):
            issues.append("Missing h1 tag")
        return issues
    except Exception as e:
        return [str(e)]