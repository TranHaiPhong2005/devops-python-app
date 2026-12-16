
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>GitHub Practice - Project 2</h1>
    <p>Python Flask Application is running!</p>
    <p>Hosting 2 - Local Version</p>
    <p>Hosting 2 - GitHub Version</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
