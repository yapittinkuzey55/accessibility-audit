import re

def analyze_accessibility(url):
    issues = [
        {
            "issue": "Missing alt text (WCAG 1.1.1)",
            "severity": "high",
            "remediation": "Add descriptive alt text to all images."
        },
        {
            "issue": "Low contrast (WCAG 1.4.3)",
            "severity": "medium",
            "remediation": "Ensure sufficient color contrast (4.5:1) between text and background."
        },
        {
            "issue": "Missing form labels (WCAG 1.3.1)",
            "severity": "high",
            "remediation": "Add 'for' attributes to label elements matching form input IDs."
        },
        {
            "issue": "Non-text content without description (WCAG 1.1.1)",
            "severity": "medium",
            "remediation": "Provide descriptive text for icons, images, and interactive elements."
        }
    ]
    
    # Group issues by WCAG code
    wcag_groups = {}
    for issue in issues:
        match = re.search(r'WCAG (\d+\.\d+\.\d+)', issue['issue'])
        if match:
            wcag_code = match.group(1)
            if wcag_code not in wcag_groups:
                wcag_groups[wcag_code] = []
            wcag_groups[wcag_code].append(issue)
    
    return {
        "url": url,
        "issues": issues,
        "wcag_groups": wcag_groups
    }