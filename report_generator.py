def generate_html_report(issues, url):
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Accessibility Report for {url}</title>
    </head>
    <body>
        <h1>Accessibility Report for {url}</h1>
        <h2>Issues Found</h2>
        <ul>
    """
    for issue in issues:
        html += f"\n        \n        <li>{issue['issue']} ({issue['severity']})<br>\n            <small>Remediation: {issue['remediation']}</small></li>"
    html += """
        </ul>
    </body>
    </html>
    """
    return html