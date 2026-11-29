from flask import Flask, request, render_template, jsonify
from main import analyze_accessibility

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/audit', methods=['POST'])
def audit():
    url = request.form['url']
    result = analyze_accessibility(url)
    high_count = sum(1 for issue in result['issues'] if issue['severity'] == 'high')
    medium_count = sum(1 for issue in result['issues'] if issue['severity'] == 'medium')
    return render_template('report.html', 
                         url=url, 
                         issues=result['issues'],
                         high_count=high_count,
                         medium_count=medium_count,
                         wcag_groups=result['wcag_groups'])

@app.route('/api/audit', methods=['POST'])
def api_audit():
    url = request.json.get('url')
    if not url:
        return jsonify({'error': 'URL is required'}), 400
    result = analyze_accessibility(url)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)