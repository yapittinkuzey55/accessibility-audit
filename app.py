from flask import Flask, request, render_template
from main import analyze_accessibility

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/audit', methods=['POST'])
def audit():
    url = request.form['url']
    result = analyze_accessibility(url)
    return render_template('report.html', url=url, issues=result['issues'])

if __name__ == '__main__':
    app.run(debug=True)