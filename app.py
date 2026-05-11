from flask import Flask, render_template, request, jsonify
import re
import tldextract

app = Flask(__name__)

def analyze_url(url):
    reasons = []
    score = 0

    suspicious_words = ['login', 'verify', 'bank', 'free', 'secure']

    for word in suspicious_words:
        if word in url.lower():
            reasons.append(f"Contains suspicious word: {word}")
            score += 20

    if re.match(r'\d+\.\d+\.\d+\.\d+', url):
        reasons.append("Uses IP address instead of domain")
        score += 30

    ext = tldextract.extract(url)

    if ext.subdomain.count('.') >= 1:
        reasons.append("Too many subdomains")
        score += 20

    if score >= 60:
        risk = "HIGH RISK"
    elif score >= 30:
        risk = "SUSPICIOUS"
    else:
        risk = "SAFE"

    return {
        "risk": risk,
        "score": score,
        "reasons": reasons
    }

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    data = request.json
    url = data.get('url')

    result = analyze_url(url)

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)