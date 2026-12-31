from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Python K3s Application</title>
        </head>
        <body>
            <h1>Hello Everyone This is SRINIVAS</h1>
            <h2>Successfully deployed using CI/CD</h2>
            <p>Running on Google Cloud VM with K3s.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)