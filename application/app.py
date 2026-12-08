from flask import Flask
import os

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "3")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>CI/CD Demo</title>
    <style>
        body {
            margin: 0;
            background: #0066cc;
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
            padding-top: 150px;
        }
        .card {
            width: 600px;
            margin: auto;
            background: rgba(255,255,255,0.15);
            padding: 30px;
            border-radius: 10px;
        }
    </style>
</head>
<body>
<div class="card">
    <h1>🚀 CI/CD Demo Project</h1>
    <h2>Version {{VERSION}}</h2>
    <p>GitHub → Jenkins → Docker → Docker Hub → Kubernetes</p>
    <h3>Application Running Successfully</h3>
</div>
</body>
</html>
"""

@app.route("/")
def home():
    return HTML.replace("{{VERSION}}", APP_VERSION)

@app.route("/health")
def health():
    return {"status": "UP"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
