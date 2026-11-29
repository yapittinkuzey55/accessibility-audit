from flask import Flask, request
from main import analyze_accessibility
from pdf_report import generate_pdf_report

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        url = request.form['url']
        issues = analyze_accessibility(url)
        pdf_file = generate_pdf_report(issues, url)
        return f'✅ Analiz tamamlandı! Rapor: {pdf_file}'
    return '''
        <form method="post">
            URL: <input type="text" name="url" required>
            <input type="submit" value="Analiz et">
        </form>
    '''

if __name__ == '__main__':
    app.run(debug=True)