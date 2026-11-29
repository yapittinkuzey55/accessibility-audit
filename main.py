import requests
from bs4 import BeautifulSoup

def analyze_accessibility(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        issues = []
        
        # H1 kontrolü
        if not soup.find('h1'):
            issues.append("Missing h1 tag")
        
        # Form etiketleri kontrolü
        for form in soup.find_all('form'):
            for input_tag in form.find_all('input', {'type': ['text', 'email', 'password', 'submit']}):
                input_id = input_tag.get('id')
                if input_id:
                    if not soup.find('label', {'for': input_id}):
                        issues.append(f"Input '{input_id}' has no associated label")
                else:
                    if not input_tag.find_parent('label'):
                        issues.append("Input without id has no label")
        
        # Resim alt metin kontrolü
        for img in soup.find_all('img'):
            if not img.get('alt'):
                issues.append(f"Image missing alt attribute: {img.get('src', 'unknown')}")
        
        # Renk kontrastı kontrolü (temel seviye)
        for tag in soup.find_all(['p', 'a', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            text_color = tag.get('style', '').split('color:')[1].split(';')[0].strip() if 'color:' in tag.get('style', '') else '#000000'
            bg_color = tag.get('style', '').split('background-color:')[1].split(';')[0].strip() if 'background-color:' in tag.get('style', '') else '#FFFFFF'
            # Basit kontrast oranı kontrolü (örnek)
            if text_color == '#000000' and bg_color == '#FFFFFF':
                issues.append(f"Low contrast in {tag.name} (text: {text_color}, bg: {bg_color})")
        
        return issues
    except Exception as e:
        return [str(e)]