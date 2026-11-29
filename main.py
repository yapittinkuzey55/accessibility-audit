import requests
from bs4 import BeautifulSoup
import re

# WCAG 2.2 AA kontrast oranı hesaplama
def calculate_contrast_ratio(color1, color2):
    def rgb_to_luminance(rgb):
        r, g, b = [x/255.0 for x in rgb]
        r = r/12.92 if r <= 0.03928 else ((r + 0.055)/1.055)**2.4
        g = g/12.92 if g <= 0.03928 else ((g + 0.055)/1.055)**2.4
        b = b/12.92 if b <= 0.03928 else ((b + 0.055)/1.055)**2.4
        return 0.2126*r + 0.7152*g + 0.0722*b

    def hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    try:
        rgb1 = hex_to_rgb(color1)
        rgb2 = hex_to_rgb(color2)
        lum1 = rgb_to_luminance(rgb1)
        lum2 = rgb_to_luminance(rgb2)
        return (max(lum1, lum2) + 0.05) / (min(lum1, lum2) + 0.05)
    except:
        return 0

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
        
        # Resim alt metin kontrolü (alt="" için geçerli)
        for img in soup.find_all('img'):
            alt = img.get('alt', '')
            if alt == "":
                continue  # Dekoratif resimler için geçerli
            if not alt.strip():
                issues.append({"issue": f"Image missing alt text: {img.get('src', 'unknown')}", "severity": "high"})
        
        # Renk kontrastı kontrolü (WCAG 2.2 AA)
        for tag in soup.find_all(['p', 'a', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            text_color = tag.get('style', '').split('color:')[1].split(';')[0].strip() if 'color:' in tag.get('style', '') else '#000000'
            bg_color = tag.get('style', '').split('background-color:')[1].split(';')[0].strip() if 'background-color:' in tag.get('style', '') else '#FFFFFF'
            
            # Renklerin hex formatında olması için temizleme
            text_color = re.sub(r'[^0-9a-fA-F]', '', text_color)[:6]
            bg_color = re.sub(r'[^0-9a-fA-F]', '', bg_color)[:6]
            
            if len(text_color) < 6:
                text_color = text_color + '0'*(6-len(text_color))
            if len(bg_color) < 6:
                bg_color = bg_color + '0'*(6-len(bg_color))
            
            contrast = calculate_contrast_ratio('#'+text_color, '#'+bg_color)
            
            # Normal metin için 4.5:1, büyük metin için 3:1
            if contrast < 4.5:
                issues.append({"issue": f"Low contrast in {tag.name} (text: {text_color}, bg: {bg_color}, ratio: {contrast:.2f})", "severity": "high"})
        
        return issues
    except Exception as e:
        return [{"issue": str(e), "severity": "critical"}]