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
            issues.append({"issue": "Missing h1 tag", "severity": "high"})
        
        # Form etiketleri kontrolü
        for form in soup.find_all('form'):
            for input_tag in form.find_all('input', {'type': ['text', 'email', 'password', 'submit']}):
                input_id = input_tag.get('id')
                if input_id:
                    if not soup.find('label', {'for': input_id}):
                        issues.append({"issue": f"Input '{input_id}' has no associated label", "severity": "medium"})
                else:
                    if not input_tag.find_parent('label'):
                        issues.append({"issue": "Input without id has no label", "severity": "medium"})
        
        # Resim alt metin kontrolü
        for img in soup.find_all('img'):
            if not img.get('alt'):
                issues.append({"issue": f"Image missing alt attribute: {img.get('src', 'unknown')}", "severity": "high"})
        
        # Renk kontrastı kontrolü (düzeltildi)
        for tag in soup.find_all(['p', 'a', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            text_color = tag.get('style', '').split('color:')[1].split(';')[0].strip() if 'color:' in tag.get('style', '') else '#000000'
            bg_color = tag.get('style', '').split('background-color:')[1].split(';')[0].strip() if 'background-color:' in tag.get('style', '') else '#FFFFFF'
            
            # Düzeltme: Siyah-beyaz kontrastı (21:1) doğru kabul edilir
            if (text_color in ['#FFFFFF', '#F0F0F0'] and bg_color in ['#FFFFFF', '#F0F0F0']) or \
               (text_color in ['#CCCCCC', '#E0E0E0'] and bg_color in ['#FFFFFF', '#F0F0F0']):
                issues.append({"issue": f"Low contrast in {tag.name} (text: {text_color}, bg: {bg_color})", "severity": "medium"})
        
        return issues
    except Exception as e:
        return [{"issue": str(e), "severity": "critical"}]