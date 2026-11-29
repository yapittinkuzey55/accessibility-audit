import csv

def generate_csv_report(issues, url):
    filename = 'accessibility_report.csv'
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Issue', 'Severity', 'Remediation'])
        for issue in issues:
            writer.writerow([
                issue['issue'],
                issue['severity'],
                issue['remediation']
            ])
    return filename